"""Parser for the original 18 Markdown checklist parts.

Converts checklists/*.md table rows into structured check definitions without
changing their meaning: ID, title, verification method, and pass condition are
copied verbatim; severity, automation class, and technologies are inferred
metadata added on top. A round-trip comparison (--verify in
tools/build-original-registry.py, and tests/unit/test_original_sync.py) proves
the generated checks/original.json matches the Markdown source exactly.
"""

from __future__ import annotations

import os
import re

_REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKLISTS_DIR = os.path.join(_REPO_ROOT, "checklists")

ROW_RE = re.compile(r"^\| \[ \] \| ([0-9]{2}\.[0-9]{2}) \| (.*?) \| (.*?) \| (.*?) \|\s*$")
PART_TITLE_RE = re.compile(r"^# Part (\d+): (.*)$")

PART_SEVERITY = {
    "01": "HIGH", "02": "HIGH", "03": "HIGH", "04": "HIGH", "05": "HIGH",
    "06": "MEDIUM", "07": "MEDIUM", "08": "HIGH", "09": "MEDIUM", "10": "HIGH",
    "11": "HIGH", "12": "HIGH", "13": "MEDIUM", "14": "MEDIUM", "15": "MEDIUM",
    "16": "MEDIUM", "17": "HIGH", "18": "LOW",
}

CRITICAL_KEYWORDS = [
    "secret", "api key", "rls", "row level", "injection", "idor", "bola",
    "auth", "password", "token", "webhook signature", "encryption key",
    "credentials", "private key",
]

EXTERNAL_TOOLS = [
    "gitleaks", "trufflehog", "trivy", "npm audit", "pip-audit", "osv-scanner",
    "semgrep", "bandit", "nuclei", "zap", "burp", "ssl labs", "depcheck",
    "syft", "npm view", "npm ls", "snyk", "checkov", "detect-secrets",
]

SEMI_AUTO_HINTS = ["grep", "search", "curl", "run ", "git ", "scan", "test the", "call each", "send "]
DOC_HINTS = ["document", "confirm the", "policy", "review the process", "runbook", "tabletop"]

TECH_KEYWORDS = {
    "supabase": ["supabase"], "firebase": ["firebase"],
    "stripe": ["stripe"], "payments": ["stripe", "payment", "checkout", "webhook"],
    "llm": ["llm", "prompt", "model", "assistant", "retrieval", "rag"],
    "nextjs": ["next.js", "nextjs"], "mobile": ["mobile", "ios", "android"],
    "desktop": ["desktop", "electron"], "graphql": ["graphql"],
    "websockets": ["websocket"], "docker": ["container", "docker", "image"],
    "github-actions": ["github actions", "workflow", "ci "],
}


def _infer_severity(part, title, verify):
    text = (title + " " + verify).lower()
    if any(k in text for k in CRITICAL_KEYWORDS):
        return "CRITICAL" if part in ("01", "03", "12") else "HIGH"
    return PART_SEVERITY.get(part, "MEDIUM")


def _infer_automation(verify):
    text = verify.lower()
    if any(t in text for t in EXTERNAL_TOOLS):
        return "external-tool"
    if any(h in text for h in DOC_HINTS):
        return "documentation-only"
    if any(h in text for h in SEMI_AUTO_HINTS):
        return "semi-automated"
    return "manual"


def _infer_technologies(part, title, verify):
    text = (title + " " + verify).lower()
    techs = sorted({tech for tech, keys in TECH_KEYWORDS.items() if any(k in text for k in keys)})
    return techs


def parse_checklists(checklists_dir=None):
    """Parse all checklist parts. Returns (checks list, part metadata)."""
    checklists_dir = checklists_dir or CHECKLISTS_DIR
    checks = []
    parts = {}
    for name in sorted(os.listdir(checklists_dir)):
        if not re.match(r"^\d{2}-.*\.md$", name):
            continue
        path = os.path.join(checklists_dir, name)
        with open(path, "r", encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        part_no = name[:2]
        part_title = ""
        for line in lines:
            m = PART_TITLE_RE.match(line)
            if m:
                part_title = m.group(2).strip()
                break
        parts[part_no] = {"file": "checklists/%s" % name, "title": part_title}
        for line in lines:
            row = ROW_RE.match(line)
            if not row:
                continue
            cid, title, verify, pass_when = (row.group(i).strip() for i in (1, 2, 3, 4))
            checks.append({
                "id": cid,
                "category": "part-%s %s" % (part_no, part_title),
                "title": title,
                "description": "Original checklist item %s: %s." % (cid, title),
                "technologies": _infer_technologies(part_no, title, verify),
                "severity": _infer_severity(part_no, title, verify),
                "automation": _infer_automation(verify),
                "verification": {
                    "method": verify,
                    "tools": [],
                    "preconditions": [],
                    "expected_secure_behavior": pass_when,
                    "fail_conditions": ["Pass condition not met: %s" % pass_when],
                },
                "evidence": ["Request/response, command output, or file and line, per the verification method"],
                "remediation": "Remediate so the pass condition holds: %s" % pass_when,
                "retest": "Re-run the verification method after the fix and record new evidence.",
                "related": [],
                "origin": {"file": "checklists/%s" % name, "part": part_no},
            })
    return checks, parts


def to_registry_document(checklists_dir=None):
    checks, parts = parse_checklists(checklists_dir)
    for c in checks:
        c.pop("origin", None)
    return {
        "domain": "original-18-parts",
        "source": "Generated from checklists/*.md by tools/build-original-registry.py; "
                  "the Markdown files remain the human-readable source of truth.",
        "parts": parts,
        "checks": checks,
    }
