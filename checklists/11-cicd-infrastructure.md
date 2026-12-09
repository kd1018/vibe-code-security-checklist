# Part 11: CI/CD, Deployment, and Infrastructure

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 11.01 | Secrets masked; fork pull requests cannot access secrets | Open test fork PR that prints a secret | Value masked or unavailable |
| [ ] | 11.02 | No script injection from untrusted event fields | grep for github.event in run steps | Values passed through env variables |
| [ ] | 11.03 | Default GITHUB_TOKEN read-only | Check repository and organization Actions settings | Read-only default |
| [ ] | 11.04 | pull_request_target uses reviewed | grep for pull_request_target | Each use justified |
| [ ] | 11.05 | Production deploys require approval | Review environment protection rules | Required reviewers and branch restrictions |
| [ ] | 11.06 | Preview deployments private and non-production | Open preview URL in private window | Login required or no real data |
| [ ] | 11.07 | Cloud IAM least privilege, no wildcards | Run IAM Access Analyzer or equivalent | No wildcard actions or resources |
| [ ] | 11.08 | Storage, databases, and admin tools not public | nmap from outside network to known ports | Only intended ports respond |
| [ ] | 11.09 | Containers run non-root without secrets in layers | docker run whoami; docker history --no-trunc | Not root; no secrets found |
| [ ] | 11.10 | IaC scanned with no hardcoded secrets | checkov -d . | High findings triaged |
| [ ] | 11.11 | Backups encrypted, separated, restore-tested | Perform a restore drill | Restore succeeds and time recorded |
| [ ] | 11.12 | Cloud audit logging enabled and protected | Make a harmless test change and check logs | Event appears within minutes |

[Back to index](../README.md)
