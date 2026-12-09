# Contributing

Thanks for helping improve this checklist.

## Ground rules

- Every check needs an ID, a verification method, and a pass condition.
- Verification steps must be safe to run on systems you own or are authorized to test.
- Don't include real secrets, real customer data, or working exploit payloads aimed at named products.
- Keep language neutral and vendor-agnostic where possible. Name a vendor only as an example.

## Adding or changing a check

1. Edit the relevant file in `checklists/`.
2. Keep the table format: `| [ ] | ID | Check | How to verify | Pass when |`.
3. Update the check count in the README table if it changes.
4. Use the next free ID in the part. Don't renumber existing IDs, since others may reference them.

## Pull requests

- Use the pull request template.
- Describe what changed and why.
- Make sure the markdown lint workflow passes.

## Reporting issues

Use the "Checklist improvement" issue template for missing checks, unclear steps, or outdated guidance.

## Commit messages

Use short, imperative subjects, for example `Add SSRF check for webhook retries`.
