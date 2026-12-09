#!/usr/bin/env python3
"""Regenerate checks/original.json from checklists/*.md, or verify it is in sync.

Usage:
  python3 tools/build-original-registry.py            # regenerate
  python3 tools/build-original-registry.py --verify   # exit 1 if out of sync
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from engine.core import CHECKS_DIR, load_schemas  # noqa: E402
from engine import original, schema  # noqa: E402

OUT_PATH = os.path.join(CHECKS_DIR, "original.json")


def main():
    verify = "--verify" in sys.argv
    doc = original.to_registry_document()
    check_schema = load_schemas()["check"]
    errors = []
    ids = set()
    for entry in doc["checks"]:
        errors += schema.validate(entry, check_schema, path="original.json:%s" % entry.get("id"))
        if entry["id"] in ids:
            errors.append("duplicate id %s" % entry["id"])
        ids.add(entry["id"])
    if errors:
        for err in errors:
            print("SCHEMA ERROR: %s" % err, file=sys.stderr)
        return 1
    rendered = json.dumps(doc, indent=2, ensure_ascii=False, sort_keys=False) + "\n"
    if verify:
        if not os.path.exists(OUT_PATH):
            print("OUT OF SYNC: %s missing" % OUT_PATH, file=sys.stderr)
            return 1
        with open(OUT_PATH, "r", encoding="utf-8") as fh:
            current = fh.read()
        if current != rendered:
            print("OUT OF SYNC: checks/original.json differs from checklists/*.md; "
                  "run tools/build-original-registry.py" , file=sys.stderr)
            return 1
        print("OK: checks/original.json matches checklists/*.md (%d checks)" % len(doc["checks"]))
        return 0
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(rendered)
    print("wrote %s (%d checks from %d parts)"
          % (OUT_PATH, len(doc["checks"]), len(doc["parts"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
