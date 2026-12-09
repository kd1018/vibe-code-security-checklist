# Changelog

All notable changes are documented here. This project follows [Keep a Changelog](https://keepachangelog.com/) and semantic versioning for releases.

## [Unreleased] - 2.0.0 candidate

### Added

- Audit engine (`engine/`, stdlib-only Python 3.8+): project discovery, technology-based check selection, evidence collection, transparent scoring, Markdown/JSON reporting, audit comparison, and an approval-gated remediation mode.
- Machine-readable check registry (`checks/`): the 199 original checks as generated `original.json` (verifiably in sync with the Markdown parts) plus 207 new technology-aware checks in 13 domains: application architecture, expanded authentication/authorization, API security, SSRF and custom API providers, secrets/vault, databases, file uploads, Python/Flask, JavaScript/Next.js, AI/LLM, payments, infrastructure/DevSecOps, and privacy.
- Tools: `tools/audit.py` (orchestrator), `tools/project-discovery.py`, `tools/secrets-scan.py` (builtin scanner with redaction, optional gitleaks), `tools/dependency-audit.py` (npm audit/pip-audit/osv-scanner, capability-aware), `tools/api-security-check.py` (authorized live checks), `tools/report-generator.py`, `tools/build-original-registry.py`.
- JSON schemas and a stdlib validator for checks, findings, and audit results (`schemas/schemas.json`, `engine/schema.py`).
- Test suite (30 tests): unit, integration, and security-regression tests with a synthetic vulnerable fixture app; verifies read-only operation, approval-gated remediation, redaction, scoring honesty, and original-check preservation.
- Documentation: limitations, troubleshooting, expanded README, example CI workflow, and a generated example report.

### Changed

- `tools/quick-check.sh`: reports NOT VERIFIED instead of silently skipping when tools are missing; adds CORS reflection and extra exposed-file probes; keeps the same flags.
- SKILL.md rewritten around the audit/remediate workflow, evidence rules, and safety rules.
- README check badge corrected (the tree holds 199 checks, not 197).

### Preserved

- All 199 original checks in `checklists/` are byte-for-byte unchanged; a test proves the generated registry matches them verbatim.
