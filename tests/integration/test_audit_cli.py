import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)

from engine import core, schema  # noqa: E402

FIXTURE = os.path.join(ROOT, "tests", "fixtures", "vulnerable-app")


class TestReadOnly(unittest.TestCase):
    def _hash_tree(self, path):
        hashes = {}
        for root, _d, files in os.walk(path):
            for name in files:
                p = os.path.join(root, name)
                with open(p, "rb") as fh:
                    import hashlib
                    hashes[os.path.relpath(p, path)] = hashlib.sha256(fh.read()).hexdigest()
        return hashes

    def test_audit_does_not_modify_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "app")
            shutil.copytree(FIXTURE, target)
            before = self._hash_tree(target)
            out = os.path.join(tmp, "out")
            proc = subprocess.run(
                [sys.executable, os.path.join(ROOT, "tools", "audit.py"),
                 "--target", target, "--output", out, "--offline"],
                capture_output=True, text=True, timeout=300)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertEqual(before, self._hash_tree(target))

    def test_audit_result_validates_against_schema(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "app")
            shutil.copytree(FIXTURE, target)
            out = os.path.join(tmp, "out")
            subprocess.run(
                [sys.executable, os.path.join(ROOT, "tools", "audit.py"),
                 "--target", target, "--output", out, "--offline"],
                capture_output=True, text=True, timeout=300)
            with open(os.path.join(out, "audit-result.json")) as fh:
                result = json.load(fh)
            errors = schema.validate(result, core.load_schemas()["audit_result"])
            self.assertEqual(errors, [])
            statuses = {f["check_id"]: f["status"] for f in result["findings"]}
            self.assertEqual(statuses.get("PY-001"), "FAIL")
            self.assertEqual(statuses.get("JS-001"), "FAIL")
            self.assertIn("NOT_VERIFIED", set(statuses.values()))

    def test_report_contains_no_full_secrets(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "app")
            shutil.copytree(FIXTURE, target)
            out = os.path.join(tmp, "out")
            subprocess.run(
                [sys.executable, os.path.join(ROOT, "tools", "audit.py"),
                 "--target", target, "--output", out, "--offline"],
                capture_output=True, text=True, timeout=300)
            with open(os.path.join(out, "audit-report.md")) as fh:
                md = fh.read()
            self.assertNotIn("AKIAIOSFODNN7EXAMPLE", md)
            self.assertNotIn("super-secret-value-for-tests", md)

    def test_remediation_requires_approval(self):
        from engine import remediate
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "app")
            shutil.copytree(FIXTURE, target)
            result = {"findings": [{
                "finding_id": "F-0001", "check_id": "01.04", "category": "c",
                "severity": "HIGH", "confidence": "HIGH", "status": "FAIL",
                "evidence": "", "explanation": "env not ignored", "impact": "leak",
                "remediation": "ignore it", "retest": "rerun"}]}
            # no approvals: nothing applied
            plan, _ = remediate.build_plan(result)
            self.assertIn("Approval", plan)
            self.assertFalse(os.path.exists(os.path.join(target, ".gitignore")))
            # with approval: fixer runs
            approvals = {"approved_by": "test", "approved_findings": ["F-0001"],
                         "approved_fixers": ["FIX-ENV-GITIGNORE"]}
            log = remediate.apply_remediation(result, target, approvals)
            self.assertTrue(os.path.exists(os.path.join(target, ".gitignore")))
            self.assertEqual(len(log["changes"]), 1)


if __name__ == "__main__":
    unittest.main()
