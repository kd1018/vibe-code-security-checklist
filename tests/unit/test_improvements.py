import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)

from engine import scanners  # noqa: E402

SB = os.path.join(ROOT, "tests", "fixtures", "supabase-app")


class TestPlaceholders(unittest.TestCase):
    def test_placeholders_recognised(self):
        for v in ("re_xxxx", "<your-key>", "${API_KEY}", "process.env.KEY", "your_api_key", "changeme"):
            self.assertTrue(scanners.is_placeholder(v), v)

    def test_real_looking_values_kept(self):
        for v in ("Zk9a8Qw3LmN7pR2s", "password123"):
            self.assertFalse(scanners.is_placeholder(v), v)

    def test_docs_placeholders_not_flagged(self):
        res = scanners.scan_secrets(SB)
        self.assertTrue(all(r["status"] == "PASS" for r in res), res)

    def test_real_secret_in_code_still_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "a.js"), "w") as fh:
                fh.write('const apiKey = "Zk9a8Qw3LmN7pR2sTuV";\n')
            res = scanners.scan_secrets(tmp)
            self.assertTrue(any(r["status"] == "FAIL" for r in res))


class TestSupabaseRls(unittest.TestCase):
    def test_flags_missing_rls_and_open_policy(self):
        res = scanners.scan_supabase_rls(SB)
        ev = " | ".join(r["evidence"] for r in res if r["status"] == "FAIL")
        self.assertIn("public.invoices", ev)
        self.assertIn("always-true", ev)
        self.assertNotIn("public.profiles is created", ev)

    def test_clean_migrations_never_pass_statically(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "m.sql"), "w") as fh:
                fh.write("create table public.t (id int);\nalter table public.t enable row level security;\n"
                         "create policy p on public.t for select to authenticated using (auth.uid() = id);\n")
            res = scanners.scan_supabase_rls(tmp)
            self.assertEqual([r["status"] for r in res], ["NOT_VERIFIED"])

    def test_no_sql_is_not_verified(self):
        with tempfile.TemporaryDirectory() as tmp:
            res = scanners.scan_supabase_rls(tmp)
            self.assertEqual(res[0]["status"], "NOT_VERIFIED")

    def test_service_role_in_next_public_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "x.ts"), "w") as fh:
                fh.write("const k = process.env.NEXT_PUBLIC_SUPABASE_SERVICE_ROLE_KEY;\n")
            res = scanners.scan_supabase_rls(tmp)
            self.assertTrue(any(r["status"] == "FAIL" for r in res))

    def test_service_role_env_alongside_public_var_not_flagged(self):
        # NEXT_PUBLIC_SUPABASE_URL next to the server-only service role key on one line is not a leak
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "admin.ts"), "w") as fh:
                fh.write("const c = createClient(process.env.NEXT_PUBLIC_SUPABASE_URL!, process.env.SUPABASE_SERVICE_ROLE_KEY!);\n")
            res = scanners.scan_supabase_rls(tmp)
            self.assertFalse(any(r["status"] == "FAIL" and "NEXT_PUBLIC" in r["evidence"] for r in res))


if __name__ == "__main__":
    unittest.main()
