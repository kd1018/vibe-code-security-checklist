---
name: vibecoded-website-security-audit
description: Audit a vibe-coded or AI-built website, web app, API, or SaaS for security problems. Use when the user asks to check, review, audit, or secure an app built with AI tools such as Cursor, Lovable, Bolt, Replit, v0, or ChatGPT, or mentions Supabase RLS, Firebase rules, exposed API keys, IDOR, XSS, Stripe webhooks, file uploads, SSRF, custom API providers, or prompt injection.
---

# Vibecoded Website Security Audit

Structured, evidence-based security auditing for real projects. The registry
holds the original 199 checks (parts 01-18, unchanged) plus 207 technology-aware
checks across 13 domains (architecture, auth, API, SSRF/custom providers,
secrets, databases, uploads, Python/Flask, JS/Next.js, AI/LLM, payments,
infrastructure, privacy). Work only on systems the user owns or has written
permission to test.

## Operating modes

- **MODE 1 - AUDIT ONLY (default).** Read files, analyze config, run safe
  read-only checks, produce findings. Never modify project files.
- **MODE 2 - APPROVED REMEDIATION.** Present findings and a prioritized plan,
  wait for explicit user approval (an approval file naming finding IDs), then
  apply small controlled fixes, re-run the audit, and compare before/after.

## Workflow

1. **Confirm scope and authorization.** Ask which parts are in scope (repo,
   live URL, database, AI features). Get written authorization before any live
   testing. Never test third-party infrastructure.
2. **Discover.** Run `python3 tools/project-discovery.py <target>` to detect
   languages, frameworks, databases, auth, payments, AI components, and infra.
   The engine selects applicable checks and records why others were skipped.
3. **Run safe checks first.** `python3 tools/audit.py --target <path> --offline`
   performs static, read-only verification. Add `--url <https://...>
   --i-am-authorized` only with confirmed authorization; live checks are benign
   GET/HEAD/OPTIONS probes only.
4. **Verify manually what tools cannot.** Every applicable check without an
   automated verifier is reported NOT VERIFIED with its manual method from
   `checks/`. Work through them in severity order. A check is PASS only when
   its pass condition is met with evidence.
5. **Report.** The engine writes `audit-result.json` (machine-readable, CI
   ready) and `audit-report.md` (executive summary, findings with evidence,
   score with its formula and limitations, remediation roadmap).
6. **Remediate only with approval.** In `--mode remediate`, the engine prints
   the plan and changes nothing without `--approve-file`. Never weaken auth,
   validation, encryption, or authorization to make a check pass.
7. **Retest and compare.** Re-run the audit after fixes; use `--compare
   previous.json` to show new, resolved, reopened, and unchanged findings.

## Evidence rules

- Record request/response, command output, or file:line for every result.
- Secret values are always redacted; never display a complete secret.
- Never claim a vulnerability without evidence, a pass without meeting the
  pass condition, or full security from automated checks alone.

## Safety rules (non-negotiable)

- Test only what the user owns or authorized in writing.
- Static and read-only checks first; no destructive payloads, no DoS testing,
  no real customer data extraction.
- Do not upload source or secrets to external scanners without consent.
- Document every check that could not be performed safely.

## References

- `checklists/`: the original 18 parts (human-readable source of truth)
- `checks/original.json`: the same 199 checks, machine-readable (generated)
- `checks/domains/`: 207 technology-aware checks with verification methods,
  fail conditions, remediation, and retest steps
- `tools/audit.py`: discovery, selection, safe checks, scoring, reporting,
  comparison, remediation gating
- `tools/secrets-scan.py`, `tools/dependency-audit.py`,
  `tools/api-security-check.py`, `tools/report-generator.py`,
  `tools/quick-check.sh`: focused helpers
- `docs/limitations.md`: what this skill cannot prove
