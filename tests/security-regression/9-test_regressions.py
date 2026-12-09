"""Security regressions: the audit must never inflate results.

- A command completing is never, by itself, a PASS.
- N/A and NOT_VERIFIED are never counted as PASS.
- A crashing runner yields NOT_VERIFIED, not silence.
- Reports never contain complete secret values.
- Audit mode never modifies the target (covered in integration tests).
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)

from engine import report, scanners  # noqa: E402


class TestNoPassByDefault(unittest.TestCase):
    def test_missing_tool_is_not_verified(self):
        class FakeShutil:
            @staticmethod
            def which(tool):
                return None
        real = scanners.shutil.which
        scanners.shutil.which = lambda tool: None
        try:
            results = scanners.scan_secrets_gitleaks("/nonexistent")
        finally:
            scanners.shutil.which = real
        self.assertEqual(results[0]["status"], "NOT_VERIFIED")

    def test_runner_exception_surfaces_as_not_verified(self):
        def boom(target):
            raise RuntimeError("broken")
        real = scanners.STATIC_RUNNERS
        scanners.STATIC_RUNNERS = [boom]
        try:
            results = scanners.run_static("/tmp")
        finally:
            scanners.STATIC_RUNNERS = real
        self.assertEqual(results[0]["status"], "NOT_VERIFIED")
        self.assertIn("boom", results[0]["evidence"])

    def test_statuses_never_promote(self):
        # A finding built with NOT_VERIFIED must keep that status through scoring.
        applicable = [{"id": "01.01", "severity": "CRITICAL"}]
        findings = [{"check_id": "01.01", "status": "NOT_VERIFIED", "severity": "CRITICAL"}]
        self.assertEqual(report.score(applicable, findings)["value"], -1)
        findings[0]["status"] = "NOT_APPLICABLE"
        self.assertEqual(report.score(applicable, findings)["value"], -1)
        findings[0]["status"] = "FAIL"
        self.assertEqual(report.score(applicable, findings)["value"], 0.0)

    def test_redaction_covers_all_pattern_classes(self):
        samples = [
            "AKIAIOSFODNN7EXAMPLE",
            "ghp_" + "a" * 30,
            "sk-" + "b" * 32,
            "sk_live_" + "c" * 20,
            "xoxb-" + "1" * 12,
            "-----BEGIN RSA PRIVATE KEY-----",
            'password = "hunter2hunter2"',
            "STRIPE_SECRET_KEY=abcd1234abcd1234",
        ]
        for sample in samples:
            out = scanners.redact_text("x: %s y" % sample)
            self.assertNotIn(sample, out, "not redacted: %s" % sample)


if __name__ == "__main__":
    unittest.main()
