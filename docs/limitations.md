# Limitations

This toolkit finds evidence of specific weaknesses. It cannot prove an
application is secure. Read this before relying on any result.

## What the audit cannot do

- **Prove absence of vulnerabilities.** Automated checks cover known patterns;
  novel or business-logic flaws need human review. Most registry checks are
  manual by design: they appear as NOT VERIFIED until a person performs them.
- **Replace a penetration test.** Live checks are deliberately benign
  (GET/HEAD/OPTIONS). No exploitation, fuzzing, or load testing is performed.
- **Verify server-side behavior from the repo alone.** RLS policies, deployed
  configuration, IAM, and runtime data flows need live or console access and
  manual verification.
- **Guarantee completeness of secret scanning.** The builtin scanner uses
  regexes for known formats; gitleaks/trufflehog catch more. Encoded, split,
  or unusual secrets can evade both.
- **Judge intent.** A flagged pattern (eval, innerHTML) may be safe in
  context; confidence levels reflect this. Confirm FAIL items manually.

## Known technical limits

- Dependency auditing requires ecosystem tools (npm, pip-audit, osv-scanner);
  without them the check is NOT VERIFIED, not passed.
- The engine scans text files up to 512 KB and skips dependency directories
  (node_modules, .venv, ...). Secrets inside built artifacts there are out of
  scope for the static scan.
- Live checks observe only the entry URL given; other hosts, ports, and
  authenticated surfaces are not probed.
- Comparison matches findings by check ID; renamed checks appear as new.
- The score covers only applicable checks; a narrow technology profile means
  a thinner denominator.

## Honest-result guarantees the tests enforce

- A command completing is never, by itself, a PASS.
- N/A and NOT VERIFIED are never counted as PASS and never hide a prior FAIL.
- Reports never contain complete secret values.
- Audit mode never modifies the target; remediation requires an approval file.
