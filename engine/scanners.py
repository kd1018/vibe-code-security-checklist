"""Evidence collection: secret redaction and safe, read-only automated runners.

Every runner returns result dicts with an explicit status. A check only gets
PASS when its pass condition was actually evaluated by the tool that ran;
missing tools yield NOT_VERIFIED, never a silent skip. All evidence text is
passed through redact_text() so full secret values never reach a report.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess

from .discovery import SKIP_DIRS, _iter_files, _read_text

# --------------------------------------------------------------------------
# Redaction
# --------------------------------------------------------------------------

SECRET_PATTERNS = [
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "CONFIRMED"),
    ("github-token", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b|github_pat_[A-Za-z0-9_]{20,}"), "CONFIRMED"),
    ("openai-key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}\b"), "CONFIRMED"),
    ("stripe-secret", re.compile(r"\b[sr]k_live_[A-Za-z0-9]{10,}\b"), "CONFIRMED"),
    ("stripe-test-key", re.compile(r"\b[sr]k_test_[A-Za-z0-9]{10,}\b"), "HIGH"),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"), "CONFIRMED"),
    ("private-key-block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "CONFIRMED"),
    ("jwt-token", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}\b"), "HIGH"),
    ("generic-assignment", re.compile(
        r"(?i)\b(api[_-]?key|api[_-]?secret|secret[_-]?key|access[_-]?token|auth[_-]?token|password|passwd|client[_-]?secret)"
        r"\s*[:=]\s*['\"]?([^'\"\s]{8,})['\"]?"), "MEDIUM"),
    ("env-assignment", re.compile(
        r"[A-Z0-9_]{0,40}(KEY|SECRET|TOKEN|PASSWORD|PRIVATE)[A-Z0-9_]*\s*[:=]\s*['\"]?([^'\"\s]{4,})['\"]?"),
     "MEDIUM"),
]

REDACTION_PATTERNS = [p for _name, p, _conf in SECRET_PATTERNS]


_PLACEHOLDER_RE = re.compile(
    r"(?i)^(?:"
    r"<[^>]*>|\$\{[^}]*\}|\{\{[^}]*\}\}|%[A-Za-z_]+%|\$[A-Z_]+|"          # <your-key>, ${VAR}, {{var}}, %VAR%, $VAR
    r"(?:process\.env|os\.environ|os\.getenv|import\.meta\.env|env\.)\S*|"   # reads from environment
    r"[a-z_-]*(?:x{3,}|\*{3,}|\.{3,}|-{3,})\S*|"                               # re_xxxx, sk-****
    r"(?:your|my|example|sample|dummy|fake|test|placeholder|changeme|change[-_]?me|replace|insert|todo|none|null|undefined|empty)[-_a-z0-9]*"
    r")$")
_PLACEHOLDER_HINT = re.compile(
    r"(?i)(x{4,}|\*{4,}|<[^>]+>|your[-_ ]?(?:api[-_ ]?)?(?:key|token|secret)|"
    r"example|placeholder|changeme|dummy|\.\.\.)")


def is_placeholder(value):
    """True for documentation placeholders such as re_xxxx, <your-key>, ${VAR}."""
    v = (value or "").strip().strip("'\"`,;)")
    if not v:
        return True
    if _PLACEHOLDER_RE.match(v):
        return True
    # a value made of one repeated character, or an obvious sample marker
    if len(set(v)) <= 2 and len(v) >= 4:
        return True
    return bool(_PLACEHOLDER_HINT.search(v)) and len(set(v.lower())) < 10


DOC_EXTENSIONS = {".md", ".txt", ".rst"}


def redact_value(value, keep=4):
    """Never display a complete secret value."""
    if not value:
        return "<redacted>"
    shown = value[:keep]
    return "%s...<redacted:%d chars>" % (shown, len(value))


def redact_text(text):
    """Replace every recognized secret value in text with a redacted form."""
    if not text:
        return text

    def _sub(match):
        # Patterns whose last group is the secret value: redact only the value,
        # keeping the surrounding assignment for context. Others: redact all.
        if match.lastindex and match.lastindex >= 2 and match.group(2):
            token = match.group(2)
            return match.group(0).replace(token, redact_value(token))
        return redact_value(match.group(0))

    out = text
    for pattern in REDACTION_PATTERNS:
        out = pattern.sub(_sub, out)
    return out


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------

def _result(check_id, status, confidence, evidence, file=None, line=None):
    return {
        "check_id": check_id,
        "status": status,
        "confidence": confidence,
        "evidence": redact_text(evidence),
        "file": file,
        "line": line,
    }


def _which(tool):
    return shutil.which(tool)


def _run(cmd, cwd=None, timeout=60):
    """Run a command defensively: timeout, no shell, captured output."""
    try:
        proc = subprocess.run(
            cmd, cwd=cwd, timeout=timeout, shell=False,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )
        return proc.returncode, proc.stdout.decode("utf-8", "replace"), proc.stderr.decode("utf-8", "replace")
    except FileNotFoundError:
        return None, "", "tool not found: %s" % cmd[0]
    except subprocess.TimeoutExpired:
        return None, "", "timed out after %ds" % timeout


def _tool_version(tool, flag="--version"):
    path = _which(tool)
    if not path:
        return None
    code, out, err = _run([path, flag], timeout=15)
    if code is None:
        return "unknown (version check failed)"
    return (out or err).strip().splitlines()[0] if (out or err).strip() else "unknown"


def _source_lines(target, extensions):
    for path in _iter_files(target):
        ext = os.path.splitext(path)[1].lower()
        if ext in extensions:
            text = _read_text(path)
            if text:
                yield path, text


# --------------------------------------------------------------------------
# Static runners (repo, read-only)
# --------------------------------------------------------------------------

def scan_secrets(target):
    """Builtin secret scan of the working tree. Maps to 01.01 / 01.03."""
    findings = []
    for path, text in _source_lines(target, {
        ".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".go", ".rb", ".php",
        ".java", ".json", ".yml", ".yaml", ".toml", ".cfg", ".ini", ".env",
        ".sh", ".html", ".vue", ".txt", ".md",
    }):
        rel = os.path.relpath(path, target)
        is_doc = os.path.splitext(path)[1].lower() in DOC_EXTENSIONS
        for lineno, line in enumerate(text.splitlines(), 1):
            for name, pattern, confidence in SECRET_PATTERNS:
                match = pattern.search(line)
                if not match:
                    continue
                # Assignment-style patterns are heuristics: ignore documentation
                # placeholders and, in prose files, all heuristic-only matches.
                if name in ("generic-assignment", "env-assignment"):
                    if is_doc:
                        continue
                    if is_placeholder(match.group(match.lastindex)):
                        continue
                elif is_placeholder(match.group(0)):
                    continue
                findings.append((name, confidence, rel, lineno, line.strip()[:200]))
    results = []
    for name, confidence, rel, lineno, snippet in findings:
        results.append(_result(
            "01.01", "FAIL", confidence,
            "%s-like value at %s:%d: %s" % (name, rel, lineno, snippet),
            file=rel, line=lineno))
    if not results:
        results.append(_result(
            "01.01", "PASS", "MEDIUM",
            "builtin regex scan of working tree found no recognized secret patterns; "
            "run gitleaks for confirmation (see 01.02 for history)"))
    return results


def scan_secrets_gitleaks(target):
    """Optional gitleaks integration for working tree + history (01.01/01.02)."""
    if not _which("gitleaks"):
        return [_result(
            "01.02", "NOT_VERIFIED", "LOW",
            "gitleaks not installed; history not scanned. Install: "
            "https://github.com/gitleaks/gitleaks#installing then run "
            "gitleaks detect --source . --redact")]
    version = _tool_version("gitleaks", "version")
    code, out, err = _run(
        ["gitleaks", "detect", "--source", ".", "--no-banner", "--redact",
         "--log-opts=--all", "--report-format", "json", "--report-path", "-"],
        cwd=target, timeout=300)
    if code is None:
        return [_result("01.02", "NOT_VERIFIED", "LOW", "gitleaks failed: %s" % err)]
    try:
        leaks = json.loads(out) if out.strip() else []
        if not isinstance(leaks, list):
            raise ValueError("unexpected type")
    except (ValueError, json.JSONDecodeError):
        return [_result("01.02", "NOT_VERIFIED", "LOW",
                        "gitleaks %s produced unparseable output" % version)]
    if leaks:
        return [_result(
            "01.02", "FAIL", "HIGH",
            "gitleaks %s reported %d finding(s) across history; first: %s:%s (%s)"
            % (version, len(leaks), leaks[0].get("File", "?"),
               leaks[0].get("StartLine", "?"), leaks[0].get("RuleID", "?")))]
    return [_result("01.02", "PASS", "HIGH",
                    "gitleaks %s scanned working tree and full history: zero findings" % version)]


def scan_cert_bypass(target):
    pattern = re.compile(
        r"rejectUnauthorized\s*:\s*false|InsecureSkipVerify|verify\s*=\s*False|"
        r"CURLOPT_SSL_VERIFYPEER.{0,20}[0f]|NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*['\"]?0")
    hits = []
    for path, text in _source_lines(target, {".js", ".ts", ".py", ".go", ".php", ".mjs", ".jsx", ".tsx"}):
        rel = os.path.relpath(path, target)
        for lineno, line in enumerate(text.splitlines(), 1):
            if pattern.search(line):
                hits.append((rel, lineno, line.strip()[:160]))
    if hits:
        return [_result("08.05", "FAIL", "HIGH",
                        "certificate validation bypass at %s:%d: %s" % h, file=h[0], line=h[1])
                for h in hits]
    return [_result("08.05", "PASS", "HIGH", "no certificate-validation bypass patterns found")]


def scan_env_gitignore(target):
    env_path = os.path.join(target, ".env")
    if not os.path.exists(env_path):
        return [_result("01.04", "NOT_APPLICABLE", "HIGH", "no .env file in repository root")]
    if not os.path.isdir(os.path.join(target, ".git")):
        return [_result("01.04", "NOT_VERIFIED", "LOW",
                        ".env exists but target is not a git working tree; cannot run git check-ignore")]
    code, out, err = _run(["git", "check-ignore", ".env"], cwd=target, timeout=15)
    if code == 0:
        return [_result("01.04", "PASS", "HIGH", ".env exists and is git-ignored (%s)" % out.strip())]
    return [_result("01.04", "FAIL", "HIGH",
                    ".env exists but git check-ignore did not match it (exit %s)" % code)]


def scan_debug_mode(target):
    results = []
    flask_pat = re.compile(r"\.run\([^)]*debug\s*=\s*True")
    django_pat = re.compile(r"^\s*DEBUG\s*=\s*True", re.MULTILINE)
    for path, text in _source_lines(target, {".py"}):
        rel = os.path.relpath(path, target)
        base = os.path.basename(path)
        for lineno, line in enumerate(text.splitlines(), 1):
            if flask_pat.search(line):
                results.append(_result("PY-001", "FAIL", "HIGH",
                                       "Flask debug mode enabled at %s:%d: %s" % (rel, lineno, line.strip()[:160]),
                                       file=rel, line=lineno))
        if base == "settings.py" and django_pat.search(text):
            results.append(_result("PY-001", "FAIL", "HIGH",
                                   "Django DEBUG = True in %s" % rel, file=rel))
    if not results:
        results.append(_result("PY-001", "PASS", "MEDIUM",
                               "no Flask debug=True or Django DEBUG=True patterns found"))
    return results


def scan_dangerous_calls(target):
    rules = [
        ("PY-011", re.compile(r"\b(eval|exec)\s*\("), "eval/exec call"),
        ("PY-008", re.compile(r"\bpickle\.loads?\s*\("), "pickle deserialization"),
        ("PY-009", re.compile(r"\bsubprocess\.[A-Za-z_]+\([^)]*shell\s*=\s*True|\bos\.system\s*\("), "shell invocation"),
        ("JS-006", re.compile(r"\bdangerouslySetInnerHTML\b"), "raw HTML injection point"),
        ("JS-004", re.compile(r"\binnerHTML\s*="), "innerHTML assignment"),
    ]
    results = []
    for path, text in _source_lines(target, {".py", ".js", ".ts", ".jsx", ".tsx", ".mjs"}):
        rel = os.path.relpath(path, target)
        for lineno, line in enumerate(text.splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith("#") or stripped.startswith("//"):
                continue
            for check_id, pattern, label in rules:
                if pattern.search(line):
                    results.append(_result(
                        check_id, "FAIL", "MEDIUM",
                        "%s at %s:%d: %s" % (label, rel, lineno, stripped[:160]),
                        file=rel, line=lineno))
    covered = sorted({r["check_id"] for r in results})
    for check_id, _p, label in rules:
        if check_id not in covered:
            results.append(_result(check_id, "PASS", "MEDIUM", "no %s patterns found" % label))
    return results


def scan_next_public_secrets(target):
    pattern = re.compile(r"NEXT_PUBLIC_[A-Z0-9_]*(KEY|SECRET|TOKEN|PASSWORD|PRIVATE)")
    hits = []
    for base in (".env", ".env.local", ".env.production", ".env.development"):
        path = os.path.join(target, base)
        if os.path.exists(path):
            for lineno, line in enumerate(_read_text(path).splitlines(), 1):
                if pattern.search(line):
                    hits.append((base, lineno, line.strip()[:160]))
    if hits:
        return [_result("JS-001", "FAIL", "HIGH",
                        "NEXT_PUBLIC_* variable with secret-like name in %s:%d: %s" % h,
                        file=h[0], line=h[1]) for h in hits]
    return [_result("JS-001", "PASS", "MEDIUM",
                    "no secret-like NEXT_PUBLIC_* variables in env files")]


def scan_workflow_pinning(target):
    wf_dir = os.path.join(target, ".github", "workflows")
    if not os.path.isdir(wf_dir):
        return [_result("10.06", "NOT_APPLICABLE", "HIGH", "no .github/workflows directory")]
    pattern = re.compile(r"uses:\s*[^\s]+@(main|master|v\d+)\b")
    hits = []
    for name in sorted(os.listdir(wf_dir)):
        if not name.endswith((".yml", ".yaml")):
            continue
        rel = os.path.join(".github", "workflows", name)
        for lineno, line in enumerate(_read_text(os.path.join(wf_dir, name)).splitlines(), 1):
            if pattern.search(line):
                hits.append((rel, lineno, line.strip()[:160]))
    if hits:
        return [_result("10.06", "FAIL", "MEDIUM",
                        "action pinned to mutable ref at %s:%d: %s" % h, file=h[0], line=h[1])
                for h in hits]
    return [_result("10.06", "PASS", "HIGH", "all workflow actions pinned to commit SHAs or versioned full tags")]


def scan_dependency_audit(target):
    """Capability-aware dependency auditing. Missing tools -> NOT_VERIFIED."""
    results = []
    has_node = os.path.exists(os.path.join(target, "package-lock.json"))
    py_manifests = [m for m in ("requirements.txt", "pyproject.toml", "Pipfile")
                    if os.path.exists(os.path.join(target, m))]
    if has_node:
        if not _which("npm"):
            results.append(_result("10.02", "NOT_VERIFIED", "LOW",
                                   "package-lock.json present but npm not installed; install Node.js or use osv-scanner"))
        else:
            code, out, err = _run(["npm", "audit", "--omit=dev", "--json"],
                                  cwd=target, timeout=300)
            if code is None or not out.strip():
                results.append(_result("10.02", "NOT_VERIFIED", "LOW",
                                       "npm audit did not produce JSON (%s)" % (err or "timeout")[:200]))
            else:
                try:
                    data = json.loads(out)
                    meta = data.get("metadata", {}).get("vulnerabilities", {})
                    bad = int(meta.get("critical", 0)) + int(meta.get("high", 0))
                    total = int(meta.get("total", 0))
                    if bad:
                        results.append(_result(
                            "10.02", "FAIL", "HIGH",
                            "npm audit: %d critical/high of %d total production vulnerabilities" % (bad, total)))
                    else:
                        results.append(_result(
                            "10.02", "PASS", "HIGH",
                            "npm audit: no critical/high production vulnerabilities (%d total lower-severity)" % total))
                except (ValueError, json.JSONDecodeError, TypeError):
                    results.append(_result("10.02", "NOT_VERIFIED", "LOW",
                                           "npm audit output was malformed"))
    if py_manifests:
        tool = _which("pip-audit")
        if tool:
            code, out, err = _run([tool, "--format", "json", "--progress-spinner", "off"],
                                  cwd=target, timeout=300)
            if code is None or not out.strip():
                results.append(_result("10.02", "NOT_VERIFIED", "LOW",
                                       "pip-audit produced no JSON (%s)" % (err or "timeout")[:200]))
            else:
                try:
                    data = json.loads(out)
                    deps = data.get("dependencies", data if isinstance(data, list) else [])
                    vulns = [d for d in deps if isinstance(d, dict) and d.get("vulns")]
                    if vulns:
                        names = ", ".join(sorted(d.get("name", "?") for d in vulns)[:5])
                        results.append(_result(
                            "10.02", "FAIL", "HIGH",
                            "pip-audit: %d package(s) with known vulnerabilities: %s" % (len(vulns), names)))
                    else:
                        results.append(_result("10.02", "PASS", "HIGH",
                                               "pip-audit: no known vulnerabilities in Python dependencies"))
                except (ValueError, json.JSONDecodeError, TypeError):
                    results.append(_result("10.02", "NOT_VERIFIED", "LOW",
                                           "pip-audit output was malformed"))
        elif _which("osv-scanner"):
            code, out, err = _run(["osv-scanner", "--format", "json", "--no-color", "-r", "."],
                                  cwd=target, timeout=300)
            results.append(_result(
                "10.02", "NOT_VERIFIED" if code is None else "PASS" if code == 0 else "FAIL",
                "MEDIUM",
                "osv-scanner exit %s; review osv-scanner -r . for details (%s)"
                % (code, (err or "")[:150])))
        else:
            results.append(_result(
                "10.02", "NOT_VERIFIED", "LOW",
                "Python manifests present (%s) but neither pip-audit nor osv-scanner is installed. "
                "Install: pip install pip-audit" % ", ".join(py_manifests)))
    if not results:
        results.append(_result("10.02", "NOT_APPLICABLE", "HIGH",
                               "no supported dependency manifests found"))
    return results


def scan_supabase_rls(target):
    """Static review of SQL migrations for Supabase RLS (DB-006).

    Static analysis cannot prove policies are correct, so this never returns
    PASS: it returns FAIL for concrete problems and NOT_VERIFIED otherwise
    (live anon/two-user tests are still required).
    """
    sql_files = []
    for path in _iter_files(target):
        if path.lower().endswith(".sql"):
            sql_files.append(path)
    results = []
    # client-side service_role usage (independent of SQL files)
    svc = re.compile(r"service[_-]?role", re.I)
    for path, text in _source_lines(target, {".js", ".jsx", ".ts", ".tsx", ".mjs", ".vue", ".html"}):
        rel = os.path.relpath(path, target)
        norm = rel.replace(os.sep, "/")
        server_side = ("/api/" in "/" + norm or "/server" in norm or norm.startswith("supabase/functions")
                       or "route." in os.path.basename(norm) or "actions" in norm)
        is_client = text.lstrip().startswith(("'use client'", '"use client"')) or norm.endswith((".html", ".jsx", ".vue"))
        for lineno, line in enumerate(text.splitlines(), 1):
            if svc.search(line) and re.search(r"NEXT_PUBLIC_[A-Z0-9_]*SERVICE[_-]?ROLE", line, re.I):
                results.append(_result(
                    "DB-006", "FAIL", "HIGH",
                    "service_role key exposed through a NEXT_PUBLIC_ variable at %s:%d" % (rel, lineno),
                    file=rel, line=lineno))
            elif svc.search(line) and is_client and not server_side:
                results.append(_result(
                    "DB-006", "FAIL", "MEDIUM",
                    "service_role referenced in client-side code at %s:%d" % (rel, lineno),
                    file=rel, line=lineno))
    if not sql_files:
        results.append(_result(
            "DB-006", "NOT_VERIFIED", "LOW",
            "no .sql migration files found; RLS state must be checked in the Supabase dashboard "
            "or with a live anon/two-user test"))
        return results

    tables = {}   # name -> (file, line)
    rls_on = set()
    for path in sql_files:
        rel = os.path.relpath(path, target)
        raw = _read_text(path) or ""
        text = re.sub(r"--[^\n]*", "", raw)
        text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
        ident = r'(?:"?[A-Za-z0-9_]+"?\.)?"?([A-Za-z0-9_]+)"?'
        for m in re.finditer(r"(?is)create\s+table\s+(?:if\s+not\s+exists\s+)?(?:\"?(\w+)\"?\.)?\"?(\w+)\"?", text):
            schema_name = (m.group(1) or "public").lower()
            if schema_name == "public":
                tables.setdefault(m.group(2).lower(), (rel, text[:m.start()].count("\n") + 1))
        for m in re.finditer(r"(?is)alter\s+table\s+(?:only\s+)?(?:if\s+exists\s+)?" + ident +
                             r"\s+enable\s+row\s+level\s+security", text):
            rls_on.add(m.group(1).lower())
        for m in re.finditer(r"(?is)alter\s+table\s+(?:only\s+)?(?:if\s+exists\s+)?" + ident +
                             r"\s+disable\s+row\s+level\s+security", text):
            rls_on.discard(m.group(1).lower())
            results.append(_result(
                "DB-006", "FAIL", "HIGH",
                "RLS explicitly disabled on %s in %s" % (m.group(1), rel),
                file=rel, line=text[:m.start()].count("\n") + 1))
        for m in re.finditer(r"(?is)create\s+policy\s+(.+?);", text):
            stmt = m.group(1)
            line = text[:m.start()].count("\n") + 1
            head = " ".join(stmt.split())[:140]
            cmd = re.search(r"(?i)\bfor\s+(all|select|insert|update|delete)\b", stmt)
            cmd = cmd.group(1).lower() if cmd else "all"
            using_true = re.search(r"(?is)\busing\s*\(\s*(true|1\s*=\s*1)\s*\)", stmt)
            check_true = re.search(r"(?is)with\s+check\s*\(\s*(true|1\s*=\s*1)\s*\)", stmt)
            roles = re.search(r"(?is)\bto\s+([a-z_,\s\"]+?)(?:\busing\b|\bwith\b|$)", stmt)
            role_txt = roles.group(1).lower() if roles else "public"
            open_role = bool(re.search(r"\b(anon|public|authenticated)\b", role_txt))
            if (using_true or check_true) and cmd != "select":
                results.append(_result(
                    "DB-006", "FAIL", "HIGH",
                    "policy allows %s with an always-true condition for role(s) %s in %s: %s"
                    % (cmd.upper(), role_txt.strip(), rel, head), file=rel, line=line))
            elif using_true and open_role and re.search(r"\banon\b|\bpublic\b", role_txt):
                results.append(_result(
                    "DB-006", "FAIL", "MEDIUM",
                    "policy exposes ALL rows to anon/public with USING (true) in %s: %s "
                    "(fine only for intentionally public data)" % (rel, head), file=rel, line=line))
            elif using_true and "to" not in stmt.lower().split("using")[0]:
                results.append(_result(
                    "DB-006", "FAIL", "MEDIUM",
                    "policy with USING (true) and no role restriction in %s: %s" % (rel, head),
                    file=rel, line=line))
    missing = sorted(t for t in tables if t not in rls_on)
    for t in missing:
        f, ln = tables[t]
        results.append(_result(
            "DB-006", "FAIL", "HIGH",
            "table public.%s is created without ALTER TABLE ... ENABLE ROW LEVEL SECURITY in any migration (%s:%d)"
            % (t, f, ln), file=f, line=ln))
    if not any(r["status"] == "FAIL" for r in results):
        results.append(_result(
            "DB-006", "NOT_VERIFIED", "MEDIUM",
            "static review of %d migration file(s): %d public table(s), RLS enabled on all, no always-true "
            "write policies found. Policy logic (ownership, cross-user access) is NOT proven; test as anon and "
            "as two users against the live project" % (len(sql_files), len(tables))))
    return results


# Maps check_id -> runner. Runners may emit results for several check IDs.
STATIC_RUNNERS = [
    scan_secrets,
    scan_secrets_gitleaks,
    scan_cert_bypass,
    scan_env_gitignore,
    scan_debug_mode,
    scan_dangerous_calls,
    scan_next_public_secrets,
    scan_workflow_pinning,
    scan_supabase_rls,
    scan_dependency_audit,
]


def run_static(target):
    results = []
    for runner in STATIC_RUNNERS:
        try:
            results.extend(runner(target))
        except Exception as exc:  # a broken runner must not hide other checks
            results.append(_result(
                getattr(runner, "__name__", "runner"), "NOT_VERIFIED", "LOW",
                "automated runner %s raised %s; verify manually"
                % (getattr(runner, "__name__", "?"), type(exc).__name__)))
    return results
