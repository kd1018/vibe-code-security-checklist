import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)

from engine import core, discovery, report, scanners, schema  # noqa: E402

FIXTURE = os.path.join(ROOT, "tests", "fixtures", "vulnerable-app")


class TestRedaction(unittest.TestCase):
    def test_redacts_aws_key(self):
        text = "key is AKIAIOSFODNN7EXAMPLE ok"
        out = scanners.redact_text(text)
        self.assertNotIn("AKIAIOSFODNN7EXAMPLE", out)
        self.assertIn("AKIA", out)

    def test_redacts_generic_assignment(self):
        out = scanners.redact_text('api_key = "abcdef123456789"')
        self.assertNotIn("abcdef123456789", out)

    def test_redact_value_never_shows_full(self):
        self.assertNotIn("secretvalue", scanners.redact_value("secretvalue"))


class TestRegistry(unittest.TestCase):
    def test_loads_without_errors(self):
        checks, errors = core.load_registry()
        self.assertEqual(errors, [])
        self.assertGreaterEqual(len(checks), 399)

    def test_original_199_preserved(self):
        checks, _ = core.load_registry()
        original = [c for c in checks.values() if re_match_original(c["id"])]
        self.assertEqual(len(original), 199)

    def test_schema_rejects_bad_check(self):
        schemas = core.load_schemas()
        bad = {"id": "XX-999", "category": "x"}
        errors = schema.validate(bad, schemas["check"])
        self.assertTrue(errors)

    def test_unique_ids(self):
        checks, _ = core.load_registry()
        self.assertEqual(len(checks), len(set(checks)))


def re_match_original(cid):
    import re
    return bool(re.match(r"^\d{2}\.\d{2}$", cid))


class TestDiscovery(unittest.TestCase):
    def test_fixture_profile(self):
        profile = discovery.discover(FIXTURE)
        techs = set(profile["technologies"])
        for expected in ("python", "flask", "nextjs", "stripe", "github-actions"):
            self.assertIn(expected, techs, "missing %s" % expected)

    def test_selection_skips_with_reason(self):
        checks, _ = core.load_registry()
        profile = {"technologies": ["python", "flask", "web"]}
        applicable, skipped = core.select_checks(checks, profile)
        self.assertTrue(applicable)
        self.assertTrue(skipped)
        for entry in skipped:
            self.assertIn("reason", entry)


class TestScoring(unittest.TestCase):
    def _result(self, statuses):
        applicable = [{"id": "01.01", "severity": "HIGH"},
                      {"id": "01.02", "severity": "HIGH"}]
        findings = [{"check_id": "01.01", "status": statuses[0], "severity": "HIGH"},
                    {"check_id": "01.02", "status": statuses[1], "severity": "HIGH"}]
        return report.score(applicable, findings)

    def test_not_verified_not_counted_as_pass(self):
        # Nothing verified: no score is computed (-1), never a fake 0 or 100.
        r = self._result(("NOT_VERIFIED", "NOT_VERIFIED"))
        self.assertEqual(r["value"], -1)
        self.assertEqual(r["coverage"], 0.0)

    def test_not_verified_excluded_from_denominator(self):
        r = self._result(("PASS", "NOT_VERIFIED"))
        self.assertEqual(r["value"], 100.0)
        self.assertEqual(r["coverage"], 50.0)

    def test_fail_still_lowers_score(self):
        self.assertEqual(self._result(("PASS", "FAIL"))["value"], 50.0)
        self.assertEqual(self._result(("FAIL", "NOT_VERIFIED"))["value"], 0.0)

    def test_not_applicable_not_counted_as_pass(self):
        self.assertEqual(self._result(("NOT_APPLICABLE", "PASS"))["value"], 100.0)

    def test_all_pass_is_100(self):
        self.assertEqual(self._result(("PASS", "PASS"))["value"], 100.0)


class TestCompare(unittest.TestCase):
    def _res(self, entries):
        return {"findings": [{"check_id": cid, "status": st} for cid, st in entries],
                "score": {"value": 50.0}}

    def test_compare_categories(self):
        old = self._res([("01.01", "FAIL"), ("01.02", "PASS"), ("01.03", "FAIL")])
        new = self._res([("01.01", "PASS"), ("01.02", "FAIL"), ("01.03", "FAIL"),
                         ("API-001", "FAIL")])
        diff = report.compare(old, new)
        self.assertEqual(diff["resolved"], ["01.01"])
        self.assertEqual(diff["reopened"], ["01.02"])
        self.assertIn("01.03", diff["unchanged"])
        self.assertIn("API-001", diff["new"])

    def test_failure_never_hidden_by_reclassification(self):
        old = self._res([("01.01", "FAIL")])
        new = self._res([("01.01", "NOT_VERIFIED")])
        diff = report.compare(old, new)
        self.assertIn("01.01", diff["unchanged"])
        self.assertNotIn("01.01", diff["resolved"])


class TestStaticScanners(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results = scanners.run_static(FIXTURE)

    def by_check(self, cid):
        return [r for r in self.results if r["check_id"] == cid]

    def test_finds_secrets(self):
        fails = [r for r in self.by_check("01.01") if r["status"] == "FAIL"]
        self.assertTrue(fails)
        for r in fails:
            self.assertNotIn("AKIAIOSFODNN7EXAMPLE", r["evidence"])

    def test_finds_flask_debug(self):
        self.assertTrue(any(r["status"] == "FAIL" for r in self.by_check("PY-001")))

    def test_finds_next_public_secret(self):
        self.assertTrue(any(r["status"] == "FAIL" for r in self.by_check("JS-001")))

    def test_finds_eval_and_pickle(self):
        self.assertTrue(any(r["status"] == "FAIL" for r in self.by_check("PY-011")))
        self.assertTrue(any(r["status"] == "FAIL" for r in self.by_check("PY-008")))
        self.assertTrue(any(r["status"] == "FAIL" for r in self.by_check("PY-009")))

    def test_finds_unpinned_actions(self):
        self.assertTrue(any(r["status"] == "FAIL" for r in self.by_check("10.06")))

    def test_missing_git_repo_is_not_verified_not_pass(self):
        r = self.by_check("01.04")
        self.assertTrue(r)
        self.assertIn(r[0]["status"], ("NOT_VERIFIED", "FAIL"))


if __name__ == "__main__":
    unittest.main()
