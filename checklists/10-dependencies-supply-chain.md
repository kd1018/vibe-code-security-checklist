# Part 10: Dependencies and Supply Chain

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 10.01 | Dependency scanning runs in CI | Review workflow files | Scan on every pull request and on schedule |
| [ ] | 10.02 | Critical and high vulnerabilities addressed | npm audit, pip-audit, or OSV-Scanner | No unaccepted critical or high findings |
| [ ] | 10.03 | New dependencies verified on registry | npm view package repository.url maintainers time.created | Real project with source and known maintainer |
| [ ] | 10.04 | Private package names protected | Review .npmrc and scope configuration | Internal names scoped or reserved |
| [ ] | 10.05 | Lockfile committed and enforced | Check git and CI install command | npm ci or equivalent used |
| [ ] | 10.06 | CI actions pinned to commit SHA | grep for uses: lines | Every third-party action pinned |
| [ ] | 10.07 | Install scripts reviewed | npm ls and review packages with install scripts | Each one justified |
| [ ] | 10.08 | Maintainer accounts use 2FA; tokens scoped | Review account and token settings | 2FA on, least-privilege tokens |
| [ ] | 10.09 | Unused and unmaintained dependencies removed | Run depcheck and review last release dates | No unused or abandoned critical packages |
| [ ] | 10.10 | Container images scanned | trivy image yourapp:tag | No unaccepted critical findings |
| [ ] | 10.11 | SBOM generated per release | Generate with syft or CycloneDX tooling | SBOM stored with each release |

[Back to index](../README.md)
