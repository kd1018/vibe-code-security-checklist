<p align="center">
  <img src="assets/brand/banner.png" alt="Vibe Code Security Checklist - security audit engine for AI-built apps" width="100%" />
</p>

<h1 align="center">Vibe Code Security Checklist</h1>

<p align="center">
  <em>Find what's exposed in your AI-built app before your users do.</em>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-F5B544?style=for-the-badge" alt="License: MIT" /></a>
  <img src="https://img.shields.io/badge/checks-406-34D399?style=for-the-badge" alt="Checks: 406" />
  <img src="https://img.shields.io/badge/python-3.8%2B-22D3EE?style=for-the-badge" alt="Python 3.8+" />
</p>

<p align="center">
  <img src="assets/readme/1-hero.png" width="880" alt="406 security checks, 18 original checklist parts, 13 technology domains, zero dependencies. Built for builders, evidence not guesses, safe by default.">
</p>

<p align="center">
  <strong>A security audit skill and engine for vibe-coded websites, AI-built web apps, APIs and SaaS MVPs.</strong>
</p>

---

You shipped an app with Cursor, Lovable, Bolt, Replit, v0 or ChatGPT. It works. Is it safe?

This repo answers that. It finds your stack, picks the checks that apply, runs safe verification, and hands back a ranked list of what to fix first, with evidence.

## How an audit works

<p align="center">
  <img src="assets/readme/2-flow.png" width="880" alt="Four steps: 1 Discover the stack, 2 Select the checks that apply, 3 Verify with safe scanners, 4 Report with score, evidence and roadmap.">
</p>

## Quick start

```bash
# 1. Fast spot checks (read-only)
./tools/quick-check.sh -u https://yourapp.example -r ./your-project

# 2. Full static audit (read-only, offline)
python3 tools/audit.py --target ./your-project --offline

# 3. Add authorized live checks (benign GET/HEAD/OPTIONS probes only)
python3 tools/audit.py --target ./your-project --url https://yourapp.example --i-am-authorized

# 4. Remediate with explicit approval (prints a plan; changes nothing without the file)
python3 tools/audit.py --target ./your-project --mode remediate --approve-file approvals.json
```

Outputs land in `audit-output/`: `audit-result.json` (machine-readable, CI-ready) and `audit-report.md` (executive summary, evidence, score, roadmap). Compare two audits with `--compare previous.json`.

**Requirements:** Python 3.8+ (stdlib only). Optional tools are detected and used when present: gitleaks, pip-audit, osv-scanner, npm. Missing tools are reported as NOT VERIFIED with install guidance, never silently skipped.

**Windows, Linux, macOS:** the engine and tools are pure Python with no shell assumptions; `quick-check.sh` needs bash (Git Bash/WSL on Windows).

## What it covers

<p align="center">
  <img src="assets/readme/3-cover.png" width="880" alt="18 original checklist parts (199 checks) and 13 technology domains (207 checks), from secrets and auth to AI features, payments and infrastructure.">
</p>

Original parts, each a Markdown checklist:

| Part | Area | Checks |
|---|---|:---:|
| [01](checklists/01-secrets-auth-authz.md) | Secrets, authentication, and authorization | 13 |
| [02](checklists/02-sessions-cookies-csrf.md) | Sessions, cookies, and request forgery | 12 |
| [03](checklists/03-injection-xss.md) | Injection and cross-site scripting | 11 |
| [04](checklists/04-ssrf-uploads-files.md) | SSRF, uploads, and file access | 11 |
| [05](checklists/05-business-logic-payments.md) | Business logic, race conditions, and payments | 10 |
| [06](checklists/06-apis-cors.md) | APIs and CORS | 10 |
| [07](checklists/07-oauth-identity-email.md) | OAuth, identity, and email flows | 11 |
| [08](checklists/08-cryptography-secrets.md) | Cryptography and secrets handling | 10 |
| [09](checklists/09-headers-browser-third-party.md) | Headers, browser hardening, third-party code | 10 |
| [10](checklists/10-dependencies-supply-chain.md) | Dependencies and supply chain | 11 |
| [11](checklists/11-cicd-infrastructure.md) | CI/CD, deployment, infrastructure | 12 |
| [12](checklists/12-databases.md) | Databases | 12 |
| [13](checklists/13-mobile-desktop.md) | Mobile and desktop clients | 11 |
| [14](checklists/14-logging-monitoring.md) | Logging, monitoring, error handling | 11 |
| [15](checklists/15-dos-resource-abuse.md) | Denial of service and resource abuse | 10 |
| [16](checklists/16-privacy-compliance.md) | Privacy, compliance, data handling | 12 |
| [17](checklists/17-ai-llm.md) | AI and LLM features | 11 |
| [18](checklists/18-content-operations-process.md) | Content, operations, process | 11 |

On top of these, 13 technology domains (207 checks) cover architecture, expanded auth, API security, SSRF and custom API providers, secrets and credential vaults, databases, file uploads, Python/Flask, JavaScript/Next.js, AI/LLM, payments, infrastructure/DevSecOps, and privacy. Each check carries an ID, severity, automation class, verification method, expected secure behavior, fail conditions, evidence requirements, remediation, and retest steps (`schemas/schemas.json`).

## Scoring, honestly, and safe by default

<p align="center">
  <img src="assets/readme/4-safe.png" width="880" alt="Score uses verified checks only (PASS or FAIL); NOT VERIFIED is reported as coverage. Three modes: offline, live with explicit authorization, remediate only with an approval file.">
</p>

The score weights applicable checks by severity and counts PASS results in the numerator and verified (PASS or FAIL) checks in the denominator. Only verified checks (PASS or FAIL) count; NOT VERIFIED checks are excluded from the score and shown separately as a coverage percentage, so a low-coverage score is never mistaken for a full assessment. The formula and its limitations print in every report. A score is not a guarantee of security; see [docs/limitations.md](docs/limitations.md).

## What's in the box

- `checklists/` - the original 18 Markdown parts (199 checks, unchanged)
- `checks/` - machine-readable registry: `original.json` (generated from the Markdown, verifiably in sync) and `domains/` (207 new checks)
- `engine/` - stdlib-only Python audit engine: discovery, selection, scanners (with secret redaction), scoring, reporting, comparison, approval-gated remediation
- `tools/` - CLIs: `audit.py`, `project-discovery.py`, `secrets-scan.py`, `dependency-audit.py`, `api-security-check.py`, `report-generator.py`, `quick-check.sh`
- `tests/` - unit, integration, and security-regression tests with a synthetic vulnerable fixture
- `examples/` - a real generated report and a CI workflow template

## CI integration

See [examples/ci/github-actions.yml](examples/ci/github-actions.yml): secret scanning, dependency audit, static audit with a configurable severity gate (`--fail-on`), and report artifacts. Informational findings never fail builds.

## Use it as an AI agent skill

[SKILL.md](SKILL.md) defines the workflow for Claude Code and other agents: scope confirmation, discovery, safe checks, evidence rules, approval-gated remediation, and retesting.

## Scope and responsible use

Run active tests only against systems you own or have written permission to test. This toolkit is a technical aid, not legal advice, and does not replace a professional penetration test for high-value systems. Privacy and compliance items should be reviewed by counsel.

## Contributing and security

Contributions welcome: [CONTRIBUTING.md](CONTRIBUTING.md). Report vulnerabilities in this repository via [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE)

## Support

If this checklist helps you, you can support the project through [GitHub Sponsors](https://github.com/sponsors/kd1018) or [Buy Me a Coffee](https://buymeacoffee.com/kd1018).
