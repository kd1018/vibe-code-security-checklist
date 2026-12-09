"""Findings assembly, transparent scoring, Markdown/JSON reports, comparison."""

from __future__ import annotations

import datetime
import json

from . import __version__
from .core import SEVERITIES, SEVERITY_WEIGHTS

ROADMAP_BUCKETS = [
    ("Immediate (fix before anything else ships)", {"CRITICAL"}),
    ("Within 24 hours", {"HIGH"}),
    ("Within 7 days", {"MEDIUM"}),
    ("Within 30 days", {"LOW"}),
    ("Long-term improvements", {"INFORMATIONAL"}),
]

_SCORE_FORMULA = (
    "score = 100 x (sum of severity weights of PASS results) / "
    "(sum of severity weights of VERIFIED checks, i.e. PASS or FAIL, "
    "excluding INFORMATIONAL). Weights: CRITICAL=10, HIGH=5, MEDIUM=2, LOW=1. "
    "NOT_VERIFIED and NOT_APPLICABLE checks are excluded from the score; "
    "they are reported separately as coverage (verified weight / applicable weight) "
    "so a low-coverage score is never mistaken for a full assessment. "
    "If no check could be verified the score is not computed."
)

_SCORE_LIMITATIONS = (
    "The score measures only the checks this tool could evaluate, weighted by "
    "severity. It is not a guarantee of security: manual-only checks may be "
    "unverified, automated checks have false positives and negatives, and "
    "areas outside the discovered technology profile were not tested."
)


def build_findings(applicable, results):
    """Merge runner results into one finding per applicable check.

    Checks with no automated result become NOT_VERIFIED with a pointer to the
    manual verification method. A check with both PASS and FAIL runner results
    is FAIL (a failure always outweighs a pass for the same check).
    """
    by_check = {}
    for res in results:
        cid = res.get("check_id")
        by_check.setdefault(cid, []).append(res)

    findings = []
    counters = {}
    for check in applicable:
        cid = check["id"]
        runs = by_check.pop(cid, [])
        status = _merge_status(runs)
        if runs:
            best = _pick_evidence(runs)
            confidence = best.get("confidence", "MEDIUM")
            evidence = "; ".join(
                r["evidence"] for r in runs if r.get("evidence"))[:2000]
            file = best.get("file")
            line = best.get("line")
        else:
            status = "NOT_VERIFIED"
            confidence = "LOW"
            evidence = ("No automated verifier for this check. Verify manually: "
                        + check["verification"]["method"])
            file = line = None
        counters[status] = counters.get(status, 0) + 1
        findings.append({
            "finding_id": "F-%04d" % (len(findings) + 1),
            "check_id": cid,
            "category": check["category"],
            "severity": check["severity"],
            "confidence": confidence,
            "status": status,
            "file": file,
            "line": line,
            "evidence": evidence,
            "explanation": check["description"],
            "impact": "; ".join(check["verification"]["fail_conditions"]),
            "preconditions": check["verification"].get("preconditions", []),
            "remediation": check["remediation"],
            "secure_pattern": check.get("secure_pattern"),
            "retest": check["retest"],
        })
    # Runner results for checks not in the applicable set are still reported
    # (a scanner may fire on a universal check): attach as informational.
    for cid, runs in sorted(by_check.items()):
        for res in runs:
            if res.get("status") == "FAIL":
                counters["FAIL"] = counters.get("FAIL", 0) + 1
                findings.append({
                    "finding_id": "F-%04d" % (len(findings) + 1),
                    "check_id": cid,
                    "category": "automated-scan",
                    "severity": "MEDIUM",
                    "confidence": res.get("confidence", "MEDIUM"),
                    "status": "FAIL",
                    "file": res.get("file"),
                    "line": res.get("line"),
                    "evidence": res.get("evidence", ""),
                    "explanation": "Automated scanner finding outside the selected check set.",
                    "impact": "Review the scanner evidence.",
                    "preconditions": [],
                    "remediation": "Investigate and remediate per the matching checklist item.",
                    "secure_pattern": None,
                    "retest": "Re-run the audit after the fix.",
                })
    return findings, counters


def _merge_status(runs):
    if not runs:
        return None
    order = {"FAIL": 0, "NOT_VERIFIED": 1, "INFORMATIONAL": 2, "PASS": 3, "NOT_APPLICABLE": 4}
    return sorted((r.get("status", "NOT_VERIFIED") for r in runs), key=lambda s: order.get(s, 1))[0]


def _pick_evidence(runs):
    for wanted in ("FAIL", "NOT_VERIFIED", "PASS"):
        for r in runs:
            if r.get("status") == wanted:
                return r
    return runs[0]


