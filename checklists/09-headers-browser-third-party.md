# Part 09: Headers, Browser Hardening, and Third-Party Code

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 09.01 | Security headers present on all HTML responses | curl -sI on several routes | HSTS, CSP, nosniff, Referrer-Policy, Permissions-Policy present |
| [ ] | 09.02 | CSP enforced with nonces or hashes | Load pages and check console for violations | No unsafe-inline or unsafe-eval for scripts |
| [ ] | 09.03 | HSTS max-age set after HTTPS verified | curl -sI and review configuration | max-age of at least one year once stable |
| [ ] | 09.04 | No mixed content | Filter console for Mixed Content warnings | None on any page |
| [ ] | 09.05 | Third-party domains inventoried | List domains in Network tab | Every domain has an owner and purpose |
| [ ] | 09.06 | SRI on versioned static CDN scripts | Inspect script tags in page source | integrity attribute present |
| [ ] | 09.07 | Analytics and replay mask inputs | Type test password and card number into forms | Values absent from vendor requests |
| [ ] | 09.08 | No source maps in production | Request the .map file for each bundle | 404 or 403 |
| [ ] | 09.09 | No tokens in localStorage or sessionStorage | Inspect storage after login and logout | No auth data remains after logout |
| [ ] | 09.10 | Server and framework versions hidden | curl -sI and inspect HTML | No version details exposed |

[Back to index](../README.md)
