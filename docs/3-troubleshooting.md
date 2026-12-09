# Troubleshooting

## Tools and environment

**`python3: command not found` / old Python.** The engine needs Python 3.8+.
On Windows install from python.org and use `py` instead of `python3`.

**Everything shows NOT VERIFIED.** That is expected on a first run: most
registry checks are manual. NOT VERIFIED means "do the named verification",
not "broken". For automated depth install the optional tools:
`pip install pip-audit`, gitleaks from its releases page, Node.js for
`npm audit`.

**`gitleaks`/`pip-audit` found but the audit says missing.** The tools must be
on the `PATH` of the shell running the audit. Verify with `gitleaks version`.

**npm audit fails with registry errors.** It needs network access. Run the
audit with `--offline` to skip network-dependent steps, or configure your
registry proxy.

## Reports and scoring

**The score looks low or high but coverage is small.** The score uses only
verified checks (PASS or FAIL). Unverified checks are excluded from it and
shown as "Verification coverage". A high score with low coverage means little:
verify more checks manually (or install the tools) and re-run.

**A FAIL looks wrong (false positive).** Static pattern matches are starting
points. Confirm or dismiss with the check's manual verification method; the
confidence column tells you how much to trust the automated signal.

**Comparison shows everything as new.** Comparison matches by check ID. Keep
using the same registry version between runs.

## Live URL checks

**`refusing live URL checks`.** Pass `--i-am-authorized` after confirming
written authorization. Live checks send benign GET/HEAD/OPTIONS requests only.

**Timeouts against the URL.** The engine uses 15s timeouts and reports
NOT VERIFIED on failure. Check reachability, TLS, and WAF rules that may
block a `security-audit/2.0` user agent.

## quick-check.sh on Windows

Run it in Git Bash or WSL; it needs `bash`, `curl`, and `grep`. The Python
tools (`audit.py` and friends) run natively in PowerShell/CMD.

## Registry and sync

**`OUT OF SYNC: checks/original.json`.** Someone edited `checklists/*.md`.
Regenerate with `python3 tools/build-original-registry.py`.

**Schema errors when loading checks.** Run
`python3 tools/build-original-registry.py --verify` and the test suite
(`python3 -m unittest discover -s tests -t .`) to see the exact field errors.
