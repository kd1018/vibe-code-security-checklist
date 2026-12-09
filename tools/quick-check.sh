#!/usr/bin/env bash
# quick-check.sh: fast, read-only checks for a live site and/or a local repo.
# Only run against systems you own or are authorized to test.
set -euo pipefail

URL=""
REPO=""

usage() {
  echo "Usage: $0 [-u https://site.example] [-r ./repo-path]"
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

pass() { echo "  [PASS] $1"; }
fail() { echo "  [FAIL] $1"; }
info() { echo "  [INFO] $1"; }

if [ -n "$URL" ]; then
  echo "== HTTP checks: $URL"
  HEADERS=$(curl -sI --max-time 15 "$URL" || true)

  for h in strict-transport-security content-security-policy x-content-type-options referrer-policy permissions-policy; do
    if echo "$HEADERS" | grep -qi "^$h:"; then pass "$h present"; else fail "$h missing"; fi
  done

  if echo "$HEADERS" | grep -qiE "^(x-frame-options|content-security-policy):.*(deny|frame-ancestors)"; then
    pass "clickjacking protection present"
  else
    fail "clickjacking protection missing"
  fi

  if echo "$HEADERS" | grep -qiE "^(server|x-powered-by):"; then
    fail "server or x-powered-by header exposes details"
  else
    pass "no server or x-powered-by header"
  fi

  COOKIES=$(echo "$HEADERS" | grep -i "^set-cookie:" || true)
  if [ -z "$COOKIES" ]; then
    info "no Set-Cookie on the homepage (check login responses too)"
  else
    echo "$COOKIES" | grep -qi "httponly" && pass "cookies HttpOnly" || fail "cookie missing HttpOnly"
    echo "$COOKIES" | grep -qi "secure" && pass "cookies Secure" || fail "cookie missing Secure"
    echo "$COOKIES" | grep -qi "samesite" && pass "cookies SameSite" || fail "cookie missing SameSite"
  fi

  BASE="${URL%/}"
  for path in /.git/HEAD /.env /backup.zip /package.json; do
    CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 10 "$BASE$path" || echo "000")
    if [ "$CODE" = "200" ] && [ "$path" != "/package.json" ]; then
      fail "$path returned 200"
    else
      pass "$path returned $CODE"
    fi
  done
fi

if [ -n "$REPO" ]; then
  echo "== Repository checks: $REPO"
  cd "$REPO"

  if command -v gitleaks >/dev/null 2>&1; then
    if gitleaks detect --source . --no-banner --redact >/dev/null 2>&1; then
      pass "gitleaks: no findings in history"
    else
      fail "gitleaks reported findings (run: gitleaks detect --source . --redact)"
    fi
  else
    info "gitleaks not installed, skipping secret scan"
  fi

  if [ -f .env ] && git rev-parse --git-dir >/dev/null 2>&1; then
    if git check-ignore -q .env; then pass ".env is git-ignored"; else fail ".env is not git-ignored"; fi
  fi

  if [ -f package-lock.json ] && command -v npm >/dev/null 2>&1; then
    if npm audit --omit=dev --audit-level=high >/dev/null 2>&1; then
      pass "npm audit: no high or critical production vulnerabilities"
    else
      fail "npm audit reported high or critical issues (run: npm audit --omit=dev)"
    fi
  else
    info "no package-lock.json or npm not found, skipping npm audit"
  fi

  if grep -rInE "rejectUnauthorized: *false|InsecureSkipVerify|verify=False" --include='*.js' --include='*.ts' --include='*.py' --include='*.go' . >/dev/null 2>&1; then
    fail "certificate validation bypass found (search for rejectUnauthorized, InsecureSkipVerify, verify=False)"
  else
    pass "no certificate validation bypass patterns"
  fi

  if grep -rInE "uses: [^ ]+@(main|master|v[0-9])" .github/workflows >/dev/null 2>&1; then
    info "GitHub Actions pinned to tags or branches; pin to commit SHAs (Part 10.06)"
  fi
fi

echo "== Done. Review every FAIL and INFO item against the checklists."
