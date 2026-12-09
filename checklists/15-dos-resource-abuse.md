# Part 15: Denial of Service and Resource Abuse

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 15.01 | List endpoints capped and paginated | Request limit=1000000 and large offsets | Capped or rejected |
| [ ] | 15.02 | Database statement timeouts set | Run a crafted slow query as the app role | Cancelled at timeout |
| [ ] | 15.03 | Body size limits at edge and app | Send 50 MB JSON and deeply nested JSON | Rejected quickly |
| [ ] | 15.04 | Regex on user input linear or length-capped | Test nested-quantifier patterns with long input | No exponential slowdown |
| [ ] | 15.05 | Expensive features have quotas and concurrency limits | Start expensive job ten times | Only allowed number run |
| [ ] | 15.06 | Layered rate limits; trusted proxy configured | Send high request volume; spoof X-Forwarded-For | Limits hold |
| [ ] | 15.07 | Slow-client timeouts at edge | Send headers one byte at a time to staging | Connection dropped |
| [ ] | 15.08 | Origin unreachable except through CDN or WAF | Request origin IP directly | No public response |
| [ ] | 15.09 | Spending alerts and caps active | Check each provider dashboard | Alerts and caps configured |
| [ ] | 15.10 | Storage quotas and cleanup jobs exist | Upload until quota, then fail an upload | Quota enforced; temp files removed |

[Back to index](../README.md)
