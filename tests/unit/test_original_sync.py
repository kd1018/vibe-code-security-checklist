"""QA: all 199 original checks remain present and unchanged vs checklists/*.md."""
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestOriginalSync(unittest.TestCase):
    def test_registry_matches_markdown(self):
        proc = subprocess.run(
            [sys.executable, os.path.join(ROOT, "tools", "build-original-registry.py"),
             "--verify"], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)

    def test_199_checks_with_verbatim_fields(self):
        with open(os.path.join(ROOT, "checks", "original.json"), encoding="utf-8") as fh:
            doc = json.load(fh)
        self.assertEqual(len(doc["checks"]), 199)
        rows = {}
        for name in os.listdir(os.path.join(ROOT, "checklists")):
            if not re.match(r"^\d{2}-", name):
                continue
            with open(os.path.join(ROOT, "checklists", name), encoding="utf-8") as fh:
                for line in fh:
                    m = re.match(r"^\| \[ \] \| ([0-9.]+) \| (.*?) \| (.*?) \| (.*?) \|", line)
                    if m:
                        rows[m.group(1).strip()] = (m.group(2).strip(), m.group(3).strip(),
                                                    m.group(4).strip())
        self.assertEqual(len(rows), 199)
        for check in doc["checks"]:
            title, verify, pass_when = rows[check["id"]]
            self.assertEqual(check["title"], title)
            self.assertEqual(check["verification"]["method"], verify)
            self.assertEqual(check["verification"]["expected_secure_behavior"], pass_when)


if __name__ == "__main__":
    unittest.main()
