# Part 06: APIs and CORS

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 06.01 | Deny-by-default auth on all API routes | Compare route inventory with unauthenticated requests | Only listed routes are public |
| [ ] | 06.02 | Paid endpoints authenticated and rate limited | Call paid endpoints repeatedly without session | Blocked with 429 or 401 |
| [ ] | 06.03 | Responses use explicit field lists | Compare JSON responses with what the UI shows | No extra sensitive fields |
| [ ] | 06.04 | Input schemas strict and reject unknown fields | Send extra fields such as role or ownerId | Rejected or ignored |
| [ ] | 06.05 | Body, page, and array sizes capped | Send 50 MB body and limit=1000000 | Rejected or capped |
| [ ] | 06.06 | Errors are generic | Send malformed JSON and unknown IDs | No stack traces or SQL in response |
| [ ] | 06.07 | Old, debug, and internal routes removed or protected | Probe /api/v1, /debug, /internal, /admin | Not reachable or protected |
| [ ] | 06.08 | Auth endpoints throttle failed attempts | Send 50 failed logins to one account | Throttled or locked |
| [ ] | 06.09 | GraphQL introspection off and limits set | Send introspection and deeply nested queries | Blocked in production |
| [ ] | 06.10 | CORS uses explicit allowlist | Send Origin: https://evil.example with credentials | Origin not reflected |

[Back to index](../README.md)
