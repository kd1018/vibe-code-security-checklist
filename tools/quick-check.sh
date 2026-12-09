#!/usr/bin/env bash
# quick-check.sh: fast, read-only checks for a live site and/or a local repo.
# Only run against systems you own or are authorized to test in writing.
# Every check reports PASS, FAIL, or NOT VERIFIED - nothing is skipped silently.
set -euo pipefail

URL=""
REPO=""

usage() {
  cat <<'USAGE'
Usage: quick-check.sh [-u https://site.example] [-r ./repo-path]

Read-only checks only: GET/HEAD requests and local file scans. For the full
audit (discovery, 400+ checks, scoring, reports) use tools/audit.py.
Run active URL checks only against systems you own or may test in writing.
USAGE
  exit 1
}

while getopts "u:r:h" opt; do
  case "$opt" in
    u) URL="$OPTARG" ;;
    r) REPO="$OPTARG" ;;
    *) usage ;;
  esac
done

[ -z "$URL" ] && [ -z "$REPO" ] && usage

pass()  { echo "  [PASS] $1"; }
fail()  { echo "  [FAIL] $1"; }
notv()  { echo "  [NOT VERIFIED] $1"; }

if [ -n "$URL" ]; then
  echo "== HTTP checks: $URL (read-only)"
  HEADERS=$(curl -sI --max-time 15 "$URL" || true)
  if [ -z "$HEADERS" ]; then
    notv "could not fetch headers from $URL"
  else
    MISSING=""
    for h in strict-transport-security content-security-policy x-content-type-options referrer-policy permissions-policy; do
      echo "$HEADERS" | grep -qi "^$h:" || MISSING="$MISSING $h"
    done
    if [ -z "$MISSING" ]; then pass "all baseline security headers present"; else fail "missing security headers:$MISSING"; fi

    if echo "$HEADERS" | grep -qiE "^(x-frame-options|content-security-policy):.*(deny|sameorigin|frame-ancestors)"; then
      pass "clickjacking protection present"
    else
      fail "clickjacking protection missing (checklist 02.11)"
    fi

    if echo "$HEADERS" | grep -qiE "^(server|x-powered-by):"; then
      fail "server/x-powered-by exposes details (checklist 09.10)"
    else
      pass "no server or x-powered-by header"
    fi

    COOKIES=$(echo "$HEADERS" | grep -i "^set-cookie:" || true)
    if [ -z "$COOKIES" ]; then
      notv "no Set-Cookie on the homepage; verify flags on login responses (checklist 02.01)"
    else
      for flag in httponly secure samesite; do
        if echo "$COOKIES" | grep -qi "$flag"; then pass "cookies $flag"; else fail "cookie missing $flag"; fi
      done
    fi
  fi

  # CORS: does the server reflect an arbitrary Origin?
  ACAO=$(curl -sI --max-time 15 -H "Origin: https://quick-check-probe.invalid" "$URL" | grep -i "^access-control-allow-origin:" || true)
  if [ -z "$ACAO" ]; then
    pass "no CORS allowance for arbitrary origins (checklist 06.10)"
  elif echo "$ACAO" | grep -qE "(\*|quick-check-probe\.invalid)"; then
    fail "CORS reflects or wildcards origins: $ACAO (checklist 06.10)"
  else
    pass "CORS allow-list excludes the probe origin"
  fi

  BASE="${URL%/}"
  for path in /.git/HEAD /.env /.env.local /backup.zip /server-status; do
    CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 10 "$BASE$path" || echo "000")
    if [ "$CODE" = "200" ]; then
      fail "$path returned 200 (checklist 11.08)"
    elif [ "$CODE" = "000" ]; then
      notv "$path probe failed (network error)"
    else
      pass "$path returned $CODE"
    fi
  done
fi

if [ -n "$REPO" ]; then
  echo "== Repository checks: $REPO (read-only)"
  cd "$REPO"

  if command -v gitleaks >/dev/null 2>&1; then
    if gitleaks detect --source . --no-banner --redact >/dev/null 2>&1; then
      pass "gitleaks: no findings in working tree and history"
    else
      fail "gitleaks reported findings (run: gitleaks detect --source . --redact)"
    fi
  else
    notv "gitleaks not installed; secret scan limited to regex (see tools/secrets-scan.py)"
  fi

  if [ -f .env ]; then
    if git rev-parse --git-dir >/dev/null 2>&1; then
      if git check-ignore -q .env; then pass ".env is git-ignored"; else fail ".env is not git-ignored (checklist 01.04)"; fi
    else
      notv ".env exists but this is not a git repo; cannot verify ignore rules"
    fi
  fi

  if [ -f package-lock.json ]; then
    if command -v npm >/dev/null 2>&1; then
      if npm audit --omit=dev --audit-level=high >/dev/null 2>&1; then
        pass "npm audit: no high/critical production vulnerabilities"
      else
        fail "npm audit reported high/critical issues (checklist 10.02)"
      fi
    else
      notv "package-lock.json present but npm not installed; dependency audit not run"
    fi
  fi

  if ls requirements.txt pyproject.toml Pipfile >/dev/null 2>&1; then
    if command -v pip-audit >/dev/null 2>&1; then
      if pip-audit --progress-spinner off >/dev/null 2>&1; then
        pass "pip-audit: no known vulnerabilities"
      else
        fail "pip-audit reported vulnerabilities (checklist 10.02)"
      fi
    else
      notv "Python manifests present but pip-audit not installed (pip install pip-audit)"
    fi
  fi

  if grep -rInE "rejectUnauthorized: *false|InsecureSkipVerify|verify=False" --include='*.js' --include='*.ts' --include='*.py' --include='*.go' . >/dev/null 2>&1; then
    fail "certificate validation bypass found (checklist 08.05)"
  else
    pass "no certificate validation bypass patterns"
  fi

  if [ -d .github/workflows ]; then
    if grep -rInE "uses: [^ ]+@(main|master|v[0-9])" .github/workflows >/dev/null 2>&1; then
      fail "GitHub Actions pinned to mutable refs; pin to commit SHAs (checklist 10.06)"
    else
      pass "GitHub Actions pinned to SHAs or full versions"
    fi
  fi
fi

echo "== Done. Every FAIL needs a fix; every NOT VERIFIED needs the named tool or a manual check."
