#!/usr/bin/env python3
"""Generate Markdown reports, scores, roadmaps, and comparisons from an
audit-result JSON produced by tools/audit.py."""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import report

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="audit-result.json")
    ap.add_argument("--output", help="write markdown here (default stdout)")
    ap.add_argument("--compare", help="previous audit-result.json")
    args = ap.parse_args()
    with open(args.input, encoding="utf-8") as fh:
        result = json.load(fh)
    md = report.to_markdown(result)
    if args.compare:
        with open(args.compare, encoding="utf-8") as fh:
            diff = report.compare(json.load(fh), result)
        md += "\n## Comparison with previous audit\n\n"
        md += "- New failures: %s\n" % (", ".join(diff["new"]) or "none")
        md += "- Resolved: %s\n" % (", ".join(diff["resolved"]) or "none")
        md += "- Reopened: %s\n" % (", ".join(diff["reopened"]) or "none")
        md += "- Unchanged: %d\n" % len(diff["unchanged"])
        md += "- Score: %s -> %s\n" % (diff["risk_change"]["old_score"], diff["risk_change"]["new_score"])
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(md)
        print("wrote %s" % args.output)
    else:
        print(md)
    return 0

if __name__ == "__main__":
    sys.exit(main())
