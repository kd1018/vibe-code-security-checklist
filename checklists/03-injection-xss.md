# Part 03: Injection and Cross-Site Scripting

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 03.01 | Parameterized queries everywhere | Search code for SQL built from string concatenation | No user input concatenated |
| [ ] | 03.02 | Dynamic identifiers allowlisted | Review ORDER BY, table, and column inputs | Only allowlisted values accepted |
| [ ] | 03.03 | NoSQL object input rejected | Send {"$ne": null} to login and lookup endpoints | Returns 400 |
| [ ] | 03.04 | No shell calls with user input | Search for exec, spawn, and system calls | Arguments passed as arrays, validated |
| [ ] | 03.05 | User input never used as template | Submit {{7*7}} and ${7*7} in text fields | Output is not 49 |
| [ ] | 03.06 | Stored XSS sanitized | Insert a harmless script marker into every text field | Marker does not execute |
| [ ] | 03.07 | Raw HTML rendering sanitized | Review dangerouslySetInnerHTML, v-html, innerHTML | Input passes DOMPurify or equivalent |
| [ ] | 03.08 | javascript: URLs blocked | Submit javascript:alert(1) in link fields | Link is neutralized |
| [ ] | 03.09 | postMessage handlers check origin | Review message event listeners | event.origin checked against allowlist |
| [ ] | 03.10 | CSP present without unsafe-inline or unsafe-eval | Inspect response headers and console | Policy enforced, no violations for injected script |
| [ ] | 03.11 | Header and log injection prevented | Submit CR and LF characters in inputs | No injected headers or log lines |

[Back to index](../README.md)
