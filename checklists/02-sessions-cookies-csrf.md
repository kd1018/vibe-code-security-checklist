# Part 02: Sessions, Cookies, and Request Forgery

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 02.01 | Session cookies have HttpOnly, Secure, SameSite | Inspect cookies in DevTools Application tab | All three attributes present |
| [ ] | 02.02 | Session ID rotated on login | Compare cookie value before and after login | Value changes |
| [ ] | 02.03 | Logout invalidates server session | Replay old cookie after logout | Returns 401 |
| [ ] | 02.04 | Idle and absolute timeouts enforced | Leave a session idle, check config | Session expires within policy |
| [ ] | 02.05 | JWT signatures verified with pinned algorithm | Modify payload, keep original signature | Token rejected |
| [ ] | 02.06 | alg none rejected | Craft token with alg set to none | Token rejected |
| [ ] | 02.07 | Token lifetimes are short | Decode exp claim | Access tokens expire in minutes to hours |
| [ ] | 02.08 | No session tokens in localStorage | Run localStorage keys in console on logged-in page | No auth tokens listed |
| [ ] | 02.09 | State-changing requests reject foreign Origin | Submit POST from a page on another origin | Request fails |
| [ ] | 02.10 | No state changes via GET | Review route definitions | No GET route modifies data |
| [ ] | 02.11 | Sensitive pages cannot be framed | Load page inside a test iframe | Browser blocks rendering |
| [ ] | 02.12 | Password change revokes other sessions | Change password in browser A, check browser B | Session B invalid |

[Back to index](../README.md)
