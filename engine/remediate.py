"""Approved-remediation mode.

Mode 1 (audit) never touches the target. Mode 2 (remediate) prints a
prioritized plan and changes files only when (a) the finding was explicitly
approved in an approval file and (b) a registered safe fixer exists for it.
Fixers make small additive changes, never weaken controls, and log every
modification so before/after audits can be compared.
"""

from __future__ import annotations

import datetime
import json
import os

from .core import SEVERITIES
from .report import roadmap

APPROVAL_HINT = (
    "Create an approval file, e.g. approvals.json: "
    '{"approved_by": "<you>", "approved_findings": ["F-0001", ...], '
    '"approved_fixers": ["FIX-ENV-GITIGNORE", ...]} and pass --approve-file.'
)


def _fix_env_gitignore(target, finding):
    """FIX-ENV-GITIGNORE: ensure .env* entries are ignored (check 01.04)."""
    gitignore = os.path.join(target, ".gitignore")
    needed = [".env", ".env.local", ".env.*.local", ".env.production"]
    existing = ""
    if os.path.exists(gitignore):
        with open(gitignore, "r", encoding="utf-8", errors="replace") as fh:
            existing = fh.read()
    missing = [e for e in needed if e not in existing.split()]
    if not missing:
        return {"changed": False, "detail": ".gitignore already covers .env entries"}
    with open(gitignore, "a", encoding="utf-8") as fh:
        if existing and not existing.endswith("\n"):
            fh.write("\n")
        fh.write("# Added by security-audit FIX-ENV-GITIGNORE\n")
        for entry in missing:
            fh.write(entry + "\n")
    return {"changed": True, "files": [".gitignore"],
            "detail": "appended ignore rules: %s" % ", ".join(missing)}


def _fix_secret_scan_ci(target, finding):
    """FIX-GITLEAKS-CI: add a gitleaks workflow (checks 01.01/01.02 follow-up)."""
    wf_dir = os.path.join(target, ".github", "workflows")
    dest = os.path.join(wf_dir, "secret-scan.yml")
    if os.path.exists(dest):
        return {"changed": False, "detail": "secret-scan.yml already exists"}
    content = (
        "name: secret-scan\n"
        "on: [push, pull_request]\n"
        "permissions:\n  contents: read\n"
        "jobs:\n"
        "  gitleaks:\n"
        "    runs-on: ubuntu-latest\n"
        "    steps:\n"
        "      - uses: actions/checkout@08c6903cd8c0fde910a37f88322edcfb5dd907a8 # v5.0.0\n"
        "        with:\n          fetch-depth: 0\n"
        "      - uses: gitleaks/gitleaks-action@ff98106e4c7b2bc287b24eaf42907196329070c7 # v2.3.7\n"
        "        env:\n          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}\n"
    )
    os.makedirs(wf_dir, exist_ok=True)
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(content)
    return {"changed": True, "files": [".github/workflows/secret-scan.yml"],
            "detail": "added pinned gitleaks workflow (additive file, no secrets in logs)"}


FIXERS = {
    "FIX-ENV-GITIGNORE": {
        "description": "Append .env ignore rules to .gitignore",
        "check_ids": ["01.04"],
        "apply": _fix_env_gitignore,
    },
    "FIX-GITLEAKS-CI": {
        "description": "Add a pinned gitleaks GitHub Actions workflow",
        "check_ids": ["01.01", "01.02"],
        "apply": _fix_secret_scan_ci,
    },
}


def load_approvals(path):
    with open(path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict) or not data.get("approved_findings"):
        raise ValueError("approval file must define approved_findings")
    return data


def build_plan(result):
    """Prioritized remediation plan (no changes)."""
    lines = ["# Remediation plan", ""]
    failures = [f for f in result["findings"] if f["status"] == "FAIL"]
    failures.sort(key=lambda f: SEVERITIES.index(f["severity"]))
    for bucket in roadmap(result["findings"]):
        lines.append("## %s" % bucket["timeframe"])
        for item in bucket["items"]:
            fixers = [fid for fid, fx in FIXERS.items() if item["check_id"] in fx["check_ids"]]
            auto = (" automated fixer available: %s" % ", ".join(fixers)) if fixers else " manual fix"
            lines.append("- %s (%s, %s): %s [%s]"
                         % (item["finding_id"], item["check_id"], item["severity"],
                            item["remediation"], auto))
        lines.append("")
    unverified = [f for f in result["findings"] if f["status"] == "NOT_VERIFIED"]
    lines.append("## Requires manual verification (%d checks)" % len(unverified))
    lines.append("These were not tested automatically; verify before relying on the score.")
    lines.append("")
    lines.append("Approval: no file changes happen without an approval file. " + APPROVAL_HINT)
    return "\n".join(lines), failures


def apply_remediation(result, target, approvals):
    """Apply approved safe fixers. Returns a remediation log entry list."""
    approved_findings = set(approvals.get("approved_findings", []))
    approved_fixers = set(approvals.get("approved_fixers", []))
    log = {
        "applied_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "approved_by": approvals.get("approved_by", "unknown"),
        "changes": [],
        "skipped": [],
    }
    for finding in result["findings"]:
        if finding["status"] != "FAIL" or finding["finding_id"] not in approved_findings:
            continue
        matched = [fid for fid, fx in FIXERS.items()
                   if finding["check_id"] in fx["check_ids"] and fid in approved_fixers]
        if not matched:
            log["skipped"].append({
                "finding_id": finding["finding_id"],
                "reason": "no approved automated fixer; apply the remediation manually",
            })
            continue
        for fid in matched:
            outcome = FIXERS[fid]["apply"](target, finding)
            log["changes"].append({
                "finding_id": finding["finding_id"],
                "fixer": fid,
                "what_was_wrong": finding["explanation"],
                "why_dangerous": finding["impact"],
                "outcome": outcome,
            })
    return log
