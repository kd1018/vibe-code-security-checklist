# Part 16: Privacy, Compliance, and Data Handling

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 16.01 | Data inventory maintained | Trace one test user across all systems | Every location listed |
| [ ] | 16.02 | Forms collect only fields with a purpose | Review each form against its feature | No unexplained fields |
| [ ] | 16.03 | DPA in place for each vendor; fields limited | Inspect vendor requests in network logs | Only necessary fields sent |
| [ ] | 16.04 | Consent respected before non-essential trackers | Load site in fresh browser before and after consent | No trackers before consent |
| [ ] | 16.05 | Privacy notice matches actual data flows | Compare notice with trackers and vendors | No mismatches |
| [ ] | 16.06 | Export and deletion work and verify identity | Request export and deletion as test user | Correct data returned or removed |
| [ ] | 16.07 | Deletion covers all systems; backup policy documented | Trace deleted user through each system | Removed or anonymized; policy written |
| [ ] | 16.08 | Retention jobs run and alert on failure | Insert old test records in staging and run job | Records purged; failure alerts |
| [ ] | 16.09 | Analytics masks personal data | Submit test form and inspect analytics and replay | No PII captured |
| [ ] | 16.10 | AI vendor training terms reviewed | Check provider data-use settings | Training opt-out or zero retention set |
| [ ] | 16.11 | Breach notification contacts and steps defined | Review runbook | Named contacts and deadlines |
| [ ] | 16.12 | Processing register and DPIAs maintained | Review documentation | Exists and current |

[Back to index](../README.md)
