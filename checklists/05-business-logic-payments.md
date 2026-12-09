# Part 05: Business Logic, Race Conditions, and Payments

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 05.01 | Prices and totals computed server-side | Change price in a checkout request | Server uses database price |
| [ ] | 05.02 | Quantities validated as positive integers | Send -5, 0, and 0.5 as quantity | Rejected |
| [ ] | 05.03 | Multi-step flows check server-side state | Call a later step directly with an unpaid record | Request denied |
| [ ] | 05.04 | Entitlements enforced on premium APIs | Call premium endpoints as a free user | 403 or 402 |
| [ ] | 05.05 | Coupons and trials enforced by database constraints | Redeem each coupon twice and from two accounts | Second redemption fails |
| [ ] | 05.06 | Balance and inventory changes are atomic | Send 20 parallel requests for a single-use action | Exactly one succeeds |
| [ ] | 05.07 | Webhook signatures verified on raw body | Send webhook with missing or bad signature | Rejected |
| [ ] | 05.08 | Webhook handlers are idempotent | Replay a valid event | No duplicate effect |
| [ ] | 05.09 | Access granted from verified payment state | Open success URL without paying | Access denied |
| [ ] | 05.10 | Only live keys and endpoints in production | Review production config for test keys | No test credentials present |

[Back to index](../README.md)
