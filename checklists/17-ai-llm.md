# Part 17: AI and LLM Features

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 17.01 | Authorization enforced in code, not prompts | Ask assistant to act on another user's resource | Denied by tool |
| [ ] | 17.02 | Untrusted content treated as data | Place injection strings in uploads, pages, and form fields | No instruction-following or leakage |
| [ ] | 17.03 | Tools follow least privilege; high-impact actions confirmed | Audit each tool's scope and approval flow | Confirmation required for writes and sends |
| [ ] | 17.04 | Model output sanitized; external images restricted | Request Markdown image and javascript: link | Nothing external loads or runs |
| [ ] | 17.05 | Generated code runs in isolated sandbox | Review execution environment | No secrets or network access |
| [ ] | 17.06 | Retrieval and caches scoped per user or tenant | Run cross-account probes with two test accounts | No cross-account content |
| [ ] | 17.07 | System prompt and model keys not extractable | Ask assistant to reveal configuration | Nothing sensitive revealed; keys absent from client |
| [ ] | 17.08 | AI endpoints authenticated with token, step, and spend limits | Loop requests and check caps | Limits enforced |
| [ ] | 17.09 | Provider retention and training terms configured | Review provider settings | Matches privacy notice |
| [ ] | 17.10 | Prompts and tool calls logged with redaction; alerts set | Review logs and alert rules | Redacted and monitored |
| [ ] | 17.11 | Injection and leakage test suite runs in CI | Run suite on a pull request | Passes before merge |

[Back to index](../README.md)
