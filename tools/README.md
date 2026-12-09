# Tools

All tools are read-only by default and cross-platform (Python 3.8+, stdlib only).

- `audit.py`: main orchestrator - discovery, check selection, safe automated
  verification, scoring, Markdown/JSON reports, comparison, and
  approval-gated remediation. `python3 tools/audit.py --target ./app --offline`
- `project-discovery.py`: print the detected technology profile with evidence.
- `secrets-scan.py`: builtin regex secret scan (always redacted output) plus
  gitleaks when installed. Missing tools are NOT VERIFIED, never skipped.
- `dependency-audit.py`: npm audit / pip-audit / osv-scanner with capability
  detection, timeouts, and malformed-output handling.
- `api-security-check.py`: benign live checks (headers, cookies, CORS,
  exposed files). Requires `--i-am-authorized`.
- `report-generator.py`: Markdown report, score, roadmap, and comparison from
  an `audit-result.json`.
- `build-original-registry.py`: regenerate or verify `checks/original.json`
  against `checklists/*.md`.
- `quick-check.sh`: fast spot checks for a live URL and/or repo. Reports
  PASS / FAIL / NOT VERIFIED; nothing is skipped silently.

Each automated result is a starting point. Confirm every FAIL manually
against the matching check, and treat NOT VERIFIED as open work.
