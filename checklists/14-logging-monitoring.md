# Part 14: Logging, Monitoring, and Error Handling

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 14.01 | Security events logged with required fields | Review sample log lines for each event type | Timestamp, actor, source, target, outcome present |
| [ ] | 14.02 | Secrets and PII redacted from logs | Log in with fake password and test email, then search logs | Values absent |
| [ ] | 14.03 | Structured logs; no log injection | Submit newline characters in logged fields | Entries not forged |
| [ ] | 14.04 | Generic client errors with request IDs | Send malformed requests | Client sees no internals; ID present |
| [ ] | 14.05 | Authorization failures deny on error | Stop database in staging and call protected route | Access denied |
| [ ] | 14.06 | Debug and dev error pages off in production | Trigger an error on production | No stack trace shown |
| [ ] | 14.07 | Logs centralized and tamper-resistant | Try deleting logs with application credentials | Attempt fails |
| [ ] | 14.08 | Retention defined and enforced | Review retention settings | Matches policy |
| [ ] | 14.09 | Alerts for auth, data, cost, and infrastructure tested | Trigger each alert in staging | Alert reaches a responder |
| [ ] | 14.10 | Edge logs strip tokens from query strings | Trigger password reset, then review edge logs | Token masked or absent |
| [ ] | 14.11 | Error tracker scrubs sensitive data | Trigger an error with test data | Values absent in vendor dashboard |

[Back to index](../README.md)
