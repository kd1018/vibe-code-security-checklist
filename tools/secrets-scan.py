#!/usr/bin/env python3
"""Scan a tree for secrets. Builtin regex scan always runs; gitleaks and
detect-secrets are used when installed. All values are redacted in output."""
import argparse, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import scanners

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", required=True)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    results = scanners.scan_secrets(args.target) + scanners.scan_secrets_gitleaks(args.target)
    missing = [t for t in ("gitleaks", "detect-secrets") if not shutil.which(t)]
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print("[%s] %s (%s) %s" % (r["status"], r["check_id"], r["confidence"], r["evidence"]))
        if missing:
            print("NOT VERIFIED (tools missing): %s - install for deeper scanning" % ", ".join(missing))
    return 1 if any(r["status"] == "FAIL" for r in results) else 0

if __name__ == "__main__":
    sys.exit(main())
