<p align="center">
  <img src="assets/brand/banner.png" alt="Vibe Code Security Checklist - security audit engine for AI-built apps" width="100%" />
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-F5B544?style=for-the-badge" alt="License: MIT" /></a>
  <img src="https://img.shields.io/badge/checks-406-34D399?style=for-the-badge" alt="Checks: 406" />
  <img src="https://img.shields.io/badge/python-3.8%2B-22D3EE?style=for-the-badge" alt="Python 3.8+" />
</p>

# Vibe Code Security Checklist

**A security audit skill and engine for vibe-coded websites, AI-built web apps, APIs, and SaaS MVPs.**

Built for founders, indie hackers, and developers who shipped an app with Cursor, Lovable, Bolt, Replit, v0, or ChatGPT and want to know what's exposed before users find it. The registry covers the original 199 checks across 18 parts (Supabase/Firebase rules, exposed keys, IDOR, Stripe webhooks, uploads, SSRF, prompt injection) plus 207 technology-aware checks across 13 domains, with an audit engine that discovers your stack, selects the checks that apply, runs safe verification, and reports with evidence.

## What's in the box

- `checklists/` - the original 18 Markdown parts (199 checks, unchanged)
- `checks/` - machine-readable registry: `original.json` (generated from the Markdown, verifiably in sync) + `domains/` (207 new checks with verification methods, fail conditions, remediation, retest steps)
- `engine/` - stdlib-only Python audit engine: discovery, selection, scanners (with secret redaction), scoring, reporting, comparison, approval-gated remediation
- `tools/` - CLIs: `audit.py`, `project-discovery.py`, `secrets-scan.py`, `dependency-audit.py`, `api-security-check.py`, `report-generator.py`, `quick-check.sh`
- `tests/` - unit, integration, and security-regression tests with a synthetic vulnerable fixture
- `examples/` - a real generated report and a CI workflow template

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

Outputs land in `audit-output/`: `audit-result.json` (machine-readable, CI-ready), `audit-report.md` (executive summary, evidence, score, roadmap). Compare two audits with `--compare previous.json`.

**Requirements:** Python 3.8+ (stdlib only). Optional tools are detected and used when present: gitleaks, pip-audit, osv-scanner, npm. Missing tools are reported as NOT VERIFIED with install guidance, never silently skipped.

**Windows, Linux, macOS:** the engine and tools are pure Python with no shell assumptions; `quick-check.sh` needs bash (Git Bash/WSL on Windows).

## The 18 original parts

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

## The 13 new domains

Architecture and attack surface (12), expanded auth (16), API security (19), SSRF and custom API providers (18), secrets and credential vaults (16), databases (17), file uploads (14), Python/Flask (18), JavaScript/Next.js (19), AI/LLM (18), payments (14), infrastructure/DevSecOps (16), privacy (10). Each check carries an ID, severity, automation class, verification method, expected secure behavior, fail conditions, evidence requirements, remediation, and retest steps (`schemas/schemas.json`).

## Scoring, honestly

The score weights applicable checks by severity and counts only verified PASS results in the numerator; FAIL and NOT VERIFIED both stay in the denominator, so unverified checks lower the score instead of disappearing. The formula and its limitations print in every report. A score is not a guarantee of security; see [docs/limitations.md](docs/limitations.md).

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
