#!/usr/bin/env python3
"""audit.py - main orchestration CLI.

Modes:
  audit (default): read-only discovery + safe automated checks + report.
  remediate: prints the plan; changes files only with --approve-file.

Live URL checks run only with --i-am-authorized (see Phase 7 safety rules).
"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from engine import core, discovery, remediate, report, scanners  # noqa: E402

AUTHORIZATION_TEXT = (
    "Live checks send benign read-only requests (GET/HEAD/OPTIONS) to the URL. "
    "Run them only on systems you own or have written permission to test."
)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Security audit orchestrator (read-only by default).")
    ap.add_argument("--target", required=True, help="Path to the project to audit.")
    ap.add_argument("--url", help="Live base URL for read-only HTTP checks.")
    ap.add_argument("--mode", choices=["audit", "remediate"], default="audit")
    ap.add_argument("--approve-file", help="Approval JSON for remediation changes.")
    ap.add_argument("--output", default="audit-output", help="Directory for results.")
    ap.add_argument("--format", choices=["json", "markdown", "both"], default="both")
    ap.add_argument("--compare", help="Previous audit-result JSON to compare against.")
    ap.add_argument("--i-am-authorized", action="store_true",
                    help="Confirm written authorization for live URL checks.")
    ap.add_argument("--offline", action="store_true",
                    help="Skip live URL checks and network-dependent tools.")
    ap.add_argument("--fail-on", choices=["CRITICAL", "HIGH", "MEDIUM", "LOW"],
                    help="Exit 1 when failures at or above this severity exist (for CI).")
    args = ap.parse_args(argv)

    target = os.path.abspath(args.target)
    if not os.path.isdir(target):
        print("error: target %s is not a directory" % target, file=sys.stderr)
        return 2
    os.makedirs(args.output, exist_ok=True)

    profile = discovery.discover(target, live_url=args.url)
    print("discovery: %d files, technologies: %s"
          % (profile["files_scanned"], ", ".join(profile["technologies"]) or "none"))

    registry, errors = core.load_registry()
    if errors:
        print("registry errors:", file=sys.stderr)
        for err in errors:
            print("  " + err, file=sys.stderr)
        return 2

    applicable, skipped = core.select_checks(registry, profile)
    print("checks: %d applicable, %d skipped as not applicable"
          % (len(applicable), len(skipped)))

    results = scanners.run_static(target)

    if args.url and not args.offline:
        if not args.i_am_authorized:
            print("refusing live URL checks: pass --i-am-authorized after confirming "
                  "written authorization. " + AUTHORIZATION_TEXT, file=sys.stderr)
        else:
            from engine import httpchecks
            results.extend(httpchecks.run_http_checks(args.url))
    elif args.url and args.offline:
        print("offline mode: skipping live URL checks")

    result = report.build_result(target, profile, args.mode, applicable, skipped, results)

    json_path = os.path.join(args.output, "audit-result.json")
    with open(json_path, "w", encoding="utf-8") as fh:
        fh.write(report.to_json(result))
    print("wrote %s" % json_path)
    if args.format in ("markdown", "both"):
        md_path = os.path.join(args.output, "audit-report.md")
        with open(md_path, "w", encoding="utf-8") as fh:
            fh.write(report.to_markdown(result))
        print("wrote %s" % md_path)

    if args.compare:
        with open(args.compare, "r", encoding="utf-8") as fh:
            old = json.load(fh)
        diff = report.compare(old, result)
        diff_path = os.path.join(args.output, "comparison.json")
        with open(diff_path, "w", encoding="utf-8") as fh:
            json.dump(diff, fh, indent=2)
        print("comparison: %d new, %d resolved, %d reopened, %d unchanged"
              % (len(diff["new"]), len(diff["resolved"]), len(diff["reopened"]),
                 len(diff["unchanged"])))

    if args.mode == "remediate":
        plan, _failures = remediate.build_plan(result)
        plan_path = os.path.join(args.output, "remediation-plan.md")
        with open(plan_path, "w", encoding="utf-8") as fh:
            fh.write(plan)
        print("wrote %s" % plan_path)
        if not args.approve_file:
            print("no --approve-file: no files were changed. " + remediate.APPROVAL_HINT)
        else:
            approvals = remediate.load_approvals(args.approve_file)
            log = remediate.apply_remediation(result, target, approvals)
            log_path = os.path.join(args.output, "remediation-log.json")
            with open(log_path, "w", encoding="utf-8") as fh:
                json.dump(log, fh, indent=2)
            print("remediation: %d change(s), %d skipped; log at %s"
                  % (len(log["changes"]), len(log["skipped"]), log_path))

    if args.fail_on:
        order = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]
        threshold = order.index(args.fail_on)
        failing = [f for f in result["findings"]
                   if f["status"] == "FAIL" and order.index(f["severity"]) >= threshold]
        if failing:
            print("FAIL: %d finding(s) at or above %s" % (len(failing), args.fail_on))
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
