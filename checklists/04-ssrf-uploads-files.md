# Part 04: SSRF, Uploads, and File Access

Work through each check, record evidence, and mark it done only when the pass condition is met. See the [index](../README.md) for context and the [quick-check script](../tools/quick-check.sh) for automated helpers.

| Done | ID | Check | How to verify | Pass when |
|:---:|---|---|---|---|
| [ ] | 04.01 | URL fetchers block private and metadata addresses | Submit 127.0.0.1 and 169.254.169.254 to each fetch feature | Request blocked with no response body |
| [ ] | 04.02 | Redirects re-validated or disabled | Use a public redirect to an internal address | Redirect not followed |
| [ ] | 04.03 | Fetchers have timeouts and size limits | Point fetcher at a slow or large response | Request aborted |
| [ ] | 04.04 | Uploads validated by content, not extension | Rename an executable or script to .png | Rejected |
| [ ] | 04.05 | Stored filenames are generated | Inspect storage paths after upload | No user-supplied names on disk |
| [ ] | 04.06 | User content served from a separate origin | Open an uploaded HTML file by its URL | Runs on separate domain, not main app |
| [ ] | 04.07 | SVG and HTML uploads cannot run script on main domain | Upload SVG with onload handler | No script execution on main domain |
| [ ] | 04.08 | Path traversal blocked | Request files with ../ and encoded variants | 400 or 404 |
| [ ] | 04.09 | Archive extraction limits and zip-slip check | Upload zip with ../ entries and a zip bomb | Extraction refused or contained |
| [ ] | 04.10 | Buckets private; signed URLs short-lived | Request stored objects without authorization | Access denied |
| [ ] | 04.11 | Sensitive and VCS files not served | Request /.git/HEAD, /.env, /backup.zip | 404 or 403 |

[Back to index](../README.md)
