#!/usr/bin/env python3
"""Print the discovery profile (technologies + evidence) for a project."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import discovery

def main():
    if len(sys.argv) < 2:
        print("usage: project-discovery.py <target> [--url URL]", file=sys.stderr)
        return 2
    url = sys.argv[sys.argv.index("--url") + 1] if "--url" in sys.argv else None
    print(json.dumps(discovery.discover(sys.argv[1], live_url=url), indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
