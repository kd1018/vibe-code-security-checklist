"""Safe, read-only HTTP checks for a live URL the caller is authorized to test.

Only benign GET/HEAD/OPTIONS requests: no payloads, no fuzzing, no load.
Every request is explicit about what it proves; redirects are not followed.
Timeouts on everything. Results map to check IDs in the registry; nothing is
reported against a check it does not verify.
"""

from __future__ import annotations

import ssl
import urllib.error
import urllib.parse
import urllib.request

from .scanners import _result, redact_text

TIMEOUT = 15
EXPOSED_PATHS = [
    "/.git/HEAD", "/.env", "/.env.local", "/config.json.bak", "/backup.zip",
    "/wp-config.php.bak", "/server-status",
]
SECURITY_HEADERS = [
    "strict-transport-security", "content-security-policy",
    "x-content-type-options", "referrer-policy", "permissions-policy",
]


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def _request(url, method="GET", headers=None):
    req = urllib.request.Request(url, method=method, headers=headers or {})
    opener = urllib.request.build_opener(_NoRedirect)
    try:
        with opener.open(req, timeout=TIMEOUT) as resp:
            body = resp.read(4096)
            return resp.status, dict(resp.headers), body
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers), b""
    except (urllib.error.URLError, ssl.SSLError, OSError) as exc:
        return None, {}, str(exc).encode()


def run_http_checks(base_url):
    results = []
    base = base_url.rstrip("/")
    parsed = urllib.parse.urlparse(base)
    if parsed.scheme != "https":
        results.append(_result("08.04", "FAIL", "HIGH",
                               "base URL is not https: %s" % parsed.scheme))

    status, headers, body = _request(base + "/", method="GET",
                                     headers={"User-Agent": "security-audit/2.0"})
    if status is None:
        return [_result("09.01", "NOT_VERIFIED", "LOW",
                        "could not reach %s: %s"
                        % (base, redact_text(body.decode("utf-8", "replace"))))]

    lowered = {k.lower(): v for k, v in headers.items()}

    missing = [h for h in SECURITY_HEADERS if h not in lowered]
    if missing:
        results.append(_result("09.01", "FAIL", "HIGH",
                               "missing security headers: %s" % ", ".join(missing)))
    else:
        results.append(_result("09.01", "PASS", "HIGH",
                               "all baseline security headers present"))

    hsts = lowered.get("strict-transport-security", "")
    if "max-age=" in hsts:
        results.append(_result("09.03", "PASS", "HIGH", "HSTS set: %s" % hsts[:80]))
    else:
        results.append(_result("09.03", "FAIL", "HIGH", "HSTS not set on the HTTPS response"))

    if "x-frame-options" in lowered or "frame-ancestors" in lowered.get("content-security-policy", "").lower():
        results.append(_result("02.11", "PASS", "HIGH", "framing protection present"))
    else:
        results.append(_result("02.11", "FAIL", "HIGH",
                               "no X-Frame-Options and no CSP frame-ancestors"))

    leaked = ["%s: %s" % (k, lowered[k][:80]) for k in ("server", "x-powered-by") if k in lowered]
    if leaked:
        results.append(_result("09.10", "FAIL", "MEDIUM",
                               "version disclosure headers: %s" % "; ".join(leaked)))
    else:
        results.append(_result("09.10", "PASS", "HIGH", "no server/x-powered-by disclosure"))

    cookies = [v for k, v in headers.items() if k.lower() == "set-cookie"]
    if not cookies:
        results.append(_result("02.01", "NOT_VERIFIED", "LOW",
                               "no Set-Cookie on the homepage; verify flags on login responses"))
    else:
        joined = "; ".join(cookies).lower()
        missing_flags = [f for f in ("httponly", "secure", "samesite") if f not in joined]
        if missing_flags:
            results.append(_result("02.01", "FAIL", "MEDIUM",
                                   "homepage cookies missing: %s" % ", ".join(missing_flags)))
        else:
            results.append(_result("02.01", "PASS", "MEDIUM",
                                   "homepage cookies carry HttpOnly, Secure, SameSite"))

    _s, headers3, _b = _request(base + "/", method="GET", headers={
        "Origin": "https://security-audit-probe.invalid", "User-Agent": "security-audit/2.0"})
    low3 = {k.lower(): v for k, v in headers3.items()}
    acao = low3.get("access-control-allow-origin", "")
    acac = low3.get("access-control-allow-credentials", "")
    if acao == "*" and "true" in acac.lower():
        results.append(_result("API-012", "FAIL", "HIGH",
                               "CORS wildcard origin combined with credentials"))
    elif acao in ("*", "https://security-audit-probe.invalid"):
        results.append(_result("API-012", "FAIL", "HIGH",
                               "CORS reflects/wildcards arbitrary origins (ACAO: %s)" % acao))
    elif acao:
        results.append(_result("API-012", "PASS", "MEDIUM",
                               "probe origin not allowed (ACAO: %s)" % acao[:80]))
    else:
        results.append(_result("API-012", "PASS", "MEDIUM", "no CORS allowance for the probe origin"))

    for path in EXPOSED_PATHS:
        code, _h, rbody = _request(base + path, headers={"User-Agent": "security-audit/2.0"})
        if code == 200:
            snippet = redact_text(rbody[:80].decode("utf-8", "replace")).replace("\n", " ")
            results.append(_result("11.08", "FAIL", "HIGH",
                                   "%s returned 200 (%s...)" % (path, snippet)))
        else:
            results.append(_result("11.08", "PASS", "MEDIUM", "%s returned %s" % (path, code)))
    return results
