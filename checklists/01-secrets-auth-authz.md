# Part 01: Secrets, Authentication, and Authorization

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 01.01 | No secrets in source code | Run Gitleaks or TruffleHog on the working tree | Zero verified findings |
| [ ] | 01.02 | No secrets in git history | gitleaks detect --log-opts="--all" | No live secrets; any found are rotated |
| [ ] | 01.03 | No secrets in client bundle | Search built JS for key names and secret-style prefixes | None present |
| [ ] | 01.04 | Env files ignored by git | git check-ignore .env .env.local | Files are ignored and never committed |
| [ ] | 01.05 | No default or shared credentials | Review database, admin, and tool logins | Unique, strong credentials per service |
| [ ] | 01.06 | Every endpoint enforces server-side auth | Call each route with no token | Protected routes return 401 or 403 |
| [ ] | 01.07 | Object-level authorization (IDOR/BOLA) | Swap record IDs between two test accounts | Other user's records return 403 or 404 |
| [ ] | 01.08 | Mass assignment blocked | Send role, isAdmin, or plan in request bodies | Field ignored or request rejected |
| [ ] | 01.09 | Admin routes require admin role | Call admin routes as a regular user | Returns 403 |
| [ ] | 01.10 | Passwords hashed with modern algorithm | Inspect stored hash prefix | Starts with argon2id, bcrypt, or scrypt |
| [ ] | 01.11 | Login and reset rate limited | Send 50 failed logins for one account | Requests are throttled with 429 |
| [ ] | 01.12 | Reset tokens single-use and expiring | Reuse a token and wait past expiry | Both attempts fail |
| [ ] | 01.13 | Auth checks fail closed | Force an exception inside an auth check in staging | Request is denied |

[Back to index](../README.md)
