# Vibecoded Website Security Audit

**A security audit skill and checklist for vibe-coded websites, AI-built web apps, and SaaS MVPs.**

Built for founders, indie hackers, and developers who shipped an app with Cursor, Lovable, Bolt, Replit, v0, or ChatGPT and want to know what's exposed before users find it. The checklist covers Supabase and Firebase rules, exposed API keys, broken authorization, Stripe webhooks, file uploads, SSRF, prompt injection in AI features, and the other common failures in AI-generated code.

Every check has an ID, a verification method, and a pass condition, so each item can be marked done with evidence.

## Use it as an AI agent skill

This repo includes a [`SKILL.md`](SKILL.md) so Claude and other agents can run the audit against your project. Copy the folder into your skills directory, or point your agent at the file.

## Key topics covered

- Exposed secrets and API keys in frontend bundles and git history
- Supabase Row Level Security and Firebase rules
- Broken authentication and IDOR (broken object-level authorization)
- XSS, SQL and NoSQL injection, and template injection
- Payments, Stripe webhooks, and business logic flaws
- File upload and SSRF vulnerabilities
- Dependency and supply chain risks, including AI-hallucinated packages
- Security headers, CSP, CORS, and cookie flags
- Prompt injection and data leakage in LLM features
- Privacy, GDPR and CCPA basics, and incident response

## Contents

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

## How to use

1. Scope the audit. List the systems, data, and features in use.
2. Work through parts in priority order. Start with 01, 02, 03, 12, and 05 for most web apps with accounts or payments.
3. For each check, run the verification, record evidence (screenshot, log line, request and response), and tick the box only when the pass condition is met.
4. Log every failure as a ticket with severity, owner, and due date.
5. Re-run the checklist after major changes and at least once a year.

## Quick start tooling

```bash
# Check live headers, cookies, and exposed files
./tools/quick-check.sh -u https://yourapp.example

# Check a local repository for secrets and dependency issues
./tools/quick-check.sh -r ./your-project
```

Requires `curl`. Optional: `gitleaks`, `npm`, `trivy`.

## Scope and responsible use

Run active tests only against systems you own or have written permission to test. This checklist is a technical aid, not legal advice, and it does not replace a professional penetration test for high-value systems. Privacy and compliance items should be reviewed by counsel.

## Support this project

This checklist is free and will stay free. If it helps your work, consider [sponsoring the project on GitHub](https://github.com/sponsors/kd1018). Sponsorship funds updates, new checks, and maintenance.

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). To report a vulnerability in this repository, see [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE)

## Suggested repository About text

> Security audit skill and checklist for vibe-coded websites and AI-built web apps. Covers Supabase RLS, exposed keys, IDOR, XSS, Stripe webhooks, uploads, SSRF, and prompt injection.

Suggested topics: `security`, `security-audit`, `vibe-coding`, `vibecoded`, `ai-generated-code`, `web-security`, `owasp`, `appsec`, `supabase`, `firebase`, `claude-skill`, `checklist`, `penetration-testing`, `llm-security`.
