# Part 07: OAuth, Identity, and Email Flows

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 07.01 | OAuth uses authorization code flow with PKCE | Review login implementation | No implicit flow |
| [ ] | 07.02 | OAuth state validated | Remove or alter state on callback | Callback fails |
| [ ] | 07.03 | Redirect URIs registered exactly | Change redirect_uri in authorization request | Provider rejects it |
| [ ] | 07.04 | Account linking requires verified email | Register provider with unverified matching email | Accounts do not merge silently |
| [ ] | 07.05 | Redirect parameters accept relative paths only | Try ?next=//evil.example and encoded variants | Lands on default page |
| [ ] | 07.06 | Reset tokens random, hashed, single-use, expiring | Request two tokens, use one twice, wait past expiry | Only latest, single-use, unexpired works |
| [ ] | 07.07 | Responses do not reveal account existence | Compare known and unknown email responses and timing | Indistinguishable |
| [ ] | 07.08 | Email and phone change requires re-authentication | Change email with session but no password | Request denied; both addresses notified |
| [ ] | 07.09 | One-time codes attempt-limited | Try 1,000 codes against one challenge | Challenge locks |
| [ ] | 07.10 | Mail features cannot act as spam relay | Inject Bcc in contact form; send 50 invites | Ignored or rate limited |
| [ ] | 07.11 | SPF, DKIM, and DMARC configured | Check domain with MXToolbox | All three records valid |

[Back to index](../README.md)
