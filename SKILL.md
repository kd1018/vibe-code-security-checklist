---
name: vibecoded-website-security-audit
description: Audit a vibe-coded or AI-built website or web app for security problems. Use when the user asks to check, review, audit, or secure a website built with AI tools such as Cursor, Lovable, Bolt, Replit, v0, or ChatGPT, or mentions Supabase RLS, Firebase rules, exposed API keys, IDOR, XSS, Stripe webhooks, file uploads, SSRF, or prompt injection.
---

# Vibecoded Website Security Audit

Run a structured security audit against the 18-part checklist in `checklists/`. Work only on systems the user owns or has written permission to test.

## Procedure

1. **Confirm scope.** Ask which parts of the app are in scope: the code repo, the live URL, the database, and any AI features. Confirm written authorization for any active testing.
2. **Prioritize.** Start with Parts 01 (secrets, auth, authorization), 02 (sessions), 03 (injection and XSS), 05 (payments), and 12 (databases). Then cover the rest based on the stack.
3. **Run read-only checks first.** Search the repo for exposed secrets, certificate bypasses, and risky patterns. Run `tools/quick-check.sh` against the live URL if available.
4. **Verify each check.** For each item, perform the verification method in the checklist and record evidence: the request, the response, or the file and line.
5. **Report.** Group findings by severity (critical, high, medium, low). For each finding, give the check ID, the evidence, the impact, and a concrete fix with code where possible.
6. **Retest.** After fixes, rerun the affected checks and mark them passed only with new evidence.

## Output format

- Summary: number of checks run, passed, failed, and not applicable
- Findings table: ID, severity, title, evidence, fix
- Next steps: the top three actions in priority order

## Guardrails

- Never exfiltrate or store real customer data found during an audit. Describe it by type and location only.
- Don't run exploit payloads against third-party services.
- Treat any live secret found as compromised. Recommend rotation.
- State clearly when a check couldn't be verified and why.

## References

- `checklists/`: the 18 audit parts with check IDs and pass conditions
- `tools/quick-check.sh`: header, cookie, exposed-file, and secret checks
