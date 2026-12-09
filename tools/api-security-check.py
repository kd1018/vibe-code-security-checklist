#!/usr/bin/env python3
"""Read-only HTTP checks against a live URL (headers, cookies, CORS, exposed files).
Requires --i-am-authorized: run only on systems you own or may test in writing."""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import httpchecks

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--i-am-authorized", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    if not args.i_am_authorized:
        print("refusing: pass --i-am-authorized after confirming written authorization",
              file=sys.stderr)
        return 2
    results = httpchecks.run_http_checks(args.url)
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print("[%s] %s: %s" % (r["status"], r["check_id"], r["evidence"]))
    return 1 if any(r["status"] == "FAIL" for r in results) else 0

if __name__ == "__main__":
    sys.exit(main())
