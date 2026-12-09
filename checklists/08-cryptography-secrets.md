# Part 08: Cryptography and Secrets Handling

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 08.01 | No custom cryptography | Code review for homemade ciphers or token formats | Only standard libraries used |
| [ ] | 08.02 | Passwords hashed with Argon2id, scrypt, or bcrypt | Inspect stored hash format | Matches algorithm prefix |
| [ ] | 08.03 | Breached-password check at signup and change | Try a known breached password | Rejected |
| [ ] | 08.04 | TLS 1.2+ only; HTTP redirects to HTTPS; HSTS set | curl -I http://site; SSL Labs test | Redirect, A rating |
| [ ] | 08.05 | No certificate validation bypass | Search for rejectUnauthorized false, verify=False, InsecureSkipVerify | None in production code |
| [ ] | 08.06 | No hardcoded keys, IVs, or salts | Search for literal keys and fixed IVs | None present |
| [ ] | 08.07 | No weak algorithms for security | Search for md5, sha1, DES, RC4, ECB, createCipher | None used for security |
| [ ] | 08.08 | Security values use CSPRNG | Search for Math.random in token and ID code | Only crypto random sources |
| [ ] | 08.09 | Sensitive fields encrypted or masked; API keys hashed | Dump database as a non-admin tool would | No plaintext secrets or sensitive fields |
| [ ] | 08.10 | Keys stored in secrets manager or KMS | Review how keys are loaded at runtime | Not in repo or image |

[Back to index](../README.md)
