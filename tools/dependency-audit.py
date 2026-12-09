#!/usr/bin/env python3
"""Capability-aware dependency audit: npm audit, pip-audit, osv-scanner, trivy.
Missing tools are reported as NOT VERIFIED with install guidance, never skipped."""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import scanners

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", required=True)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    results = scanners.scan_dependency_audit(args.target)
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print("[%s] %s: %s" % (r["status"], r["confidence"], r["evidence"]))
    return 1 if any(r["status"] == "FAIL" for r in results) else 0

if __name__ == "__main__":
    sys.exit(main())
