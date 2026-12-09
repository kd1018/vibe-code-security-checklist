# Part 12: Databases

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 12.01 | App uses least-privilege database role | Connect as app role and try DROP TABLE | Fails |
| [ ] | 12.02 | RLS enabled on exposed tables (Supabase) | SELECT tablename, rowsecurity FROM pg_tables WHERE schemaname = 'public' | rowsecurity true for protected tables |
| [ ] | 12.03 | Policies check ownership; no USING (true) on sensitive data | Review policies and test as anonymous and second user | Only owner access |
| [ ] | 12.04 | service_role key server-side only | Search client bundle and mobile builds | Not present |
| [ ] | 12.05 | Protected columns not writable by users | Attempt to set role or plan on own row | Update rejected |
| [ ] | 12.06 | Firebase rules not in test mode and tested | Run Rules Playground or emulator tests | Owner-scoped access only |
| [ ] | 12.07 | Queries parameterized across database types | Submit quote, $ne, and wildcard inputs | No errors or changed results |
| [ ] | 12.08 | TLS required; encryption at rest confirmed | SHOW ssl; check provider settings | Enabled |
| [ ] | 12.09 | Database not reachable from internet | Connect from outside app network | Connection refused or times out |
| [ ] | 12.10 | Retention and deletion jobs run | Delete a test account and trace its data | Data removed or anonymized |
| [ ] | 12.11 | Backups restore-tested | Restore to separate environment | App runs against restored data |
| [ ] | 12.12 | Migrations use separate role; no RLS disabling | grep migrations for DISABLE ROW LEVEL SECURITY, GRANT ALL, PUBLIC | None without review |

[Back to index](../README.md)