def summarize(applicable, skipped, counters):
    total = counters.get("PASS", 0) + counters.get("FAIL", 0) + counters.get(
        "NOT_VERIFIED", 0) + counters.get("INFORMATIONAL", 0)
    return {
        "total_checks": total,
        "applicable": len(applicable),
        "passed": counters.get("PASS", 0),
        "failed": counters.get("FAIL", 0),
        "not_applicable": len(skipped) + counters.get("NOT_APPLICABLE", 0),
        "not_verified": counters.get("NOT_VERIFIED", 0),
        "informational": counters.get("INFORMATIONAL", 0),
        "skipped": skipped,
    }


def score(applicable, findings):
    status_by_check = {f["check_id"]: f["status"] for f in findings}
    passed_weight = 0
    verified_weight = 0
    total_weight = 0
    for check in applicable:
        if check["severity"] == "INFORMATIONAL":
            continue
        weight = SEVERITY_WEIGHTS[check["severity"]]
        total_weight += weight
        status = status_by_check.get(check["id"])
        if status == "PASS":
            passed_weight += weight
            verified_weight += weight
        elif status == "FAIL":
            verified_weight += weight
    value = round(100.0 * passed_weight / verified_weight, 1) if verified_weight else None
    coverage = round(100.0 * verified_weight / total_weight, 1) if total_weight else 0.0
    return {
        "value": value if value is not None else -1,
        "coverage": coverage,
        "formula": _SCORE_FORMULA,
        "limitations": _SCORE_LIMITATIONS,
    }


def overall_risk(findings):
    by_sev = {s: 0 for s in SEVERITIES}
    for f in findings:
        if f["status"] == "FAIL":
            by_sev[f["severity"]] = by_sev.get(f["severity"], 0) + 1
    if by_sev["CRITICAL"]:
        return "CRITICAL", by_sev
    if by_sev["HIGH"]:
        return "HIGH", by_sev
    if by_sev["MEDIUM"]:
        return "MEDIUM", by_sev
    if by_sev["LOW"]:
        return "LOW", by_sev
    return "LOW (no confirmed failures)", by_sev


def build_result(target, profile, mode, applicable, skipped, results):
    findings, counters = build_findings(applicable, results)
    return {
        "tool_version": __version__,
        "target": target,
        "generated_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "mode": mode,
        "profile": profile,
        "summary": summarize(applicable, skipped, counters),
        "score": score(applicable, findings),
        "findings": findings,
    }


def roadmap(findings):
    buckets = []
    failures = [f for f in findings if f["status"] == "FAIL"]
    for label, sevs in ROADMAP_BUCKETS:
        items = [f for f in failures if f["severity"] in sevs]
        if items:
            buckets.append({
                "timeframe": label,
                "items": [{"finding_id": f["finding_id"], "check_id": f["check_id"],
                           "severity": f["severity"], "title": f["explanation"][:120],
                           "remediation": f["remediation"]} for f in items],
            })
    return buckets


def compare(old_result, new_result):
    """Compare two audit results by check_id and status."""
    old = {f["check_id"]: f for f in old_result.get("findings", [])}
    new = {f["check_id"]: f for f in new_result.get("findings", [])}
    out = {"new": [], "resolved": [], "reopened": [], "unchanged": [],
           "newly_applicable": [], "risk_change": {}}
    for cid, f in sorted(new.items()):
        prev = old.get(cid)
        if prev is None:
            if f["status"] == "FAIL":
                out["new"].append(cid)
            out["newly_applicable"].append(cid)
            continue
        if prev["status"] == f["status"]:
            out["unchanged"].append(cid)
        elif prev["status"] == "FAIL" and f["status"] == "PASS":
            out["resolved"].append(cid)
        elif prev["status"] == "PASS" and f["status"] == "FAIL":
            out["reopened"].append(cid)
        elif f["status"] == "FAIL":
            out["new"].append(cid)
        elif prev["status"] == "FAIL" and f["status"] in ("NOT_VERIFIED", "NOT_APPLICABLE"):
            out["unchanged"].append(cid)  # never hide a failure behind reclassification
    old_score = old_result.get("score", {}).get("value", -1)
    new_score = new_result.get("score", {}).get("value", -1)
    out["risk_change"] = {"old_score": old_score, "new_score": new_score}
    return out


def to_json(result):
    return json.dumps(result, indent=2, sort_keys=False, ensure_ascii=False)


