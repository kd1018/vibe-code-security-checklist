# Part 13: Mobile and Desktop Clients

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 13.01 | No secrets in app binary | Unpack APK or IPA and search strings | No privileged keys |
| [ ] | 13.02 | Tokens in Keychain or Keystore | Inspect app data on test device | Not in plain files |
| [ ] | 13.03 | No cleartext traffic allowed | Review network security config and Info.plist | Cleartext disabled |
| [ ] | 13.04 | Certificate validation not bypassed | Route app through intercepting proxy with its CA | Connection refused if pinning enabled |
| [ ] | 13.05 | Deep links verified and validated | Trigger links with malicious parameters | No unauthorized actions |
| [ ] | 13.06 | WebViews restricted to trusted origins | Load test page that probes native bridge | Bridge unreachable |
| [ ] | 13.07 | Local databases encrypted; sensitive screens protected | Check app switcher snapshot and local files | No sensitive content visible |
| [ ] | 13.08 | Release builds have debugging off and quiet logs | Check manifest and logcat during login | No tokens or PII in logs |
| [ ] | 13.09 | Login uses system browser with PKCE | Review auth implementation | No embedded login WebView |
| [ ] | 13.10 | Electron windows hardened | Review BrowserWindow config; try require in renderer | contextIsolation true, nodeIntegration false, sandbox true |
| [ ] | 13.11 | Signing keys protected | Review CI secret access and key storage | Restricted to release jobs |

[Back to index](../README.md)