def to_markdown(result):
    risk, by_sev = overall_risk(result["findings"])
    s = result["summary"]
    lines = []
    lines.append("# Security Audit Report")
    lines.append("")
    lines.append("- Target: `%s`" % result["target"])
    lines.append("- Generated: %s by engine v%s (mode: %s)"
                 % (result["generated_at"], result["tool_version"], result["mode"]))
    if result.get("profile", {}).get("live_url"):
        lines.append("- Live URL: %s" % result["profile"]["live_url"])
    lines.append("")
    lines.append("## Executive summary")
    lines.append("")
    lines.append("- Overall risk: **%s**" % risk)
    lines.append("- Applicable checks: %d (of %d total in registry scope)"
                 % (s["applicable"], s["total_checks"]))
    lines.append("- Passed: %d | Failed: %d | Not verified: %d | Not applicable: %d | Informational: %d"
                 % (s["passed"], s["failed"], s["not_verified"], s["not_applicable"], s["informational"]))
    lines.append("- Failed by severity: "
                 + ", ".join("%s=%d" % (sev, by_sev[sev]) for sev in SEVERITIES))
    score = result["score"]
    if score["value"] >= 0:
        lines.append("- Security score (verified checks only): **%.1f / 100**" % score["value"])
    else:
        lines.append("- Security score: not computed (no check could be verified)")
    lines.append("- Verification coverage: **%.1f%%** of applicable severity weight. "
                 "A score with low coverage says little about the unverified checks."
                 % score.get("coverage", 0.0))
    lines.append("")
    lines.append("Top recommendations:")
    failures = [f for f in result["findings"] if f["status"] == "FAIL"]
    failures.sort(key=lambda f: SEVERITIES.index(f["severity"]))
    for f in failures[:5]:
        lines.append("1. **%s** (%s, %s): %s" % (f["check_id"], f["severity"], f["confidence"], f["remediation"][:160]))
    if not failures:
        lines.append("1. No confirmed failures. Review NOT_VERIFIED checks before relying on this result.")
    lines.append("")
    lines.append("## Findings")
    lines.append("")
    lines.append("| ID | Check | Severity | Confidence | Status | Location |")
    lines.append("|---|---|---|---|---|---|")
    for f in result["findings"]:
        loc = ("%s:%s" % (f["file"], f["line"])) if f.get("file") else "-"
        lines.append("| %s | %s | %s | %s | %s | %s |"
                     % (f["finding_id"], f["check_id"], f["severity"],
                        f["confidence"], f["status"], loc))
    lines.append("")
    lines.append("## Finding details")
    for f in result["findings"]:
        lines.append("")
        lines.append("### %s — %s (%s)" % (f["finding_id"], f["check_id"], f["status"]))
        lines.append("")
        lines.append("- Category: %s" % f["category"])
        lines.append("- Severity: %s | Confidence: %s" % (f["severity"], f["confidence"]))
        if f.get("file"):
            lines.append("- Location: `%s:%s`" % (f["file"], f.get("line") or ""))
        lines.append("- Evidence: %s" % (f["evidence"] or "none"))
        lines.append("- Explanation: %s" % f["explanation"])
        lines.append("- Attack impact: %s" % f["impact"])
        if f.get("preconditions"):
            lines.append("- Preconditions: %s" % "; ".join(f["preconditions"]))
        lines.append("- Remediation: %s" % f["remediation"])
        if f.get("secure_pattern"):
            lines.append("- Suggested secure pattern: `%s`" % f["secure_pattern"])
        lines.append("- Retest: %s" % f["retest"])
    lines.append("")
    lines.append("## Remediation roadmap")
    buckets = roadmap(result["findings"])
    if not buckets:
        lines.append("")
        lines.append("No open failures. Address NOT_VERIFIED checks to raise confidence.")
    for bucket in buckets:
        lines.append("")
        lines.append("### %s" % bucket["timeframe"])
        for item in bucket["items"]:
            lines.append("- **%s / %s** (%s): %s"
                         % (item["finding_id"], item["check_id"], item["severity"], item["remediation"]))
    skipped = s.get("skipped") or []
    if skipped:
        lines.append("")
        lines.append("## Checks skipped as not applicable")
        lines.append("")
        for entry in skipped[:50]:
            lines.append("- %s: %s" % (entry["check_id"], entry["reason"]))
    lines.append("")
    lines.append("## Score transparency")
    lines.append("")
    lines.append("- Formula: %s" % score["formula"])
    lines.append("- Limitations: %s" % score["limitations"])
    lines.append("")
    lines.append("---")
    lines.append("This report combines automated evidence with check definitions. "
                 "Automated results are a starting point: confirm FAIL items manually, "
                 "and treat NOT_VERIFIED items as open work, not passes. "
                 "No automated audit proves an application is fully secure.")
    return "\n".join(lines) + "\n"
