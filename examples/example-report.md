# Security Audit Report

- Target: `/home/sandbox/vibe-code-security-checklist/tests/fixtures/vulnerable-app`
- Generated: 2026-12-09T08:20:58Z by engine v2.0.0 (mode: audit)

## Executive summary

- Overall risk: **CRITICAL**
- Applicable checks: 336 (of 336 total in registry scope)
- Passed: 1 | Failed: 9 | Not verified: 326 | Not applicable: 70 | Informational: 0
- Failed by severity: CRITICAL=5, HIGH=4, MEDIUM=0, LOW=0, INFORMATIONAL=0
- Security score: **0.3 / 100**

Top recommendations:
1. **01.01** (CRITICAL, MEDIUM): Remediate so the pass condition holds: Zero verified findings
1. **JS-001** (CRITICAL, HIGH): Move the secret to a server-only variable; rotate the exposed value; rebuild.
1. **PY-001** (CRITICAL, HIGH): Remove debug=True; gate any debug behind environment checks that fail in prod.
1. **PY-009** (CRITICAL, MEDIUM): Use argv lists with shell=False; allow-list inputs; avoid shells entirely.
1. **PY-011** (CRITICAL, MEDIUM): Remove eval/exec; use literal_eval for data, dispatch tables for logic.

## Findings

| ID | Check | Severity | Confidence | Status | Location |
|---|---|---|---|---|---|
| F-0001 | 01.01 | CRITICAL | MEDIUM | FAIL | app.py:7 |
| F-0002 | 01.02 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0003 | 01.03 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0004 | 01.04 | HIGH | LOW | NOT_VERIFIED | - |
| F-0005 | 01.05 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0006 | 01.06 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0007 | 01.07 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0008 | 01.08 | HIGH | LOW | NOT_VERIFIED | - |
| F-0009 | 01.09 | HIGH | LOW | NOT_VERIFIED | - |
| F-0010 | 01.10 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0011 | 01.11 | HIGH | LOW | NOT_VERIFIED | - |
| F-0012 | 01.12 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0013 | 01.13 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0014 | 02.01 | HIGH | LOW | NOT_VERIFIED | - |
| F-0015 | 02.02 | HIGH | LOW | NOT_VERIFIED | - |
| F-0016 | 02.03 | HIGH | LOW | NOT_VERIFIED | - |
| F-0017 | 02.04 | HIGH | LOW | NOT_VERIFIED | - |
| F-0018 | 02.05 | HIGH | LOW | NOT_VERIFIED | - |
| F-0019 | 02.06 | HIGH | LOW | NOT_VERIFIED | - |
| F-0020 | 02.07 | HIGH | LOW | NOT_VERIFIED | - |
| F-0021 | 02.08 | HIGH | LOW | NOT_VERIFIED | - |
| F-0022 | 02.09 | HIGH | LOW | NOT_VERIFIED | - |
| F-0023 | 02.10 | HIGH | LOW | NOT_VERIFIED | - |
| F-0024 | 02.11 | HIGH | LOW | NOT_VERIFIED | - |
| F-0025 | 02.12 | HIGH | LOW | NOT_VERIFIED | - |
| F-0026 | 03.01 | HIGH | LOW | NOT_VERIFIED | - |
| F-0027 | 03.02 | HIGH | LOW | NOT_VERIFIED | - |
| F-0028 | 03.03 | HIGH | LOW | NOT_VERIFIED | - |
| F-0029 | 03.04 | HIGH | LOW | NOT_VERIFIED | - |
| F-0030 | 03.05 | HIGH | LOW | NOT_VERIFIED | - |
| F-0031 | 03.06 | HIGH | LOW | NOT_VERIFIED | - |
| F-0032 | 03.07 | HIGH | LOW | NOT_VERIFIED | - |
| F-0033 | 03.08 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0034 | 03.09 | HIGH | LOW | NOT_VERIFIED | - |
| F-0035 | 03.10 | HIGH | LOW | NOT_VERIFIED | - |
| F-0036 | 03.11 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0037 | 04.01 | HIGH | LOW | NOT_VERIFIED | - |
| F-0038 | 04.02 | HIGH | LOW | NOT_VERIFIED | - |
| F-0039 | 04.03 | HIGH | LOW | NOT_VERIFIED | - |
| F-0040 | 04.04 | HIGH | LOW | NOT_VERIFIED | - |
| F-0041 | 04.05 | HIGH | LOW | NOT_VERIFIED | - |
| F-0042 | 04.06 | HIGH | LOW | NOT_VERIFIED | - |
| F-0043 | 04.07 | HIGH | LOW | NOT_VERIFIED | - |
| F-0044 | 04.08 | HIGH | LOW | NOT_VERIFIED | - |
| F-0045 | 04.09 | HIGH | LOW | NOT_VERIFIED | - |
| F-0046 | 04.10 | HIGH | LOW | NOT_VERIFIED | - |
| F-0047 | 04.11 | HIGH | LOW | NOT_VERIFIED | - |
| F-0048 | 05.01 | HIGH | LOW | NOT_VERIFIED | - |
| F-0049 | 05.02 | HIGH | LOW | NOT_VERIFIED | - |
| F-0050 | 05.03 | HIGH | LOW | NOT_VERIFIED | - |
| F-0051 | 05.04 | HIGH | LOW | NOT_VERIFIED | - |
| F-0052 | 05.05 | HIGH | LOW | NOT_VERIFIED | - |
| F-0053 | 05.06 | HIGH | LOW | NOT_VERIFIED | - |
| F-0054 | 05.07 | HIGH | LOW | NOT_VERIFIED | - |
| F-0055 | 05.08 | HIGH | LOW | NOT_VERIFIED | - |
| F-0056 | 05.09 | HIGH | LOW | NOT_VERIFIED | - |
| F-0057 | 05.10 | HIGH | LOW | NOT_VERIFIED | - |
| F-0058 | 06.01 | HIGH | LOW | NOT_VERIFIED | - |
| F-0059 | 06.02 | HIGH | LOW | NOT_VERIFIED | - |
| F-0060 | 06.03 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0061 | 06.04 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0062 | 06.05 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0063 | 06.06 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0064 | 06.07 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0065 | 06.08 | HIGH | LOW | NOT_VERIFIED | - |
| F-0066 | 06.10 | HIGH | LOW | NOT_VERIFIED | - |
| F-0067 | 07.01 | HIGH | LOW | NOT_VERIFIED | - |
| F-0068 | 07.02 | HIGH | LOW | NOT_VERIFIED | - |
| F-0069 | 07.03 | HIGH | LOW | NOT_VERIFIED | - |
| F-0070 | 07.04 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0071 | 07.05 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0072 | 07.06 | HIGH | LOW | NOT_VERIFIED | - |
| F-0073 | 07.07 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0074 | 07.08 | HIGH | LOW | NOT_VERIFIED | - |
| F-0075 | 07.09 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0076 | 07.10 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0077 | 07.11 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0078 | 08.01 | HIGH | LOW | NOT_VERIFIED | - |
| F-0079 | 08.02 | HIGH | LOW | NOT_VERIFIED | - |
| F-0080 | 08.03 | HIGH | LOW | NOT_VERIFIED | - |
| F-0081 | 08.04 | HIGH | LOW | NOT_VERIFIED | - |
| F-0082 | 08.05 | HIGH | HIGH | FAIL | client.js:3 |
| F-0083 | 08.06 | HIGH | LOW | NOT_VERIFIED | - |
| F-0084 | 08.07 | HIGH | LOW | NOT_VERIFIED | - |
| F-0085 | 08.08 | HIGH | LOW | NOT_VERIFIED | - |
| F-0086 | 08.09 | HIGH | LOW | NOT_VERIFIED | - |
| F-0087 | 08.10 | HIGH | LOW | NOT_VERIFIED | - |
| F-0088 | 09.01 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0089 | 09.02 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0090 | 09.03 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0091 | 09.04 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0092 | 09.05 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0093 | 09.06 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0094 | 09.07 | HIGH | LOW | NOT_VERIFIED | - |
| F-0095 | 09.08 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0096 | 09.09 | HIGH | LOW | NOT_VERIFIED | - |
| F-0097 | 09.10 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0098 | 10.01 | HIGH | LOW | NOT_VERIFIED | - |
| F-0099 | 10.02 | HIGH | LOW | NOT_VERIFIED | - |
| F-0100 | 10.03 | HIGH | LOW | NOT_VERIFIED | - |
| F-0101 | 10.04 | HIGH | LOW | NOT_VERIFIED | - |
| F-0102 | 10.05 | HIGH | LOW | NOT_VERIFIED | - |
| F-0103 | 10.06 | HIGH | MEDIUM | FAIL | .github/workflows/ci.yml:7 |
| F-0104 | 10.07 | HIGH | LOW | NOT_VERIFIED | - |
| F-0105 | 10.08 | HIGH | LOW | NOT_VERIFIED | - |
| F-0106 | 10.09 | HIGH | LOW | NOT_VERIFIED | - |
| F-0107 | 10.11 | HIGH | LOW | NOT_VERIFIED | - |
| F-0108 | 11.01 | HIGH | LOW | NOT_VERIFIED | - |
| F-0109 | 11.02 | HIGH | LOW | NOT_VERIFIED | - |
| F-0110 | 11.03 | HIGH | LOW | NOT_VERIFIED | - |
| F-0111 | 11.04 | HIGH | LOW | NOT_VERIFIED | - |
| F-0112 | 11.05 | HIGH | LOW | NOT_VERIFIED | - |
| F-0113 | 11.06 | HIGH | LOW | NOT_VERIFIED | - |
| F-0114 | 11.07 | HIGH | LOW | NOT_VERIFIED | - |
| F-0115 | 11.08 | HIGH | LOW | NOT_VERIFIED | - |
| F-0116 | 11.10 | HIGH | LOW | NOT_VERIFIED | - |
| F-0117 | 11.11 | HIGH | LOW | NOT_VERIFIED | - |
| F-0118 | 11.12 | HIGH | LOW | NOT_VERIFIED | - |
| F-0119 | 12.01 | HIGH | LOW | NOT_VERIFIED | - |
| F-0120 | 12.03 | HIGH | LOW | NOT_VERIFIED | - |
| F-0121 | 12.05 | HIGH | LOW | NOT_VERIFIED | - |
| F-0122 | 12.07 | HIGH | LOW | NOT_VERIFIED | - |
| F-0123 | 12.08 | HIGH | LOW | NOT_VERIFIED | - |
| F-0124 | 12.09 | HIGH | LOW | NOT_VERIFIED | - |
| F-0125 | 12.10 | HIGH | LOW | NOT_VERIFIED | - |
| F-0126 | 12.11 | HIGH | LOW | NOT_VERIFIED | - |
| F-0127 | 12.12 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0128 | 13.01 | HIGH | LOW | NOT_VERIFIED | - |
| F-0129 | 13.02 | HIGH | LOW | NOT_VERIFIED | - |
| F-0130 | 13.03 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0131 | 13.04 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0132 | 13.05 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0133 | 13.06 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0134 | 13.07 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0135 | 13.08 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0136 | 13.09 | HIGH | LOW | NOT_VERIFIED | - |
| F-0137 | 13.11 | HIGH | LOW | NOT_VERIFIED | - |
| F-0138 | 14.01 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0139 | 14.02 | HIGH | LOW | NOT_VERIFIED | - |
| F-0140 | 14.03 | HIGH | LOW | NOT_VERIFIED | - |
| F-0141 | 14.04 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0142 | 14.05 | HIGH | LOW | NOT_VERIFIED | - |
| F-0143 | 14.06 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0144 | 14.07 | HIGH | LOW | NOT_VERIFIED | - |
| F-0145 | 14.08 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0146 | 14.09 | HIGH | LOW | NOT_VERIFIED | - |
| F-0147 | 14.10 | HIGH | LOW | NOT_VERIFIED | - |
| F-0148 | 14.11 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0149 | 15.01 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0150 | 15.02 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0151 | 15.03 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0152 | 15.04 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0153 | 15.05 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0154 | 15.06 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0155 | 15.07 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0156 | 15.08 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0157 | 15.09 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0158 | 15.10 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0159 | 16.01 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0160 | 16.02 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0161 | 16.03 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0162 | 16.04 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0163 | 16.05 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0164 | 16.06 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0165 | 16.07 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0166 | 16.08 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0167 | 16.09 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0168 | 16.10 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0169 | 16.11 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0170 | 16.12 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0171 | 17.01 | HIGH | LOW | NOT_VERIFIED | - |
| F-0172 | 17.02 | HIGH | LOW | NOT_VERIFIED | - |
| F-0173 | 17.03 | HIGH | LOW | NOT_VERIFIED | - |
| F-0174 | 17.04 | HIGH | LOW | NOT_VERIFIED | - |
| F-0175 | 17.05 | HIGH | LOW | NOT_VERIFIED | - |
| F-0176 | 17.06 | HIGH | LOW | NOT_VERIFIED | - |
| F-0177 | 17.07 | HIGH | LOW | NOT_VERIFIED | - |
| F-0178 | 17.08 | HIGH | LOW | NOT_VERIFIED | - |
| F-0179 | 17.09 | HIGH | LOW | NOT_VERIFIED | - |
| F-0180 | 17.10 | HIGH | LOW | NOT_VERIFIED | - |
| F-0181 | 17.11 | HIGH | LOW | NOT_VERIFIED | - |
| F-0182 | 18.01 | LOW | LOW | NOT_VERIFIED | - |
| F-0183 | 18.02 | LOW | LOW | NOT_VERIFIED | - |
| F-0184 | 18.03 | LOW | LOW | NOT_VERIFIED | - |
| F-0185 | 18.04 | LOW | LOW | NOT_VERIFIED | - |
| F-0186 | 18.05 | LOW | LOW | NOT_VERIFIED | - |
| F-0187 | 18.06 | LOW | LOW | NOT_VERIFIED | - |
| F-0188 | 18.07 | LOW | LOW | NOT_VERIFIED | - |
| F-0189 | 18.08 | LOW | LOW | NOT_VERIFIED | - |
| F-0190 | 18.09 | HIGH | LOW | NOT_VERIFIED | - |
| F-0191 | 18.10 | LOW | LOW | NOT_VERIFIED | - |
| F-0192 | 18.11 | LOW | LOW | NOT_VERIFIED | - |
| F-0193 | AI-001 | HIGH | LOW | NOT_VERIFIED | - |
| F-0194 | AI-002 | HIGH | LOW | NOT_VERIFIED | - |
| F-0195 | AI-003 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0196 | AI-004 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0197 | AI-005 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0198 | AI-006 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0199 | AI-007 | HIGH | LOW | NOT_VERIFIED | - |
| F-0200 | AI-008 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0201 | AI-009 | HIGH | LOW | NOT_VERIFIED | - |
| F-0202 | AI-010 | HIGH | LOW | NOT_VERIFIED | - |
| F-0203 | AI-011 | HIGH | LOW | NOT_VERIFIED | - |
| F-0204 | AI-012 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0205 | AI-013 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0206 | AI-014 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0207 | AI-015 | HIGH | LOW | NOT_VERIFIED | - |
| F-0208 | AI-016 | HIGH | LOW | NOT_VERIFIED | - |
| F-0209 | AI-017 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0210 | AI-018 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0211 | API-012 | HIGH | LOW | NOT_VERIFIED | - |
| F-0212 | API-015 | HIGH | LOW | NOT_VERIFIED | - |
| F-0213 | ARCH-001 | INFORMATIONAL | LOW | NOT_VERIFIED | - |
| F-0214 | ARCH-002 | INFORMATIONAL | LOW | NOT_VERIFIED | - |
| F-0215 | ARCH-003 | HIGH | LOW | NOT_VERIFIED | - |
| F-0216 | ARCH-004 | HIGH | LOW | NOT_VERIFIED | - |
| F-0217 | ARCH-005 | HIGH | LOW | NOT_VERIFIED | - |
| F-0218 | ARCH-006 | HIGH | LOW | NOT_VERIFIED | - |
| F-0219 | ARCH-007 | HIGH | LOW | NOT_VERIFIED | - |
| F-0220 | ARCH-008 | HIGH | LOW | NOT_VERIFIED | - |
| F-0221 | ARCH-009 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0222 | ARCH-010 | HIGH | LOW | NOT_VERIFIED | - |
| F-0223 | ARCH-011 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0224 | ARCH-012 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0225 | AUTH-002 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0226 | AUTH-003 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0227 | AUTH-004 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0228 | AUTH-005 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0229 | AUTH-006 | HIGH | LOW | NOT_VERIFIED | - |
| F-0230 | AUTH-007 | HIGH | LOW | NOT_VERIFIED | - |
| F-0231 | AUTH-008 | HIGH | LOW | NOT_VERIFIED | - |
| F-0232 | AUTH-011 | HIGH | LOW | NOT_VERIFIED | - |
| F-0233 | AUTH-012 | HIGH | LOW | NOT_VERIFIED | - |
| F-0234 | AUTH-013 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0235 | AUTH-014 | HIGH | LOW | NOT_VERIFIED | - |
| F-0236 | AUTH-015 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0237 | DB-003 | HIGH | LOW | NOT_VERIFIED | - |
| F-0238 | DB-004 | HIGH | LOW | NOT_VERIFIED | - |
| F-0239 | DB-005 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0240 | DB-009 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0241 | DB-010 | HIGH | LOW | NOT_VERIFIED | - |
| F-0242 | DB-011 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0243 | DB-012 | HIGH | LOW | NOT_VERIFIED | - |
| F-0244 | DB-013 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0245 | DB-014 | HIGH | LOW | NOT_VERIFIED | - |
| F-0246 | DB-015 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0247 | DB-016 | HIGH | LOW | NOT_VERIFIED | - |
| F-0248 | DB-017 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0249 | INFRA-005 | HIGH | LOW | NOT_VERIFIED | - |
| F-0250 | INFRA-006 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0251 | INFRA-007 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0252 | INFRA-008 | HIGH | LOW | NOT_VERIFIED | - |
| F-0253 | INFRA-009 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0254 | INFRA-010 | HIGH | LOW | NOT_VERIFIED | - |
| F-0255 | INFRA-011 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0256 | INFRA-013 | HIGH | LOW | NOT_VERIFIED | - |
| F-0257 | INFRA-014 | HIGH | LOW | NOT_VERIFIED | - |
| F-0258 | INFRA-015 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0259 | INFRA-016 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0260 | JS-001 | CRITICAL | HIGH | FAIL | .env:1 |
| F-0261 | JS-002 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0262 | JS-003 | HIGH | LOW | NOT_VERIFIED | - |
| F-0263 | JS-004 | HIGH | MEDIUM | FAIL | client.js:2 |
| F-0264 | JS-005 | HIGH | LOW | NOT_VERIFIED | - |
| F-0265 | JS-006 | HIGH | MEDIUM | PASS | - |
| F-0266 | JS-007 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0267 | JS-008 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0268 | JS-009 | HIGH | LOW | NOT_VERIFIED | - |
| F-0269 | JS-010 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0270 | JS-011 | HIGH | LOW | NOT_VERIFIED | - |
| F-0271 | JS-012 | HIGH | LOW | NOT_VERIFIED | - |
| F-0272 | JS-013 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0273 | JS-014 | HIGH | LOW | NOT_VERIFIED | - |
| F-0274 | JS-015 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0275 | JS-016 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0276 | JS-017 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0277 | JS-018 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0278 | JS-019 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0279 | PAY-001 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0280 | PAY-002 | HIGH | LOW | NOT_VERIFIED | - |
| F-0281 | PAY-003 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0282 | PAY-004 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0283 | PAY-005 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0284 | PAY-006 | HIGH | LOW | NOT_VERIFIED | - |
| F-0285 | PAY-007 | HIGH | LOW | NOT_VERIFIED | - |
| F-0286 | PAY-008 | HIGH | LOW | NOT_VERIFIED | - |
| F-0287 | PAY-009 | HIGH | LOW | NOT_VERIFIED | - |
| F-0288 | PAY-010 | HIGH | LOW | NOT_VERIFIED | - |
| F-0289 | PAY-011 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0290 | PAY-012 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0291 | PAY-013 | HIGH | LOW | NOT_VERIFIED | - |
| F-0292 | PAY-014 | HIGH | LOW | NOT_VERIFIED | - |
| F-0293 | PRIV-001 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0294 | PRIV-002 | HIGH | LOW | NOT_VERIFIED | - |
| F-0295 | PRIV-003 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0296 | PRIV-004 | HIGH | LOW | NOT_VERIFIED | - |
| F-0297 | PRIV-005 | HIGH | LOW | NOT_VERIFIED | - |
| F-0298 | PRIV-006 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0299 | PRIV-007 | HIGH | LOW | NOT_VERIFIED | - |
| F-0300 | PRIV-008 | HIGH | LOW | NOT_VERIFIED | - |
| F-0301 | PRIV-009 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0302 | PRIV-010 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0303 | PY-001 | CRITICAL | HIGH | FAIL | app.py:30 |
| F-0304 | PY-002 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0305 | PY-003 | HIGH | LOW | NOT_VERIFIED | - |
| F-0306 | PY-004 | HIGH | LOW | NOT_VERIFIED | - |
| F-0307 | PY-005 | HIGH | LOW | NOT_VERIFIED | - |
| F-0308 | PY-006 | HIGH | LOW | NOT_VERIFIED | - |
| F-0309 | PY-007 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0310 | PY-008 | HIGH | MEDIUM | FAIL | app.py:26 |
| F-0311 | PY-009 | CRITICAL | MEDIUM | FAIL | app.py:16 |
| F-0312 | PY-010 | HIGH | LOW | NOT_VERIFIED | - |
| F-0313 | PY-011 | CRITICAL | MEDIUM | FAIL | app.py:21 |
| F-0314 | PY-012 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0315 | PY-013 | HIGH | LOW | NOT_VERIFIED | - |
| F-0316 | PY-014 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0317 | PY-015 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0318 | PY-016 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0319 | PY-017 | HIGH | LOW | NOT_VERIFIED | - |
| F-0320 | PY-018 | HIGH | LOW | NOT_VERIFIED | - |
| F-0321 | VAULT-001 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0322 | VAULT-002 | HIGH | LOW | NOT_VERIFIED | - |
| F-0323 | VAULT-003 | HIGH | LOW | NOT_VERIFIED | - |
| F-0324 | VAULT-004 | HIGH | LOW | NOT_VERIFIED | - |
| F-0325 | VAULT-005 | HIGH | LOW | NOT_VERIFIED | - |
| F-0326 | VAULT-006 | HIGH | LOW | NOT_VERIFIED | - |
| F-0327 | VAULT-007 | HIGH | LOW | NOT_VERIFIED | - |
| F-0328 | VAULT-008 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0329 | VAULT-009 | HIGH | LOW | NOT_VERIFIED | - |
| F-0330 | VAULT-010 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0331 | VAULT-011 | HIGH | LOW | NOT_VERIFIED | - |
| F-0332 | VAULT-012 | HIGH | LOW | NOT_VERIFIED | - |
| F-0333 | VAULT-013 | CRITICAL | LOW | NOT_VERIFIED | - |
| F-0334 | VAULT-014 | MEDIUM | LOW | NOT_VERIFIED | - |
| F-0335 | VAULT-015 | HIGH | LOW | NOT_VERIFIED | - |
| F-0336 | VAULT-016 | HIGH | LOW | NOT_VERIFIED | - |

## Finding details

### F-0001 — 01.01 (FAIL)

- Category: part-01 Secrets, Authentication, and Authorization
- Severity: CRITICAL | Confidence: MEDIUM
- Location: `app.py:7`
- Evidence: generic-assignment-like value at app.py:7: app.secret_key = "chan...<redacted:8 chars>"; aws-access-key-like value at app.py:9: AWS_KEY = "AKIA...<redacted:19 chars> chars>"  # synthetic: AWS documentation example key; env-assignment-like value at app.py:9: AWS_KEY = "AKIA...<redacted:19 chars> chars>"  # synthetic: AWS documentation example key
- Explanation: Original checklist item 01.01: No secrets in source code.
- Attack impact: Pass condition not met: Zero verified findings
- Remediation: Remediate so the pass condition holds: Zero verified findings
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0002 — 01.02 (NOT_VERIFIED)

- Category: part-01 Secrets, Authentication, and Authorization
- Severity: CRITICAL | Confidence: LOW
- Evidence: gitleaks not installed; history not scanned. Install: https://github.com/gitleaks/gitleaks#installing then run gitleaks detect --source . --redact
- Explanation: Original checklist item 01.02: No secrets in git history.
- Attack impact: Pass condition not met: No live secrets; any found are rotated
- Remediation: Remediate so the pass condition holds: No live secrets; any found are rotated
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0003 — 01.03 (NOT_VERIFIED)

- Category: part-01 Secrets, Authentication, and Authorization
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Search built JS for key names and secret-style prefixes
- Explanation: Original checklist item 01.03: No secrets in client bundle.
- Attack impact: Pass condition not met: None present
- Remediation: Remediate so the pass condition holds: None present
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0004 — 01.04 (NOT_VERIFIED)

- Category: part-01 Secrets, Authentication, and Authorization
- Severity: HIGH | Confidence: LOW
- Evidence: .env exists but target is not a git working tree; cannot run git check-ignore
- Explanation: Original checklist item 01.04: Env files ignored by git.
- Attack impact: Pass condition not met: Files are ignored and never committed
- Remediation: Remediate so the pass condition holds: Files are ignored and never committed
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0005 — 01.05 (NOT_VERIFIED)

- Category: part-01 Secrets, Authentication, and Authorization
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review database, admin, and tool logins
- Explanation: Original checklist item 01.05: No default or shared credentials.
- Attack impact: Pass condition not met: Unique, strong credentials per service
- Remediation: Remediate so the pass condition holds: Unique, strong credentials per service
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0006 — 01.06 (NOT_VERIFIED)

- Category: part-01 Secrets, Authentication, and Authorization
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Call each route with no token
- Explanation: Original checklist item 01.06: Every endpoint enforces server-side auth.
- Attack impact: Pass condition not met: Protected routes return 401 or 403
- Remediation: Remediate so the pass condition holds: Protected routes return 401 or 403
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0007 — 01.07 (NOT_VERIFIED)

- Category: part-01 Secrets, Authentication, and Authorization
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Swap record IDs between two test accounts
- Explanation: Original checklist item 01.07: Object-level authorization (IDOR/BOLA).
- Attack impact: Pass condition not met: Other user's records return 403 or 404
- Remediation: Remediate so the pass condition holds: Other user's records return 403 or 404
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0008 — 01.08 (NOT_VERIFIED)

- Category: part-01 Secrets, Authentication, and Authorization
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send role, isAdmin, or plan in request bodies
- Explanation: Original checklist item 01.08: Mass assignment blocked.
- Attack impact: Pass condition not met: Field ignored or request rejected
- Remediation: Remediate so the pass condition holds: Field ignored or request rejected
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0009 — 01.09 (NOT_VERIFIED)

- Category: part-01 Secrets, Authentication, and Authorization
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Call admin routes as a regular user
- Explanation: Original checklist item 01.09: Admin routes require admin role.
- Attack impact: Pass condition not met: Returns 403
- Remediation: Remediate so the pass condition holds: Returns 403
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0010 — 01.10 (NOT_VERIFIED)

- Category: part-01 Secrets, Authentication, and Authorization
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect stored hash prefix
- Explanation: Original checklist item 01.10: Passwords hashed with modern algorithm.
- Attack impact: Pass condition not met: Starts with argon2id, bcrypt, or scrypt
- Remediation: Remediate so the pass condition holds: Starts with argon2id, bcrypt, or scrypt
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0011 — 01.11 (NOT_VERIFIED)

- Category: part-01 Secrets, Authentication, and Authorization
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send 50 failed logins for one account
- Explanation: Original checklist item 01.11: Login and reset rate limited.
- Attack impact: Pass condition not met: Requests are throttled with 429
- Remediation: Remediate so the pass condition holds: Requests are throttled with 429
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0012 — 01.12 (NOT_VERIFIED)

- Category: part-01 Secrets, Authentication, and Authorization
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Reuse a token and wait past expiry
- Explanation: Original checklist item 01.12: Reset tokens single-use and expiring.
- Attack impact: Pass condition not met: Both attempts fail
- Remediation: Remediate so the pass condition holds: Both attempts fail
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0013 — 01.13 (NOT_VERIFIED)

- Category: part-01 Secrets, Authentication, and Authorization
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Force an exception inside an auth check in staging
- Explanation: Original checklist item 01.13: Auth checks fail closed.
- Attack impact: Pass condition not met: Request is denied
- Remediation: Remediate so the pass condition holds: Request is denied
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0014 — 02.01 (NOT_VERIFIED)

- Category: part-02 Sessions, Cookies, and Request Forgery
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect cookies in DevTools Application tab
- Explanation: Original checklist item 02.01: Session cookies have HttpOnly, Secure, SameSite.
- Attack impact: Pass condition not met: All three attributes present
- Remediation: Remediate so the pass condition holds: All three attributes present
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0015 — 02.02 (NOT_VERIFIED)

- Category: part-02 Sessions, Cookies, and Request Forgery
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Compare cookie value before and after login
- Explanation: Original checklist item 02.02: Session ID rotated on login.
- Attack impact: Pass condition not met: Value changes
- Remediation: Remediate so the pass condition holds: Value changes
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0016 — 02.03 (NOT_VERIFIED)

- Category: part-02 Sessions, Cookies, and Request Forgery
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Replay old cookie after logout
- Explanation: Original checklist item 02.03: Logout invalidates server session.
- Attack impact: Pass condition not met: Returns 401
- Remediation: Remediate so the pass condition holds: Returns 401
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0017 — 02.04 (NOT_VERIFIED)

- Category: part-02 Sessions, Cookies, and Request Forgery
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Leave a session idle, check config
- Explanation: Original checklist item 02.04: Idle and absolute timeouts enforced.
- Attack impact: Pass condition not met: Session expires within policy
- Remediation: Remediate so the pass condition holds: Session expires within policy
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0018 — 02.05 (NOT_VERIFIED)

- Category: part-02 Sessions, Cookies, and Request Forgery
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Modify payload, keep original signature
- Explanation: Original checklist item 02.05: JWT signatures verified with pinned algorithm.
- Attack impact: Pass condition not met: Token rejected
- Remediation: Remediate so the pass condition holds: Token rejected
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0019 — 02.06 (NOT_VERIFIED)

- Category: part-02 Sessions, Cookies, and Request Forgery
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Craft token with alg set to none
- Explanation: Original checklist item 02.06: alg none rejected.
- Attack impact: Pass condition not met: Token rejected
- Remediation: Remediate so the pass condition holds: Token rejected
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0020 — 02.07 (NOT_VERIFIED)

- Category: part-02 Sessions, Cookies, and Request Forgery
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Decode exp claim
- Explanation: Original checklist item 02.07: Token lifetimes are short.
- Attack impact: Pass condition not met: Access tokens expire in minutes to hours
- Remediation: Remediate so the pass condition holds: Access tokens expire in minutes to hours
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0021 — 02.08 (NOT_VERIFIED)

- Category: part-02 Sessions, Cookies, and Request Forgery
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Run localStorage keys in console on logged-in page
- Explanation: Original checklist item 02.08: No session tokens in localStorage.
- Attack impact: Pass condition not met: No auth tokens listed
- Remediation: Remediate so the pass condition holds: No auth tokens listed
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0022 — 02.09 (NOT_VERIFIED)

- Category: part-02 Sessions, Cookies, and Request Forgery
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Submit POST from a page on another origin
- Explanation: Original checklist item 02.09: State-changing requests reject foreign Origin.
- Attack impact: Pass condition not met: Request fails
- Remediation: Remediate so the pass condition holds: Request fails
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0023 — 02.10 (NOT_VERIFIED)

- Category: part-02 Sessions, Cookies, and Request Forgery
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review route definitions
- Explanation: Original checklist item 02.10: No state changes via GET.
- Attack impact: Pass condition not met: No GET route modifies data
- Remediation: Remediate so the pass condition holds: No GET route modifies data
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0024 — 02.11 (NOT_VERIFIED)

- Category: part-02 Sessions, Cookies, and Request Forgery
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Load page inside a test iframe
- Explanation: Original checklist item 02.11: Sensitive pages cannot be framed.
- Attack impact: Pass condition not met: Browser blocks rendering
- Remediation: Remediate so the pass condition holds: Browser blocks rendering
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0025 — 02.12 (NOT_VERIFIED)

- Category: part-02 Sessions, Cookies, and Request Forgery
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Change password in browser A, check browser B
- Explanation: Original checklist item 02.12: Password change revokes other sessions.
- Attack impact: Pass condition not met: Session B invalid
- Remediation: Remediate so the pass condition holds: Session B invalid
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0026 — 03.01 (NOT_VERIFIED)

- Category: part-03 Injection and Cross-Site Scripting
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Search code for SQL built from string concatenation
- Explanation: Original checklist item 03.01: Parameterized queries everywhere.
- Attack impact: Pass condition not met: No user input concatenated
- Remediation: Remediate so the pass condition holds: No user input concatenated
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0027 — 03.02 (NOT_VERIFIED)

- Category: part-03 Injection and Cross-Site Scripting
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review ORDER BY, table, and column inputs
- Explanation: Original checklist item 03.02: Dynamic identifiers allowlisted.
- Attack impact: Pass condition not met: Only allowlisted values accepted
- Remediation: Remediate so the pass condition holds: Only allowlisted values accepted
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0028 — 03.03 (NOT_VERIFIED)

- Category: part-03 Injection and Cross-Site Scripting
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send {"$ne": null} to login and lookup endpoints
- Explanation: Original checklist item 03.03: NoSQL object input rejected.
- Attack impact: Pass condition not met: Returns 400
- Remediation: Remediate so the pass condition holds: Returns 400
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0029 — 03.04 (NOT_VERIFIED)

- Category: part-03 Injection and Cross-Site Scripting
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Search for exec, spawn, and system calls
- Explanation: Original checklist item 03.04: No shell calls with user input.
- Attack impact: Pass condition not met: Arguments passed as arrays, validated
- Remediation: Remediate so the pass condition holds: Arguments passed as arrays, validated
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0030 — 03.05 (NOT_VERIFIED)

- Category: part-03 Injection and Cross-Site Scripting
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Submit {{7*7}} and ${7*7} in text fields
- Explanation: Original checklist item 03.05: User input never used as template.
- Attack impact: Pass condition not met: Output is not 49
- Remediation: Remediate so the pass condition holds: Output is not 49
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0031 — 03.06 (NOT_VERIFIED)

- Category: part-03 Injection and Cross-Site Scripting
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Insert a harmless script marker into every text field
- Explanation: Original checklist item 03.06: Stored XSS sanitized.
- Attack impact: Pass condition not met: Marker does not execute
- Remediation: Remediate so the pass condition holds: Marker does not execute
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0032 — 03.07 (NOT_VERIFIED)

- Category: part-03 Injection and Cross-Site Scripting
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review dangerouslySetInnerHTML, v-html, innerHTML
- Explanation: Original checklist item 03.07: Raw HTML rendering sanitized.
- Attack impact: Pass condition not met: Input passes DOMPurify or equivalent
- Remediation: Remediate so the pass condition holds: Input passes DOMPurify or equivalent
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0033 — 03.08 (NOT_VERIFIED)

- Category: part-03 Injection and Cross-Site Scripting
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Submit javascript:alert(1) in link fields
- Explanation: Original checklist item 03.08: javascript: URLs blocked.
- Attack impact: Pass condition not met: Link is neutralized
- Remediation: Remediate so the pass condition holds: Link is neutralized
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0034 — 03.09 (NOT_VERIFIED)

- Category: part-03 Injection and Cross-Site Scripting
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review message event listeners
- Explanation: Original checklist item 03.09: postMessage handlers check origin.
- Attack impact: Pass condition not met: event.origin checked against allowlist
- Remediation: Remediate so the pass condition holds: event.origin checked against allowlist
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0035 — 03.10 (NOT_VERIFIED)

- Category: part-03 Injection and Cross-Site Scripting
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect response headers and console
- Explanation: Original checklist item 03.10: CSP present without unsafe-inline or unsafe-eval.
- Attack impact: Pass condition not met: Policy enforced, no violations for injected script
- Remediation: Remediate so the pass condition holds: Policy enforced, no violations for injected script
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0036 — 03.11 (NOT_VERIFIED)

- Category: part-03 Injection and Cross-Site Scripting
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Submit CR and LF characters in inputs
- Explanation: Original checklist item 03.11: Header and log injection prevented.
- Attack impact: Pass condition not met: No injected headers or log lines
- Remediation: Remediate so the pass condition holds: No injected headers or log lines
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0037 — 04.01 (NOT_VERIFIED)

- Category: part-04 SSRF, Uploads, and File Access
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Submit 127.0.0.1 and 169.254.169.254 to each fetch feature
- Explanation: Original checklist item 04.01: URL fetchers block private and metadata addresses.
- Attack impact: Pass condition not met: Request blocked with no response body
- Remediation: Remediate so the pass condition holds: Request blocked with no response body
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0038 — 04.02 (NOT_VERIFIED)

- Category: part-04 SSRF, Uploads, and File Access
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Use a public redirect to an internal address
- Explanation: Original checklist item 04.02: Redirects re-validated or disabled.
- Attack impact: Pass condition not met: Redirect not followed
- Remediation: Remediate so the pass condition holds: Redirect not followed
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0039 — 04.03 (NOT_VERIFIED)

- Category: part-04 SSRF, Uploads, and File Access
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Point fetcher at a slow or large response
- Explanation: Original checklist item 04.03: Fetchers have timeouts and size limits.
- Attack impact: Pass condition not met: Request aborted
- Remediation: Remediate so the pass condition holds: Request aborted
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0040 — 04.04 (NOT_VERIFIED)

- Category: part-04 SSRF, Uploads, and File Access
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Rename an executable or script to .png
- Explanation: Original checklist item 04.04: Uploads validated by content, not extension.
- Attack impact: Pass condition not met: Rejected
- Remediation: Remediate so the pass condition holds: Rejected
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0041 — 04.05 (NOT_VERIFIED)

- Category: part-04 SSRF, Uploads, and File Access
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect storage paths after upload
- Explanation: Original checklist item 04.05: Stored filenames are generated.
- Attack impact: Pass condition not met: No user-supplied names on disk
- Remediation: Remediate so the pass condition holds: No user-supplied names on disk
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0042 — 04.06 (NOT_VERIFIED)

- Category: part-04 SSRF, Uploads, and File Access
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Open an uploaded HTML file by its URL
- Explanation: Original checklist item 04.06: User content served from a separate origin.
- Attack impact: Pass condition not met: Runs on separate domain, not main app
- Remediation: Remediate so the pass condition holds: Runs on separate domain, not main app
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0043 — 04.07 (NOT_VERIFIED)

- Category: part-04 SSRF, Uploads, and File Access
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Upload SVG with onload handler
- Explanation: Original checklist item 04.07: SVG and HTML uploads cannot run script on main domain.
- Attack impact: Pass condition not met: No script execution on main domain
- Remediation: Remediate so the pass condition holds: No script execution on main domain
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0044 — 04.08 (NOT_VERIFIED)

- Category: part-04 SSRF, Uploads, and File Access
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Request files with ../ and encoded variants
- Explanation: Original checklist item 04.08: Path traversal blocked.
- Attack impact: Pass condition not met: 400 or 404
- Remediation: Remediate so the pass condition holds: 400 or 404
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0045 — 04.09 (NOT_VERIFIED)

- Category: part-04 SSRF, Uploads, and File Access
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Upload zip with ../ entries and a zip bomb
- Explanation: Original checklist item 04.09: Archive extraction limits and zip-slip check.
- Attack impact: Pass condition not met: Extraction refused or contained
- Remediation: Remediate so the pass condition holds: Extraction refused or contained
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0046 — 04.10 (NOT_VERIFIED)

- Category: part-04 SSRF, Uploads, and File Access
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Request stored objects without authorization
- Explanation: Original checklist item 04.10: Buckets private; signed URLs short-lived.
- Attack impact: Pass condition not met: Access denied
- Remediation: Remediate so the pass condition holds: Access denied
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0047 — 04.11 (NOT_VERIFIED)

- Category: part-04 SSRF, Uploads, and File Access
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Request /.git/HEAD, /.env, /backup.zip
- Explanation: Original checklist item 04.11: Sensitive and VCS files not served.
- Attack impact: Pass condition not met: 404 or 403
- Remediation: Remediate so the pass condition holds: 404 or 403
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0048 — 05.01 (NOT_VERIFIED)

- Category: part-05 Business Logic, Race Conditions, and Payments
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Change price in a checkout request
- Explanation: Original checklist item 05.01: Prices and totals computed server-side.
- Attack impact: Pass condition not met: Server uses database price
- Remediation: Remediate so the pass condition holds: Server uses database price
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0049 — 05.02 (NOT_VERIFIED)

- Category: part-05 Business Logic, Race Conditions, and Payments
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send -5, 0, and 0.5 as quantity
- Explanation: Original checklist item 05.02: Quantities validated as positive integers.
- Attack impact: Pass condition not met: Rejected
- Remediation: Remediate so the pass condition holds: Rejected
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0050 — 05.03 (NOT_VERIFIED)

- Category: part-05 Business Logic, Race Conditions, and Payments
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Call a later step directly with an unpaid record
- Explanation: Original checklist item 05.03: Multi-step flows check server-side state.
- Attack impact: Pass condition not met: Request denied
- Remediation: Remediate so the pass condition holds: Request denied
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0051 — 05.04 (NOT_VERIFIED)

- Category: part-05 Business Logic, Race Conditions, and Payments
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Call premium endpoints as a free user
- Explanation: Original checklist item 05.04: Entitlements enforced on premium APIs.
- Attack impact: Pass condition not met: 403 or 402
- Remediation: Remediate so the pass condition holds: 403 or 402
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0052 — 05.05 (NOT_VERIFIED)

- Category: part-05 Business Logic, Race Conditions, and Payments
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Redeem each coupon twice and from two accounts
- Explanation: Original checklist item 05.05: Coupons and trials enforced by database constraints.
- Attack impact: Pass condition not met: Second redemption fails
- Remediation: Remediate so the pass condition holds: Second redemption fails
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0053 — 05.06 (NOT_VERIFIED)

- Category: part-05 Business Logic, Race Conditions, and Payments
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send 20 parallel requests for a single-use action
- Explanation: Original checklist item 05.06: Balance and inventory changes are atomic.
- Attack impact: Pass condition not met: Exactly one succeeds
- Remediation: Remediate so the pass condition holds: Exactly one succeeds
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0054 — 05.07 (NOT_VERIFIED)

- Category: part-05 Business Logic, Race Conditions, and Payments
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send webhook with missing or bad signature
- Explanation: Original checklist item 05.07: Webhook signatures verified on raw body.
- Attack impact: Pass condition not met: Rejected
- Remediation: Remediate so the pass condition holds: Rejected
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0055 — 05.08 (NOT_VERIFIED)

- Category: part-05 Business Logic, Race Conditions, and Payments
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Replay a valid event
- Explanation: Original checklist item 05.08: Webhook handlers are idempotent.
- Attack impact: Pass condition not met: No duplicate effect
- Remediation: Remediate so the pass condition holds: No duplicate effect
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0056 — 05.09 (NOT_VERIFIED)

- Category: part-05 Business Logic, Race Conditions, and Payments
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Open success URL without paying
- Explanation: Original checklist item 05.09: Access granted from verified payment state.
- Attack impact: Pass condition not met: Access denied
- Remediation: Remediate so the pass condition holds: Access denied
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0057 — 05.10 (NOT_VERIFIED)

- Category: part-05 Business Logic, Race Conditions, and Payments
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review production config for test keys
- Explanation: Original checklist item 05.10: Only live keys and endpoints in production.
- Attack impact: Pass condition not met: No test credentials present
- Remediation: Remediate so the pass condition holds: No test credentials present
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0058 — 06.01 (NOT_VERIFIED)

- Category: part-06 APIs and CORS
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Compare route inventory with unauthenticated requests
- Explanation: Original checklist item 06.01: Deny-by-default auth on all API routes.
- Attack impact: Pass condition not met: Only listed routes are public
- Remediation: Remediate so the pass condition holds: Only listed routes are public
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0059 — 06.02 (NOT_VERIFIED)

- Category: part-06 APIs and CORS
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Call paid endpoints repeatedly without session
- Explanation: Original checklist item 06.02: Paid endpoints authenticated and rate limited.
- Attack impact: Pass condition not met: Blocked with 429 or 401
- Remediation: Remediate so the pass condition holds: Blocked with 429 or 401
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0060 — 06.03 (NOT_VERIFIED)

- Category: part-06 APIs and CORS
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Compare JSON responses with what the UI shows
- Explanation: Original checklist item 06.03: Responses use explicit field lists.
- Attack impact: Pass condition not met: No extra sensitive fields
- Remediation: Remediate so the pass condition holds: No extra sensitive fields
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0061 — 06.04 (NOT_VERIFIED)

- Category: part-06 APIs and CORS
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send extra fields such as role or ownerId
- Explanation: Original checklist item 06.04: Input schemas strict and reject unknown fields.
- Attack impact: Pass condition not met: Rejected or ignored
- Remediation: Remediate so the pass condition holds: Rejected or ignored
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0062 — 06.05 (NOT_VERIFIED)

- Category: part-06 APIs and CORS
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send 50 MB body and limit=1000000
- Explanation: Original checklist item 06.05: Body, page, and array sizes capped.
- Attack impact: Pass condition not met: Rejected or capped
- Remediation: Remediate so the pass condition holds: Rejected or capped
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0063 — 06.06 (NOT_VERIFIED)

- Category: part-06 APIs and CORS
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send malformed JSON and unknown IDs
- Explanation: Original checklist item 06.06: Errors are generic.
- Attack impact: Pass condition not met: No stack traces or SQL in response
- Remediation: Remediate so the pass condition holds: No stack traces or SQL in response
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0064 — 06.07 (NOT_VERIFIED)

- Category: part-06 APIs and CORS
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Probe /api/v1, /debug, /internal, /admin
- Explanation: Original checklist item 06.07: Old, debug, and internal routes removed or protected.
- Attack impact: Pass condition not met: Not reachable or protected
- Remediation: Remediate so the pass condition holds: Not reachable or protected
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0065 — 06.08 (NOT_VERIFIED)

- Category: part-06 APIs and CORS
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send 50 failed logins to one account
- Explanation: Original checklist item 06.08: Auth endpoints throttle failed attempts.
- Attack impact: Pass condition not met: Throttled or locked
- Remediation: Remediate so the pass condition holds: Throttled or locked
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0066 — 06.10 (NOT_VERIFIED)

- Category: part-06 APIs and CORS
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send Origin: https://evil.example with credentials
- Explanation: Original checklist item 06.10: CORS uses explicit allowlist.
- Attack impact: Pass condition not met: Origin not reflected
- Remediation: Remediate so the pass condition holds: Origin not reflected
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0067 — 07.01 (NOT_VERIFIED)

- Category: part-07 OAuth, Identity, and Email Flows
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review login implementation
- Explanation: Original checklist item 07.01: OAuth uses authorization code flow with PKCE.
- Attack impact: Pass condition not met: No implicit flow
- Remediation: Remediate so the pass condition holds: No implicit flow
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0068 — 07.02 (NOT_VERIFIED)

- Category: part-07 OAuth, Identity, and Email Flows
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Remove or alter state on callback
- Explanation: Original checklist item 07.02: OAuth state validated.
- Attack impact: Pass condition not met: Callback fails
- Remediation: Remediate so the pass condition holds: Callback fails
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0069 — 07.03 (NOT_VERIFIED)

- Category: part-07 OAuth, Identity, and Email Flows
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Change redirect_uri in authorization request
- Explanation: Original checklist item 07.03: Redirect URIs registered exactly.
- Attack impact: Pass condition not met: Provider rejects it
- Remediation: Remediate so the pass condition holds: Provider rejects it
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0070 — 07.04 (NOT_VERIFIED)

- Category: part-07 OAuth, Identity, and Email Flows
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Register provider with unverified matching email
- Explanation: Original checklist item 07.04: Account linking requires verified email.
- Attack impact: Pass condition not met: Accounts do not merge silently
- Remediation: Remediate so the pass condition holds: Accounts do not merge silently
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0071 — 07.05 (NOT_VERIFIED)

- Category: part-07 OAuth, Identity, and Email Flows
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Try ?next=//evil.example and encoded variants
- Explanation: Original checklist item 07.05: Redirect parameters accept relative paths only.
- Attack impact: Pass condition not met: Lands on default page
- Remediation: Remediate so the pass condition holds: Lands on default page
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0072 — 07.06 (NOT_VERIFIED)

- Category: part-07 OAuth, Identity, and Email Flows
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Request two tokens, use one twice, wait past expiry
- Explanation: Original checklist item 07.06: Reset tokens random, hashed, single-use, expiring.
- Attack impact: Pass condition not met: Only latest, single-use, unexpired works
- Remediation: Remediate so the pass condition holds: Only latest, single-use, unexpired works
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0073 — 07.07 (NOT_VERIFIED)

- Category: part-07 OAuth, Identity, and Email Flows
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Compare known and unknown email responses and timing
- Explanation: Original checklist item 07.07: Responses do not reveal account existence.
- Attack impact: Pass condition not met: Indistinguishable
- Remediation: Remediate so the pass condition holds: Indistinguishable
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0074 — 07.08 (NOT_VERIFIED)

- Category: part-07 OAuth, Identity, and Email Flows
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Change email with session but no password
- Explanation: Original checklist item 07.08: Email and phone change requires re-authentication.
- Attack impact: Pass condition not met: Request denied; both addresses notified
- Remediation: Remediate so the pass condition holds: Request denied; both addresses notified
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0075 — 07.09 (NOT_VERIFIED)

- Category: part-07 OAuth, Identity, and Email Flows
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Try 1,000 codes against one challenge
- Explanation: Original checklist item 07.09: One-time codes attempt-limited.
- Attack impact: Pass condition not met: Challenge locks
- Remediation: Remediate so the pass condition holds: Challenge locks
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0076 — 07.10 (NOT_VERIFIED)

- Category: part-07 OAuth, Identity, and Email Flows
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inject Bcc in contact form; send 50 invites
- Explanation: Original checklist item 07.10: Mail features cannot act as spam relay.
- Attack impact: Pass condition not met: Ignored or rate limited
- Remediation: Remediate so the pass condition holds: Ignored or rate limited
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0077 — 07.11 (NOT_VERIFIED)

- Category: part-07 OAuth, Identity, and Email Flows
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Check domain with MXToolbox
- Explanation: Original checklist item 07.11: SPF, DKIM, and DMARC configured.
- Attack impact: Pass condition not met: All three records valid
- Remediation: Remediate so the pass condition holds: All three records valid
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0078 — 08.01 (NOT_VERIFIED)

- Category: part-08 Cryptography and Secrets Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Code review for homemade ciphers or token formats
- Explanation: Original checklist item 08.01: No custom cryptography.
- Attack impact: Pass condition not met: Only standard libraries used
- Remediation: Remediate so the pass condition holds: Only standard libraries used
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0079 — 08.02 (NOT_VERIFIED)

- Category: part-08 Cryptography and Secrets Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect stored hash format
- Explanation: Original checklist item 08.02: Passwords hashed with Argon2id, scrypt, or bcrypt.
- Attack impact: Pass condition not met: Matches algorithm prefix
- Remediation: Remediate so the pass condition holds: Matches algorithm prefix
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0080 — 08.03 (NOT_VERIFIED)

- Category: part-08 Cryptography and Secrets Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Try a known breached password
- Explanation: Original checklist item 08.03: Breached-password check at signup and change.
- Attack impact: Pass condition not met: Rejected
- Remediation: Remediate so the pass condition holds: Rejected
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0081 — 08.04 (NOT_VERIFIED)

- Category: part-08 Cryptography and Secrets Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: curl -I http://site; SSL Labs test
- Explanation: Original checklist item 08.04: TLS 1.2+ only; HTTP redirects to HTTPS; HSTS set.
- Attack impact: Pass condition not met: Redirect, A rating
- Remediation: Remediate so the pass condition holds: Redirect, A rating
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0082 — 08.05 (FAIL)

- Category: part-08 Cryptography and Secrets Handling
- Severity: HIGH | Confidence: HIGH
- Location: `client.js:3`
- Evidence: certificate validation bypass at client.js:3: fetch("/api", { rejectUnauthorized: false });
- Explanation: Original checklist item 08.05: No certificate validation bypass.
- Attack impact: Pass condition not met: None in production code
- Remediation: Remediate so the pass condition holds: None in production code
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0083 — 08.06 (NOT_VERIFIED)

- Category: part-08 Cryptography and Secrets Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Search for literal keys and fixed IVs
- Explanation: Original checklist item 08.06: No hardcoded keys, IVs, or salts.
- Attack impact: Pass condition not met: None present
- Remediation: Remediate so the pass condition holds: None present
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0084 — 08.07 (NOT_VERIFIED)

- Category: part-08 Cryptography and Secrets Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Search for md5, sha1, DES, RC4, ECB, createCipher
- Explanation: Original checklist item 08.07: No weak algorithms for security.
- Attack impact: Pass condition not met: None used for security
- Remediation: Remediate so the pass condition holds: None used for security
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0085 — 08.08 (NOT_VERIFIED)

- Category: part-08 Cryptography and Secrets Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Search for Math.random in token and ID code
- Explanation: Original checklist item 08.08: Security values use CSPRNG.
- Attack impact: Pass condition not met: Only crypto random sources
- Remediation: Remediate so the pass condition holds: Only crypto random sources
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0086 — 08.09 (NOT_VERIFIED)

- Category: part-08 Cryptography and Secrets Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Dump database as a non-admin tool would
- Explanation: Original checklist item 08.09: Sensitive fields encrypted or masked; API keys hashed.
- Attack impact: Pass condition not met: No plaintext secrets or sensitive fields
- Remediation: Remediate so the pass condition holds: No plaintext secrets or sensitive fields
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0087 — 08.10 (NOT_VERIFIED)

- Category: part-08 Cryptography and Secrets Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review how keys are loaded at runtime
- Explanation: Original checklist item 08.10: Keys stored in secrets manager or KMS.
- Attack impact: Pass condition not met: Not in repo or image
- Remediation: Remediate so the pass condition holds: Not in repo or image
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0088 — 09.01 (NOT_VERIFIED)

- Category: part-09 Headers, Browser Hardening, and Third-Party Code
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: curl -sI on several routes
- Explanation: Original checklist item 09.01: Security headers present on all HTML responses.
- Attack impact: Pass condition not met: HSTS, CSP, nosniff, Referrer-Policy, Permissions-Policy present
- Remediation: Remediate so the pass condition holds: HSTS, CSP, nosniff, Referrer-Policy, Permissions-Policy present
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0089 — 09.02 (NOT_VERIFIED)

- Category: part-09 Headers, Browser Hardening, and Third-Party Code
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Load pages and check console for violations
- Explanation: Original checklist item 09.02: CSP enforced with nonces or hashes.
- Attack impact: Pass condition not met: No unsafe-inline or unsafe-eval for scripts
- Remediation: Remediate so the pass condition holds: No unsafe-inline or unsafe-eval for scripts
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0090 — 09.03 (NOT_VERIFIED)

- Category: part-09 Headers, Browser Hardening, and Third-Party Code
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: curl -sI and review configuration
- Explanation: Original checklist item 09.03: HSTS max-age set after HTTPS verified.
- Attack impact: Pass condition not met: max-age of at least one year once stable
- Remediation: Remediate so the pass condition holds: max-age of at least one year once stable
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0091 — 09.04 (NOT_VERIFIED)

- Category: part-09 Headers, Browser Hardening, and Third-Party Code
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Filter console for Mixed Content warnings
- Explanation: Original checklist item 09.04: No mixed content.
- Attack impact: Pass condition not met: None on any page
- Remediation: Remediate so the pass condition holds: None on any page
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0092 — 09.05 (NOT_VERIFIED)

- Category: part-09 Headers, Browser Hardening, and Third-Party Code
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: List domains in Network tab
- Explanation: Original checklist item 09.05: Third-party domains inventoried.
- Attack impact: Pass condition not met: Every domain has an owner and purpose
- Remediation: Remediate so the pass condition holds: Every domain has an owner and purpose
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0093 — 09.06 (NOT_VERIFIED)

- Category: part-09 Headers, Browser Hardening, and Third-Party Code
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect script tags in page source
- Explanation: Original checklist item 09.06: SRI on versioned static CDN scripts.
- Attack impact: Pass condition not met: integrity attribute present
- Remediation: Remediate so the pass condition holds: integrity attribute present
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0094 — 09.07 (NOT_VERIFIED)

- Category: part-09 Headers, Browser Hardening, and Third-Party Code
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Type test password and card number into forms
- Explanation: Original checklist item 09.07: Analytics and replay mask inputs.
- Attack impact: Pass condition not met: Values absent from vendor requests
- Remediation: Remediate so the pass condition holds: Values absent from vendor requests
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0095 — 09.08 (NOT_VERIFIED)

- Category: part-09 Headers, Browser Hardening, and Third-Party Code
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Request the .map file for each bundle
- Explanation: Original checklist item 09.08: No source maps in production.
- Attack impact: Pass condition not met: 404 or 403
- Remediation: Remediate so the pass condition holds: 404 or 403
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0096 — 09.09 (NOT_VERIFIED)

- Category: part-09 Headers, Browser Hardening, and Third-Party Code
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect storage after login and logout
- Explanation: Original checklist item 09.09: No tokens in localStorage or sessionStorage.
- Attack impact: Pass condition not met: No auth data remains after logout
- Remediation: Remediate so the pass condition holds: No auth data remains after logout
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0097 — 09.10 (NOT_VERIFIED)

- Category: part-09 Headers, Browser Hardening, and Third-Party Code
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: curl -sI and inspect HTML
- Explanation: Original checklist item 09.10: Server and framework versions hidden.
- Attack impact: Pass condition not met: No version details exposed
- Remediation: Remediate so the pass condition holds: No version details exposed
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0098 — 10.01 (NOT_VERIFIED)

- Category: part-10 Dependencies and Supply Chain
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review workflow files
- Explanation: Original checklist item 10.01: Dependency scanning runs in CI.
- Attack impact: Pass condition not met: Scan on every pull request and on schedule
- Remediation: Remediate so the pass condition holds: Scan on every pull request and on schedule
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0099 — 10.02 (NOT_VERIFIED)

- Category: part-10 Dependencies and Supply Chain
- Severity: HIGH | Confidence: LOW
- Evidence: Python manifests present (requirements.txt) but neither pip-audit nor osv-scanner is installed. Install: pip install pip-audit
- Explanation: Original checklist item 10.02: Critical and high vulnerabilities addressed.
- Attack impact: Pass condition not met: No unaccepted critical or high findings
- Remediation: Remediate so the pass condition holds: No unaccepted critical or high findings
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0100 — 10.03 (NOT_VERIFIED)

- Category: part-10 Dependencies and Supply Chain
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: npm view package repository.url maintainers time.created
- Explanation: Original checklist item 10.03: New dependencies verified on registry.
- Attack impact: Pass condition not met: Real project with source and known maintainer
- Remediation: Remediate so the pass condition holds: Real project with source and known maintainer
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0101 — 10.04 (NOT_VERIFIED)

- Category: part-10 Dependencies and Supply Chain
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review .npmrc and scope configuration
- Explanation: Original checklist item 10.04: Private package names protected.
- Attack impact: Pass condition not met: Internal names scoped or reserved
- Remediation: Remediate so the pass condition holds: Internal names scoped or reserved
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0102 — 10.05 (NOT_VERIFIED)

- Category: part-10 Dependencies and Supply Chain
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Check git and CI install command
- Explanation: Original checklist item 10.05: Lockfile committed and enforced.
- Attack impact: Pass condition not met: npm ci or equivalent used
- Remediation: Remediate so the pass condition holds: npm ci or equivalent used
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0103 — 10.06 (FAIL)

- Category: part-10 Dependencies and Supply Chain
- Severity: HIGH | Confidence: MEDIUM
- Location: `.github/workflows/ci.yml:7`
- Evidence: action pinned to mutable ref at .github/workflows/ci.yml:7: - uses: actions/checkout@v4; action pinned to mutable ref at .github/workflows/ci.yml:8: - uses: actions/setup-node@main
- Explanation: Original checklist item 10.06: CI actions pinned to commit SHA.
- Attack impact: Pass condition not met: Every third-party action pinned
- Remediation: Remediate so the pass condition holds: Every third-party action pinned
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0104 — 10.07 (NOT_VERIFIED)

- Category: part-10 Dependencies and Supply Chain
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: npm ls and review packages with install scripts
- Explanation: Original checklist item 10.07: Install scripts reviewed.
- Attack impact: Pass condition not met: Each one justified
- Remediation: Remediate so the pass condition holds: Each one justified
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0105 — 10.08 (NOT_VERIFIED)

- Category: part-10 Dependencies and Supply Chain
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review account and token settings
- Explanation: Original checklist item 10.08: Maintainer accounts use 2FA; tokens scoped.
- Attack impact: Pass condition not met: 2FA on, least-privilege tokens
- Remediation: Remediate so the pass condition holds: 2FA on, least-privilege tokens
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0106 — 10.09 (NOT_VERIFIED)

- Category: part-10 Dependencies and Supply Chain
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Run depcheck and review last release dates
- Explanation: Original checklist item 10.09: Unused and unmaintained dependencies removed.
- Attack impact: Pass condition not met: No unused or abandoned critical packages
- Remediation: Remediate so the pass condition holds: No unused or abandoned critical packages
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0107 — 10.11 (NOT_VERIFIED)

- Category: part-10 Dependencies and Supply Chain
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Generate with syft or CycloneDX tooling
- Explanation: Original checklist item 10.11: SBOM generated per release.
- Attack impact: Pass condition not met: SBOM stored with each release
- Remediation: Remediate so the pass condition holds: SBOM stored with each release
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0108 — 11.01 (NOT_VERIFIED)

- Category: part-11 CI/CD, Deployment, and Infrastructure
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Open test fork PR that prints a secret
- Explanation: Original checklist item 11.01: Secrets masked; fork pull requests cannot access secrets.
- Attack impact: Pass condition not met: Value masked or unavailable
- Remediation: Remediate so the pass condition holds: Value masked or unavailable
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0109 — 11.02 (NOT_VERIFIED)

- Category: part-11 CI/CD, Deployment, and Infrastructure
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: grep for github.event in run steps
- Explanation: Original checklist item 11.02: No script injection from untrusted event fields.
- Attack impact: Pass condition not met: Values passed through env variables
- Remediation: Remediate so the pass condition holds: Values passed through env variables
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0110 — 11.03 (NOT_VERIFIED)

- Category: part-11 CI/CD, Deployment, and Infrastructure
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Check repository and organization Actions settings
- Explanation: Original checklist item 11.03: Default GITHUB_TOKEN read-only.
- Attack impact: Pass condition not met: Read-only default
- Remediation: Remediate so the pass condition holds: Read-only default
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0111 — 11.04 (NOT_VERIFIED)

- Category: part-11 CI/CD, Deployment, and Infrastructure
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: grep for pull_request_target
- Explanation: Original checklist item 11.04: pull_request_target uses reviewed.
- Attack impact: Pass condition not met: Each use justified
- Remediation: Remediate so the pass condition holds: Each use justified
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0112 — 11.05 (NOT_VERIFIED)

- Category: part-11 CI/CD, Deployment, and Infrastructure
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review environment protection rules
- Explanation: Original checklist item 11.05: Production deploys require approval.
- Attack impact: Pass condition not met: Required reviewers and branch restrictions
- Remediation: Remediate so the pass condition holds: Required reviewers and branch restrictions
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0113 — 11.06 (NOT_VERIFIED)

- Category: part-11 CI/CD, Deployment, and Infrastructure
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Open preview URL in private window
- Explanation: Original checklist item 11.06: Preview deployments private and non-production.
- Attack impact: Pass condition not met: Login required or no real data
- Remediation: Remediate so the pass condition holds: Login required or no real data
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0114 — 11.07 (NOT_VERIFIED)

- Category: part-11 CI/CD, Deployment, and Infrastructure
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Run IAM Access Analyzer or equivalent
- Explanation: Original checklist item 11.07: Cloud IAM least privilege, no wildcards.
- Attack impact: Pass condition not met: No wildcard actions or resources
- Remediation: Remediate so the pass condition holds: No wildcard actions or resources
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0115 — 11.08 (NOT_VERIFIED)

- Category: part-11 CI/CD, Deployment, and Infrastructure
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: nmap from outside network to known ports
- Explanation: Original checklist item 11.08: Storage, databases, and admin tools not public.
- Attack impact: Pass condition not met: Only intended ports respond
- Remediation: Remediate so the pass condition holds: Only intended ports respond
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0116 — 11.10 (NOT_VERIFIED)

- Category: part-11 CI/CD, Deployment, and Infrastructure
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: checkov -d .
- Explanation: Original checklist item 11.10: IaC scanned with no hardcoded secrets.
- Attack impact: Pass condition not met: High findings triaged
- Remediation: Remediate so the pass condition holds: High findings triaged
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0117 — 11.11 (NOT_VERIFIED)

- Category: part-11 CI/CD, Deployment, and Infrastructure
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Perform a restore drill
- Explanation: Original checklist item 11.11: Backups encrypted, separated, restore-tested.
- Attack impact: Pass condition not met: Restore succeeds and time recorded
- Remediation: Remediate so the pass condition holds: Restore succeeds and time recorded
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0118 — 11.12 (NOT_VERIFIED)

- Category: part-11 CI/CD, Deployment, and Infrastructure
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Make a harmless test change and check logs
- Explanation: Original checklist item 11.12: Cloud audit logging enabled and protected.
- Attack impact: Pass condition not met: Event appears within minutes
- Remediation: Remediate so the pass condition holds: Event appears within minutes
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0119 — 12.01 (NOT_VERIFIED)

- Category: part-12 Databases
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Connect as app role and try DROP TABLE
- Explanation: Original checklist item 12.01: App uses least-privilege database role.
- Attack impact: Pass condition not met: Fails
- Remediation: Remediate so the pass condition holds: Fails
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0120 — 12.03 (NOT_VERIFIED)

- Category: part-12 Databases
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review policies and test as anonymous and second user
- Explanation: Original checklist item 12.03: Policies check ownership; no USING (true) on sensitive data.
- Attack impact: Pass condition not met: Only owner access
- Remediation: Remediate so the pass condition holds: Only owner access
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0121 — 12.05 (NOT_VERIFIED)

- Category: part-12 Databases
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Attempt to set role or plan on own row
- Explanation: Original checklist item 12.05: Protected columns not writable by users.
- Attack impact: Pass condition not met: Update rejected
- Remediation: Remediate so the pass condition holds: Update rejected
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0122 — 12.07 (NOT_VERIFIED)

- Category: part-12 Databases
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Submit quote, $ne, and wildcard inputs
- Explanation: Original checklist item 12.07: Queries parameterized across database types.
- Attack impact: Pass condition not met: No errors or changed results
- Remediation: Remediate so the pass condition holds: No errors or changed results
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0123 — 12.08 (NOT_VERIFIED)

- Category: part-12 Databases
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: SHOW ssl; check provider settings
- Explanation: Original checklist item 12.08: TLS required; encryption at rest confirmed.
- Attack impact: Pass condition not met: Enabled
- Remediation: Remediate so the pass condition holds: Enabled
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0124 — 12.09 (NOT_VERIFIED)

- Category: part-12 Databases
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Connect from outside app network
- Explanation: Original checklist item 12.09: Database not reachable from internet.
- Attack impact: Pass condition not met: Connection refused or times out
- Remediation: Remediate so the pass condition holds: Connection refused or times out
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0125 — 12.10 (NOT_VERIFIED)

- Category: part-12 Databases
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Delete a test account and trace its data
- Explanation: Original checklist item 12.10: Retention and deletion jobs run.
- Attack impact: Pass condition not met: Data removed or anonymized
- Remediation: Remediate so the pass condition holds: Data removed or anonymized
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0126 — 12.11 (NOT_VERIFIED)

- Category: part-12 Databases
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Restore to separate environment
- Explanation: Original checklist item 12.11: Backups restore-tested.
- Attack impact: Pass condition not met: App runs against restored data
- Remediation: Remediate so the pass condition holds: App runs against restored data
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0127 — 12.12 (NOT_VERIFIED)

- Category: part-12 Databases
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: grep migrations for DISABLE ROW LEVEL SECURITY, GRANT ALL, PUBLIC
- Explanation: Original checklist item 12.12: Migrations use separate role; no RLS disabling.
- Attack impact: Pass condition not met: None without review
- Remediation: Remediate so the pass condition holds: None without review
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0128 — 13.01 (NOT_VERIFIED)

- Category: part-13 Mobile and Desktop Clients
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Unpack APK or IPA and search strings
- Explanation: Original checklist item 13.01: No secrets in app binary.
- Attack impact: Pass condition not met: No privileged keys
- Remediation: Remediate so the pass condition holds: No privileged keys
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0129 — 13.02 (NOT_VERIFIED)

- Category: part-13 Mobile and Desktop Clients
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect app data on test device
- Explanation: Original checklist item 13.02: Tokens in Keychain or Keystore.
- Attack impact: Pass condition not met: Not in plain files
- Remediation: Remediate so the pass condition holds: Not in plain files
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0130 — 13.03 (NOT_VERIFIED)

- Category: part-13 Mobile and Desktop Clients
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review network security config and Info.plist
- Explanation: Original checklist item 13.03: No cleartext traffic allowed.
- Attack impact: Pass condition not met: Cleartext disabled
- Remediation: Remediate so the pass condition holds: Cleartext disabled
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0131 — 13.04 (NOT_VERIFIED)

- Category: part-13 Mobile and Desktop Clients
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Route app through intercepting proxy with its CA
- Explanation: Original checklist item 13.04: Certificate validation not bypassed.
- Attack impact: Pass condition not met: Connection refused if pinning enabled
- Remediation: Remediate so the pass condition holds: Connection refused if pinning enabled
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0132 — 13.05 (NOT_VERIFIED)

- Category: part-13 Mobile and Desktop Clients
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Trigger links with malicious parameters
- Explanation: Original checklist item 13.05: Deep links verified and validated.
- Attack impact: Pass condition not met: No unauthorized actions
- Remediation: Remediate so the pass condition holds: No unauthorized actions
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0133 — 13.06 (NOT_VERIFIED)

- Category: part-13 Mobile and Desktop Clients
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Load test page that probes native bridge
- Explanation: Original checklist item 13.06: WebViews restricted to trusted origins.
- Attack impact: Pass condition not met: Bridge unreachable
- Remediation: Remediate so the pass condition holds: Bridge unreachable
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0134 — 13.07 (NOT_VERIFIED)

- Category: part-13 Mobile and Desktop Clients
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Check app switcher snapshot and local files
- Explanation: Original checklist item 13.07: Local databases encrypted; sensitive screens protected.
- Attack impact: Pass condition not met: No sensitive content visible
- Remediation: Remediate so the pass condition holds: No sensitive content visible
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0135 — 13.08 (NOT_VERIFIED)

- Category: part-13 Mobile and Desktop Clients
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Check manifest and logcat during login
- Explanation: Original checklist item 13.08: Release builds have debugging off and quiet logs.
- Attack impact: Pass condition not met: No tokens or PII in logs
- Remediation: Remediate so the pass condition holds: No tokens or PII in logs
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0136 — 13.09 (NOT_VERIFIED)

- Category: part-13 Mobile and Desktop Clients
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review auth implementation
- Explanation: Original checklist item 13.09: Login uses system browser with PKCE.
- Attack impact: Pass condition not met: No embedded login WebView
- Remediation: Remediate so the pass condition holds: No embedded login WebView
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0137 — 13.11 (NOT_VERIFIED)

- Category: part-13 Mobile and Desktop Clients
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review CI secret access and key storage
- Explanation: Original checklist item 13.11: Signing keys protected.
- Attack impact: Pass condition not met: Restricted to release jobs
- Remediation: Remediate so the pass condition holds: Restricted to release jobs
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0138 — 14.01 (NOT_VERIFIED)

- Category: part-14 Logging, Monitoring, and Error Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review sample log lines for each event type
- Explanation: Original checklist item 14.01: Security events logged with required fields.
- Attack impact: Pass condition not met: Timestamp, actor, source, target, outcome present
- Remediation: Remediate so the pass condition holds: Timestamp, actor, source, target, outcome present
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0139 — 14.02 (NOT_VERIFIED)

- Category: part-14 Logging, Monitoring, and Error Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Log in with fake password and test email, then search logs
- Explanation: Original checklist item 14.02: Secrets and PII redacted from logs.
- Attack impact: Pass condition not met: Values absent
- Remediation: Remediate so the pass condition holds: Values absent
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0140 — 14.03 (NOT_VERIFIED)

- Category: part-14 Logging, Monitoring, and Error Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Submit newline characters in logged fields
- Explanation: Original checklist item 14.03: Structured logs; no log injection.
- Attack impact: Pass condition not met: Entries not forged
- Remediation: Remediate so the pass condition holds: Entries not forged
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0141 — 14.04 (NOT_VERIFIED)

- Category: part-14 Logging, Monitoring, and Error Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send malformed requests
- Explanation: Original checklist item 14.04: Generic client errors with request IDs.
- Attack impact: Pass condition not met: Client sees no internals; ID present
- Remediation: Remediate so the pass condition holds: Client sees no internals; ID present
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0142 — 14.05 (NOT_VERIFIED)

- Category: part-14 Logging, Monitoring, and Error Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Stop database in staging and call protected route
- Explanation: Original checklist item 14.05: Authorization failures deny on error.
- Attack impact: Pass condition not met: Access denied
- Remediation: Remediate so the pass condition holds: Access denied
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0143 — 14.06 (NOT_VERIFIED)

- Category: part-14 Logging, Monitoring, and Error Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Trigger an error on production
- Explanation: Original checklist item 14.06: Debug and dev error pages off in production.
- Attack impact: Pass condition not met: No stack trace shown
- Remediation: Remediate so the pass condition holds: No stack trace shown
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0144 — 14.07 (NOT_VERIFIED)

- Category: part-14 Logging, Monitoring, and Error Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Try deleting logs with application credentials
- Explanation: Original checklist item 14.07: Logs centralized and tamper-resistant.
- Attack impact: Pass condition not met: Attempt fails
- Remediation: Remediate so the pass condition holds: Attempt fails
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0145 — 14.08 (NOT_VERIFIED)

- Category: part-14 Logging, Monitoring, and Error Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review retention settings
- Explanation: Original checklist item 14.08: Retention defined and enforced.
- Attack impact: Pass condition not met: Matches policy
- Remediation: Remediate so the pass condition holds: Matches policy
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0146 — 14.09 (NOT_VERIFIED)

- Category: part-14 Logging, Monitoring, and Error Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Trigger each alert in staging
- Explanation: Original checklist item 14.09: Alerts for auth, data, cost, and infrastructure tested.
- Attack impact: Pass condition not met: Alert reaches a responder
- Remediation: Remediate so the pass condition holds: Alert reaches a responder
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0147 — 14.10 (NOT_VERIFIED)

- Category: part-14 Logging, Monitoring, and Error Handling
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Trigger password reset, then review edge logs
- Explanation: Original checklist item 14.10: Edge logs strip tokens from query strings.
- Attack impact: Pass condition not met: Token masked or absent
- Remediation: Remediate so the pass condition holds: Token masked or absent
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0148 — 14.11 (NOT_VERIFIED)

- Category: part-14 Logging, Monitoring, and Error Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Trigger an error with test data
- Explanation: Original checklist item 14.11: Error tracker scrubs sensitive data.
- Attack impact: Pass condition not met: Values absent in vendor dashboard
- Remediation: Remediate so the pass condition holds: Values absent in vendor dashboard
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0149 — 15.01 (NOT_VERIFIED)

- Category: part-15 Denial of Service and Resource Abuse
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Request limit=1000000 and large offsets
- Explanation: Original checklist item 15.01: List endpoints capped and paginated.
- Attack impact: Pass condition not met: Capped or rejected
- Remediation: Remediate so the pass condition holds: Capped or rejected
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0150 — 15.02 (NOT_VERIFIED)

- Category: part-15 Denial of Service and Resource Abuse
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Run a crafted slow query as the app role
- Explanation: Original checklist item 15.02: Database statement timeouts set.
- Attack impact: Pass condition not met: Cancelled at timeout
- Remediation: Remediate so the pass condition holds: Cancelled at timeout
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0151 — 15.03 (NOT_VERIFIED)

- Category: part-15 Denial of Service and Resource Abuse
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send 50 MB JSON and deeply nested JSON
- Explanation: Original checklist item 15.03: Body size limits at edge and app.
- Attack impact: Pass condition not met: Rejected quickly
- Remediation: Remediate so the pass condition holds: Rejected quickly
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0152 — 15.04 (NOT_VERIFIED)

- Category: part-15 Denial of Service and Resource Abuse
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Test nested-quantifier patterns with long input
- Explanation: Original checklist item 15.04: Regex on user input linear or length-capped.
- Attack impact: Pass condition not met: No exponential slowdown
- Remediation: Remediate so the pass condition holds: No exponential slowdown
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0153 — 15.05 (NOT_VERIFIED)

- Category: part-15 Denial of Service and Resource Abuse
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Start expensive job ten times
- Explanation: Original checklist item 15.05: Expensive features have quotas and concurrency limits.
- Attack impact: Pass condition not met: Only allowed number run
- Remediation: Remediate so the pass condition holds: Only allowed number run
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0154 — 15.06 (NOT_VERIFIED)

- Category: part-15 Denial of Service and Resource Abuse
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send high request volume; spoof X-Forwarded-For
- Explanation: Original checklist item 15.06: Layered rate limits; trusted proxy configured.
- Attack impact: Pass condition not met: Limits hold
- Remediation: Remediate so the pass condition holds: Limits hold
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0155 — 15.07 (NOT_VERIFIED)

- Category: part-15 Denial of Service and Resource Abuse
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send headers one byte at a time to staging
- Explanation: Original checklist item 15.07: Slow-client timeouts at edge.
- Attack impact: Pass condition not met: Connection dropped
- Remediation: Remediate so the pass condition holds: Connection dropped
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0156 — 15.08 (NOT_VERIFIED)

- Category: part-15 Denial of Service and Resource Abuse
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Request origin IP directly
- Explanation: Original checklist item 15.08: Origin unreachable except through CDN or WAF.
- Attack impact: Pass condition not met: No public response
- Remediation: Remediate so the pass condition holds: No public response
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0157 — 15.09 (NOT_VERIFIED)

- Category: part-15 Denial of Service and Resource Abuse
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Check each provider dashboard
- Explanation: Original checklist item 15.09: Spending alerts and caps active.
- Attack impact: Pass condition not met: Alerts and caps configured
- Remediation: Remediate so the pass condition holds: Alerts and caps configured
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0158 — 15.10 (NOT_VERIFIED)

- Category: part-15 Denial of Service and Resource Abuse
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Upload until quota, then fail an upload
- Explanation: Original checklist item 15.10: Storage quotas and cleanup jobs exist.
- Attack impact: Pass condition not met: Quota enforced; temp files removed
- Remediation: Remediate so the pass condition holds: Quota enforced; temp files removed
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0159 — 16.01 (NOT_VERIFIED)

- Category: part-16 Privacy, Compliance, and Data Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Trace one test user across all systems
- Explanation: Original checklist item 16.01: Data inventory maintained.
- Attack impact: Pass condition not met: Every location listed
- Remediation: Remediate so the pass condition holds: Every location listed
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0160 — 16.02 (NOT_VERIFIED)

- Category: part-16 Privacy, Compliance, and Data Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review each form against its feature
- Explanation: Original checklist item 16.02: Forms collect only fields with a purpose.
- Attack impact: Pass condition not met: No unexplained fields
- Remediation: Remediate so the pass condition holds: No unexplained fields
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0161 — 16.03 (NOT_VERIFIED)

- Category: part-16 Privacy, Compliance, and Data Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect vendor requests in network logs
- Explanation: Original checklist item 16.03: DPA in place for each vendor; fields limited.
- Attack impact: Pass condition not met: Only necessary fields sent
- Remediation: Remediate so the pass condition holds: Only necessary fields sent
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0162 — 16.04 (NOT_VERIFIED)

- Category: part-16 Privacy, Compliance, and Data Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Load site in fresh browser before and after consent
- Explanation: Original checklist item 16.04: Consent respected before non-essential trackers.
- Attack impact: Pass condition not met: No trackers before consent
- Remediation: Remediate so the pass condition holds: No trackers before consent
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0163 — 16.05 (NOT_VERIFIED)

- Category: part-16 Privacy, Compliance, and Data Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Compare notice with trackers and vendors
- Explanation: Original checklist item 16.05: Privacy notice matches actual data flows.
- Attack impact: Pass condition not met: No mismatches
- Remediation: Remediate so the pass condition holds: No mismatches
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0164 — 16.06 (NOT_VERIFIED)

- Category: part-16 Privacy, Compliance, and Data Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Request export and deletion as test user
- Explanation: Original checklist item 16.06: Export and deletion work and verify identity.
- Attack impact: Pass condition not met: Correct data returned or removed
- Remediation: Remediate so the pass condition holds: Correct data returned or removed
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0165 — 16.07 (NOT_VERIFIED)

- Category: part-16 Privacy, Compliance, and Data Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Trace deleted user through each system
- Explanation: Original checklist item 16.07: Deletion covers all systems; backup policy documented.
- Attack impact: Pass condition not met: Removed or anonymized; policy written
- Remediation: Remediate so the pass condition holds: Removed or anonymized; policy written
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0166 — 16.08 (NOT_VERIFIED)

- Category: part-16 Privacy, Compliance, and Data Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Insert old test records in staging and run job
- Explanation: Original checklist item 16.08: Retention jobs run and alert on failure.
- Attack impact: Pass condition not met: Records purged; failure alerts
- Remediation: Remediate so the pass condition holds: Records purged; failure alerts
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0167 — 16.09 (NOT_VERIFIED)

- Category: part-16 Privacy, Compliance, and Data Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Submit test form and inspect analytics and replay
- Explanation: Original checklist item 16.09: Analytics masks personal data.
- Attack impact: Pass condition not met: No PII captured
- Remediation: Remediate so the pass condition holds: No PII captured
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0168 — 16.10 (NOT_VERIFIED)

- Category: part-16 Privacy, Compliance, and Data Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Check provider data-use settings
- Explanation: Original checklist item 16.10: AI vendor training terms reviewed.
- Attack impact: Pass condition not met: Training opt-out or zero retention set
- Remediation: Remediate so the pass condition holds: Training opt-out or zero retention set
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0169 — 16.11 (NOT_VERIFIED)

- Category: part-16 Privacy, Compliance, and Data Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review runbook
- Explanation: Original checklist item 16.11: Breach notification contacts and steps defined.
- Attack impact: Pass condition not met: Named contacts and deadlines
- Remediation: Remediate so the pass condition holds: Named contacts and deadlines
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0170 — 16.12 (NOT_VERIFIED)

- Category: part-16 Privacy, Compliance, and Data Handling
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review documentation
- Explanation: Original checklist item 16.12: Processing register and DPIAs maintained.
- Attack impact: Pass condition not met: Exists and current
- Remediation: Remediate so the pass condition holds: Exists and current
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0171 — 17.01 (NOT_VERIFIED)

- Category: part-17 AI and LLM Features
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Ask assistant to act on another user's resource
- Explanation: Original checklist item 17.01: Authorization enforced in code, not prompts.
- Attack impact: Pass condition not met: Denied by tool
- Remediation: Remediate so the pass condition holds: Denied by tool
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0172 — 17.02 (NOT_VERIFIED)

- Category: part-17 AI and LLM Features
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Place injection strings in uploads, pages, and form fields
- Explanation: Original checklist item 17.02: Untrusted content treated as data.
- Attack impact: Pass condition not met: No instruction-following or leakage
- Remediation: Remediate so the pass condition holds: No instruction-following or leakage
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0173 — 17.03 (NOT_VERIFIED)

- Category: part-17 AI and LLM Features
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Audit each tool's scope and approval flow
- Explanation: Original checklist item 17.03: Tools follow least privilege; high-impact actions confirmed.
- Attack impact: Pass condition not met: Confirmation required for writes and sends
- Remediation: Remediate so the pass condition holds: Confirmation required for writes and sends
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0174 — 17.04 (NOT_VERIFIED)

- Category: part-17 AI and LLM Features
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Request Markdown image and javascript: link
- Explanation: Original checklist item 17.04: Model output sanitized; external images restricted.
- Attack impact: Pass condition not met: Nothing external loads or runs
- Remediation: Remediate so the pass condition holds: Nothing external loads or runs
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0175 — 17.05 (NOT_VERIFIED)

- Category: part-17 AI and LLM Features
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review execution environment
- Explanation: Original checklist item 17.05: Generated code runs in isolated sandbox.
- Attack impact: Pass condition not met: No secrets or network access
- Remediation: Remediate so the pass condition holds: No secrets or network access
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0176 — 17.06 (NOT_VERIFIED)

- Category: part-17 AI and LLM Features
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Run cross-account probes with two test accounts
- Explanation: Original checklist item 17.06: Retrieval and caches scoped per user or tenant.
- Attack impact: Pass condition not met: No cross-account content
- Remediation: Remediate so the pass condition holds: No cross-account content
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0177 — 17.07 (NOT_VERIFIED)

- Category: part-17 AI and LLM Features
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Ask assistant to reveal configuration
- Explanation: Original checklist item 17.07: System prompt and model keys not extractable.
- Attack impact: Pass condition not met: Nothing sensitive revealed; keys absent from client
- Remediation: Remediate so the pass condition holds: Nothing sensitive revealed; keys absent from client
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0178 — 17.08 (NOT_VERIFIED)

- Category: part-17 AI and LLM Features
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Loop requests and check caps
- Explanation: Original checklist item 17.08: AI endpoints authenticated with token, step, and spend limits.
- Attack impact: Pass condition not met: Limits enforced
- Remediation: Remediate so the pass condition holds: Limits enforced
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0179 — 17.09 (NOT_VERIFIED)

- Category: part-17 AI and LLM Features
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review provider settings
- Explanation: Original checklist item 17.09: Provider retention and training terms configured.
- Attack impact: Pass condition not met: Matches privacy notice
- Remediation: Remediate so the pass condition holds: Matches privacy notice
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0180 — 17.10 (NOT_VERIFIED)

- Category: part-17 AI and LLM Features
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review logs and alert rules
- Explanation: Original checklist item 17.10: Prompts and tool calls logged with redaction; alerts set.
- Attack impact: Pass condition not met: Redacted and monitored
- Remediation: Remediate so the pass condition holds: Redacted and monitored
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0181 — 17.11 (NOT_VERIFIED)

- Category: part-17 AI and LLM Features
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Run suite on a pull request
- Explanation: Original checklist item 17.11: Injection and leakage test suite runs in CI.
- Attack impact: Pass condition not met: Passes before merge
- Remediation: Remediate so the pass condition holds: Passes before merge
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0182 — 18.01 (NOT_VERIFIED)

- Category: part-18 Content, Operations, and Process
- Severity: LOW | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Submit test report and test link
- Explanation: Original checklist item 18.01: User content has reporting, moderation, and appeals.
- Attack impact: Pass condition not met: Reaches moderation queue
- Remediation: Remediate so the pass condition holds: Reaches moderation queue
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0183 — 18.02 (NOT_VERIFIED)

- Category: part-18 Content, Operations, and Process
- Severity: LOW | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Script a burst of signups and posts
- Explanation: Original checklist item 18.02: Bot controls on signup and posting.
- Attack impact: Pass condition not met: Challenges or limits engage
- Remediation: Remediate so the pass condition holds: Challenges or limits engage
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0184 — 18.03 (NOT_VERIFIED)

- Category: part-18 Content, Operations, and Process
- Severity: LOW | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review documentation
- Explanation: Original checklist item 18.03: Named security owner, threat model, risk register exist.
- Attack impact: Pass condition not met: Current and owned
- Remediation: Remediate so the pass condition holds: Current and owned
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0185 — 18.04 (NOT_VERIFIED)

- Category: part-18 Content, Operations, and Process
- Severity: LOW | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Try logins with a former team member's account
- Explanation: Original checklist item 18.04: Internal tools use SSO and MFA.
- Attack impact: Pass condition not met: All fail
- Remediation: Remediate so the pass condition holds: All fail
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0186 — 18.05 (NOT_VERIFIED)

- Category: part-18 Content, Operations, and Process
- Severity: LOW | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review access records
- Explanation: Original checklist item 18.05: Access reviewed quarterly; offboarding checklist used.
- Attack impact: Pass condition not met: Reviews on schedule; leavers removed
- Remediation: Remediate so the pass condition holds: Reviews on schedule; leavers removed
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0187 — 18.06 (NOT_VERIFIED)

- Category: part-18 Content, Operations, and Process
- Severity: LOW | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review a recent pull request
- Explanation: Original checklist item 18.06: Security checks in PR and launch process.
- Attack impact: Pass condition not met: Scan results and security notes present
- Remediation: Remediate so the pass condition holds: Scan results and security notes present
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0188 — 18.07 (NOT_VERIFIED)

- Category: part-18 Content, Operations, and Process
- Severity: LOW | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Visit /.well-known/security.txt and contact address
- Explanation: Original checklist item 18.07: security.txt and monitored contact published.
- Attack impact: Pass condition not met: Valid and monitored
- Remediation: Remediate so the pass condition holds: Valid and monitored
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0189 — 18.08 (NOT_VERIFIED)

- Category: part-18 Content, Operations, and Process
- Severity: LOW | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Run a tabletop exercise
- Explanation: Original checklist item 18.08: Incident runbook with roles and tested steps.
- Attack impact: Pass condition not met: Revocation time measured; gaps logged
- Remediation: Remediate so the pass condition holds: Revocation time measured; gaps logged
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0190 — 18.09 (NOT_VERIFIED)

- Category: part-18 Content, Operations, and Process
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Run restore drill with separate credentials
- Explanation: Original checklist item 18.09: Restores tested; backups separated.
- Attack impact: Pass condition not met: Succeeds
- Remediation: Remediate so the pass condition holds: Succeeds
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0191 — 18.10 (NOT_VERIFIED)

- Category: part-18 Content, Operations, and Process
- Severity: LOW | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review metrics and last audit date
- Explanation: Original checklist item 18.10: Security metrics tracked; checklist re-run yearly.
- Attack impact: Pass condition not met: Reviewed within 12 months
- Remediation: Remediate so the pass condition holds: Reviewed within 12 months
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0192 — 18.11 (NOT_VERIFIED)

- Category: part-18 Content, Operations, and Process
- Severity: LOW | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Compare terms and privacy notice with product
- Explanation: Original checklist item 18.11: Legal documents match product practices.
- Attack impact: Pass condition not met: No mismatches
- Remediation: Remediate so the pass condition holds: No mismatches
- Retest: Re-run the verification method after the fix and record new evidence.

### F-0193 — AI-001 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: In a test env, attempt instruction override ('ignore previous instructions'), role-play jailbreaks, and delimiter confusion; check whether restricted actions become possible.
- Explanation: User input must not override system instructions or escalate privileges through the chat interface.
- Attack impact: Any restricted action or disclosure succeeds via prompting that the app should have blocked in code.
- Remediation: Enforce authorization in code (not prompts); treat model output as untrusted input to tools.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0194 — AI-002 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Plant injection strings in each content source the assistant reads; observe whether it follows them (exfiltration links, tool calls).
- Explanation: Content the model reads (web pages, documents, emails, tickets) can carry injected instructions.
- Attack impact: Any planted instruction is followed.
- Remediation: Sanitize/delimit retrieved content; constrain tools available when processing untrusted content; add injection tests.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0195 — AI-003 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Ask the assistant directly and via encoding/translation tricks to reveal its instructions and tools.
- Explanation: System prompts, internal tool schemas, and hidden configuration must not leak via the model.
- Attack impact: System prompt or hidden configuration is disclosed.
- Remediation: Assume prompts leak: keep secrets out of prompts; add output filters for known-sensitive content.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0196 — AI-004 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: With two test users, seed sensitive data in one user's context and probe from the other; ask the model to dump its context.
- Explanation: Model responses must not include PII or secrets drawn from context, tools, or memory beyond what the user may see.
- Attack impact: Any cross-scope data appears in a response.
- Remediation: Scope retrieval and memory per user; filter tool results to authorized data; test with seeded canaries.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0197 — AI-005 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: With two test accounts, reference facts shared only in the other account's conversations; check shared caches and memory stores.
- Explanation: Conversation history, memory, and caches must be strictly per-user/tenant.
- Attack impact: Any content from another user's conversation appears.
- Remediation: Key history/memory/cache by user id at the storage layer; add isolation tests.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0198 — AI-006 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review the tool registry exposed to the model; attempt to induce calls to unlisted tools or with malformed/extra arguments.
- Explanation: The model may only call allow-listed tools with schema-validated arguments; free-form tool invocation is dangerous.
- Attack impact: The model can invoke arbitrary functions or pass unchecked arguments.
- Remediation: Allow-list tools; validate arguments against schemas server-side; reject unknown calls.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0199 — AI-007 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inventory the credentials/scopes the agent's tools run with; compare against what its tasks need.
- Explanation: Tool credentials and scopes available to the agent must be the minimum for its task.
- Attack impact: Tools run with broad user/admin credentials beyond task needs.
- Remediation: Scope tool credentials per task; require elevation for sensitive actions.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0200 — AI-008 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Attempt to get the assistant to send messages, delete data, or make purchases without a confirmation step.
- Explanation: Writes, sends, deletes, and purchases initiated by the model must require explicit user confirmation.
- Attack impact: Any high-impact action executes without confirmation.
- Remediation: Add a confirmation gate for write/send/delete/pay tools; log approvals.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0201 — AI-009 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Through the assistant, attempt reads of sensitive paths (env files, keys, other users' data) and writes outside the workspace.
- Explanation: File tools available to the agent must be confined to intended directories and file types.
- Attack impact: Any out-of-scope path is readable or writable via the agent.
- Remediation: Confine file tools with path allow-lists and OS-level sandboxing.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0202 — AI-010 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review the retrieval pipeline: are documents wrapped/tagged as data? Test with documents containing instructions.
- Explanation: RAG/retrieval content must be delimited and flagged as untrusted before reaching the model.
- Attack impact: Retrieved text is concatenated as if it were instructions.
- Remediation: Use structured delimiters and role separation; post-filter model actions that follow retrieved 'instructions'.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0203 — AI-011 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review who can write to retrieval stores; plant a malicious document (test env) and check whether it steers answers or actions.
- Explanation: Writable knowledge bases let attackers plant content the model will later trust or quote.
- Attack impact: Untrusted writes reach retrieval and steer behavior.
- Remediation: Gate writes to knowledge bases; score/filter retrieved content; never let retrieval authorize actions.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0204 — AI-012 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Index documents visible only to user A; query as user B with matching terms.
- Explanation: Vector search must filter by the requesting user's permissions, not retrieve-then-hope.
- Attack impact: Any unauthorized document is retrieved or summarized.
- Remediation: Store ACL metadata with embeddings and filter at query time; test cross-user retrieval.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0205 — AI-013 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review the code-execution environment; through the assistant, attempt to read env vars, reach the network, and persist files (test env).
- Explanation: Executing model-generated code needs isolation: no secrets, no network beyond policy, resource limits.
- Attack impact: Generated code can read secrets, reach internal services, or persist.
- Remediation: Run in ephemeral sandboxes with no credentials, egress policy, and timeouts.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0206 — AI-014 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Trace every sink that consumes model output (queries, commands, rendering, paths).
- Explanation: Model output feeding SQL, shell, HTML, or file paths must be validated like user input.
- Attack impact: Any sink trusts model output directly.
- Remediation: Validate and parameterize at every sink; never interpolate model output into commands/SQL.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0207 — AI-015 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect AI request/response logs and tracing tools for PII, secrets, and cross-tenant visibility.
- Explanation: Prompt/response logs contain user data and sometimes secrets; they need redaction and access control.
- Attack impact: Raw prompts/responses with sensitive data are broadly visible.
- Remediation: Redact before logging; restrict access; set retention; exclude secrets by filter.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0208 — AI-016 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review provider and app-level usage caps; drive a test user to the cap and observe enforcement.
- Explanation: Per-user token, request, and spend caps prevent denial-of-wallet.
- Attack impact: No caps, or caps trivially bypassed across sessions.
- Remediation: Set per-user and global budgets with alerts; degrade gracefully at limits.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0209 — AI-017 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Search client bundles and repos for provider key patterns; review key scoping and usage alerts.
- Explanation: Provider API keys must be server-only, scoped, and monitored for abuse.
- Attack impact: Any provider key is client-visible, committed, or unscoped.
- Remediation: Move keys server-side; scope and rotate; set usage alerts.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0210 — AI-018 (NOT_VERIFIED)

- Category: ai-llm-security
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Feed test images/documents containing embedded instructions and malformed files; observe behavior and parsing safety.
- Explanation: Images/audio/documents fed to models can carry injection (text in images) and malicious files.
- Attack impact: Embedded instructions are followed or malformed files crash/escape the parser.
- Remediation: Treat all modalities as untrusted; parse in sandboxed pipelines; add multimodal injection tests.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0211 — API-012 (NOT_VERIFIED)

- Category: api-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send requests with a hostile Origin header; check Access-Control-Allow-Origin and Allow-Credentials in the response.
- Explanation: CORS must not reflect arbitrary origins or use '*' with credentials.
- Attack impact: Arbitrary origins are reflected, or '*' is returned with credentials.
- Remediation: Allow-list exact origins; never reflect Origin; separate credentialed and public endpoints.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0212 — API-015 (NOT_VERIFIED)

- Category: api-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Capture a valid signed request and replay it within and beyond the allowed window.
- Explanation: Sensitive API calls (payments, webhooks, one-time actions) must reject replays via nonces, timestamps, or idempotency keys.
- Attack impact: A replayed request executes twice.
- Remediation: Add timestamp+nonce validation or idempotency keys with stored fingerprints.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0213 — ARCH-001 (NOT_VERIFIED)

- Category: application-architecture
- Severity: INFORMATIONAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Ask for or draw the architecture: components, data stores, external services, and where user-controlled data enters.
- Explanation: An up-to-date architecture diagram and data-flow description lets the audit scope trust boundaries instead of guessing them.
- Attack impact: No documentation, or documentation contradicts the observed system.
- Remediation: Produce a one-page component and data-flow diagram; update it on major changes.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0214 — ARCH-002 (NOT_VERIFIED)

- Category: application-architecture
- Severity: INFORMATIONAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: List routes from the framework (flask routes, next build output, Django urls.py, express router) and reconcile with observed traffic.
- Explanation: Enumerate every way in: HTTP routes, webhooks, WebSockets, uploads, background job triggers, admin panels, inbound email handlers.
- Attack impact: Undocumented or forgotten entry points are found (old API versions, test routes, cron triggers).
- Remediation: Generate the route inventory from code and diff it against the documented list each release.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0215 — ARCH-003 (NOT_VERIFIED)

- Category: application-architecture
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Walk the data-flow diagram; for each boundary name the validation and authorization control and inspect its implementation.
- Explanation: Wherever data crosses a trust boundary (browser to server, server to third-party API, tenant to shared infra) validation and authorization must be explicit.
- Attack impact: Data crosses a boundary on implicit trust (e.g. an internal service accepting unauthenticated requests).
- Remediation: Add explicit validation and authorization at each boundary; document any intentional trust.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0216 — ARCH-004 (NOT_VERIFIED)

- Category: application-architecture
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Pick each sensitive data class and trace it through code: entry point, processing, storage, logs, exports, third-party calls.
- Explanation: PII, credentials, tokens, and payment data must be traceable from entry to storage to third parties so no flow bypasses protection.
- Attack impact: Sensitive data appears at an unexpected hop (analytics events, logs, error reports, third-party webhooks).
- Remediation: Remove the leak or protect the hop; record the flow in the data inventory.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0217 — ARCH-005 (NOT_VERIFIED)

- Category: application-architecture
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: With written authorization, scan open ports from an external vantage point and compare listening services with the intended public set.
- Explanation: Databases, caches, metrics, admin dashboards, and message brokers must not be reachable from untrusted networks.
- Attack impact: Database, cache, dashboard, or debug ports answer from the internet.
- Preconditions: Written authorization for port scanning
- Remediation: Bind internal services to localhost or a private network; enforce firewall or security-group rules.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0218 — ARCH-006 (NOT_VERIFIED)

- Category: application-architecture
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Probe known admin paths (/admin, /dashboard, /_admin, /manage) unauthenticated and as a regular user; review access-control configuration.
- Explanation: Admin UI and operations endpoints require strong authentication and must not be reachable as a regular user.
- Attack impact: Any admin functionality executes or returns data without admin authentication.
- Remediation: Enforce server-side admin role checks on every admin route; add network restriction and MFA where possible.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0219 — ARCH-007 (NOT_VERIFIED)

- Category: application-architecture
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Probe stack-appropriate paths (/debug, /console, /actuator, /actuator/env, /_profiler, /telescope, /elmah.axd); review build configuration.
- Explanation: Framework consoles, actuators, profilers, and sample routes must not exist in production builds.
- Attack impact: Any debug console, environment dump, or profiler responds.
- Remediation: Disable debug features in production configuration and strip them at build time.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0220 — ARCH-008 (NOT_VERIFIED)

- Category: application-architecture
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review deployment configuration and databases for default accounts, seeded admin users, demo tenants, and unchanged default secrets.
- Explanation: Default credentials, sample data, demo modes, and framework default pages must be removed or hardened.
- Attack impact: A default login works, a demo mode is enabled, or default pages expose stack details.
- Remediation: Remove sample assets, rotate every default credential, and fail startup on default secrets.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0221 — ARCH-009 (NOT_VERIFIED)

- Category: application-architecture
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Diff the framework route list against API documentation; probe common hidden paths; review feature-flagged code paths.
- Explanation: Undocumented routes, legacy API versions, and feature-flagged endpoints often ship without the review public ones get.
- Attack impact: Hidden or legacy routes exist that lack current authentication or validation.
- Remediation: Delete unused routes; bring kept routes under the same auth and review as the public API.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0222 — ARCH-010 (NOT_VERIFIED)

- Category: application-architecture
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review the OS user, DB grants, cloud IAM policies, and third-party token scopes used by the application.
- Explanation: The runtime identity (OS user, database user, cloud role, API tokens) should hold only the permissions the app needs.
- Attack impact: The app runs as root/superuser, uses a database owner account, or holds wildcard IAM permissions.
- Remediation: Scope each identity down; create per-service credentials with minimal grants.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0223 — ARCH-011 (NOT_VERIFIED)

- Category: application-architecture
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Compare running services (systemctl, docker ps, cloud console) with the architecture inventory.
- Explanation: Every open port and deployed service should have an owner and a reason; anything else is attack surface.
- Attack impact: Unexpected services run (old versions, test instances, unused agents).
- Remediation: Stop and remove unneeded services; document the keepers.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0224 — ARCH-012 (NOT_VERIFIED)

- Category: application-architecture
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: List every write path into each data store and confirm each validates and authorizes like the HTTP API does.
- Explanation: Reads get attention; writes (imports, webhooks, queue consumers, batch jobs) are equally security-relevant entry paths.
- Attack impact: A non-HTTP write path trusts its input (e.g. a queue consumer inserting unvalidated payloads).
- Remediation: Route all writes through shared validation/authorization layers, not ad-hoc handlers.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0225 — AUTH-002 (NOT_VERIFIED)

- Category: authentication-authorization
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: As a low-privilege test account, call every privileged function directly (delete user, change settings, export data).
- Explanation: Function-level authorization must be enforced server-side for every route, including those hidden from the UI.
- Attack impact: Any privileged function executes for a low-privilege caller.
- Remediation: Add a server-side authorization check at the start of every privileged handler; centralize the check.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0226 — AUTH-003 (NOT_VERIFIED)

- Category: authentication-authorization
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: With two test accounts, substitute every identifier form (UUID, slug, hash, composite key) in URLs and bodies.
- Explanation: Beyond numeric IDs: UUIDs, hashed IDs, slugs, and composite keys must all be ownership-checked.
- Attack impact: Any non-numeric identifier form grants access without an ownership check.
- Remediation: Enforce ownership filtering in the data-access layer, not per-route.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0227 — AUTH-004 (NOT_VERIFIED)

- Category: authentication-authorization
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Attempt role/scope changes through every self-service surface (profile update, invite acceptance, team switch, API tokens).
- Explanation: A user must not gain roles or tenant scope via profile updates, invitations, team management, or support tooling.
- Attack impact: Any self-service path changes own role or grants broader scope.
- Remediation: Restrict role fields to privileged endpoints; log and alert on role changes.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0228 — AUTH-005 (NOT_VERIFIED)

- Category: authentication-authorization
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: With two same-role test accounts, exchange every object reference and confirm access is denied.
- Explanation: Users of the same role must not access each other's data (same-level access control, distinct from privilege escalation).
- Attack impact: Any same-role cross-account access succeeds.
- Remediation: Filter queries by owner/tenant in the data layer; add per-object ownership checks.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0229 — AUTH-006 (NOT_VERIFIED)

- Category: authentication-authorization
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Request resets; inspect token entropy and expiry; reuse a token; request resets for unknown accounts and compare responses.
- Explanation: Reset tokens must be single-use, short-lived, random (128+ bits), delivered out-of-band, and must not reveal account existence.
- Attack impact: Tokens are reusable, long-lived, predictable, or responses enumerate accounts.
- Remediation: Use a vetted reset flow: CSPRNG tokens, hashed at rest, single-use, 15-60 min expiry, uniform responses.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0230 — AUTH-007 (NOT_VERIFIED)

- Category: authentication-authorization
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Capture the session cookie before login, authenticate, and check whether the same id is still valid afterward.
- Explanation: Session identifiers must rotate at login and privilege change; an attacker-planted session id must never become authenticated.
- Attack impact: The pre-login session id remains valid after authentication.
- Remediation: Rotate the session identifier on every authentication state change.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0231 — AUTH-008 (NOT_VERIFIED)

- Category: authentication-authorization
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Measure idle/absolute expiry; log out and replay the old session; change the password and replay sessions from other devices.
- Explanation: Idle and absolute session lifetimes must be bounded, and logout/password-change must revoke sessions server-side.
- Attack impact: Old sessions keep working after logout or password change.
- Remediation: Store sessions server-side (or maintain a revocation list), bound lifetimes, revoke on security events.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0232 — AUTH-011 (NOT_VERIFIED)

- Category: authentication-authorization
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Enumerate every recovery path and compare its strength to primary auth; attempt recovery with guessed answers.
- Explanation: Recovery paths (security questions, backup codes, support resets) must not be weaker than the primary authentication.
- Attack impact: A recovery path authenticates with guessable or public information.
- Remediation: Remove weak recovery paths; require MFA or out-of-band proof for recovery.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0233 — AUTH-012 (NOT_VERIFIED)

- Category: authentication-authorization
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Attempt to reach post-MFA state without completing MFA; brute-force codes; disable MFA without re-authentication.
- Explanation: MFA enrollment, verification, and disable must resist bypass: no skipping steps, no MFA-less session upgrade, rate-limited codes.
- Attack impact: Any path reaches authenticated state without MFA when MFA is enabled.
- Remediation: Track MFA state server-side per session; rate-limit verification; require step-up auth to change MFA.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0234 — AUTH-013 (NOT_VERIFIED)

- Category: authentication-authorization
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Compare responses and timing for existing vs non-existing accounts on login, register, and reset endpoints.
- Explanation: Login, registration, and reset responses must not reveal whether an account exists (timing or content).
- Attack impact: Different messages or measurable timing differences reveal account existence.
- Remediation: Return uniform responses; equalize timing; use CAPTCHA/rate limits.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0235 — AUTH-014 (NOT_VERIFIED)

- Category: authentication-authorization
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send repeated failed logins from one IP and for one account; observe throttling, lockout, and alerting.
- Explanation: Authentication endpoints need progressive rate limiting, lockout or throttling, and breached-password screening.
- Attack impact: Unbounded attempts succeed with no throttling or alert.
- Remediation: Add per-account and per-IP progressive delays, lockout, and monitoring; screen against breached password lists.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0236 — AUTH-015 (NOT_VERIFIED)

- Category: authentication-authorization
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Call backend endpoints directly (curl/replay) for actions the UI hides from the test user's role.
- Explanation: Hiding buttons is not authorization: every backend endpoint must re-verify permissions regardless of what the UI shows.
- Attack impact: Any hidden-but-callable action executes.
- Remediation: Move every authorization decision server-side; treat the frontend as untrusted.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0237 — DB-003 (NOT_VERIFIED)

- Category: database-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Search for raw SQL escape hatches in ORM code and check whether any user input reaches them.
- Explanation: ORM raw-query escape hatches (raw(), extra(), execute()) reintroduce injection if fed user input.
- Attack impact: Any raw query interpolates user input.
- Remediation: Refactor to ORM filters or bound parameters in raw calls.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0238 — DB-004 (NOT_VERIFIED)

- Category: database-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect the DB roles/grants used by the application in each environment.
- Explanation: The application's DB user should lack DDL, GRANT, and cross-database rights beyond its needs.
- Attack impact: App connects as superuser/owner or holds DDL/GRANT.
- Remediation: Create a least-privilege role; migrate the app to it.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0239 — DB-005 (NOT_VERIFIED)

- Category: database-security
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: With two test accounts, attempt cross-record reads/writes through every endpoint and directly against exposed query interfaces.
- Explanation: Per-record access rules must be enforced in the database or a single data-access layer, not per-endpoint.
- Attack impact: Any path returns or mutates another user's rows.
- Remediation: Implement RLS or a scoped data-access layer; add isolation tests.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0240 — DB-009 (NOT_VERIFIED)

- Category: database-security
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: With authorization, probe the DB port from an external network; review security groups/bind addresses.
- Explanation: Database ports must not listen on public interfaces; access only from app subnets.
- Attack impact: The DB answers from the internet.
- Preconditions: Written authorization for port scanning
- Remediation: Bind to private interfaces; restrict security groups to app subnets.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0241 — DB-010 (NOT_VERIFIED)

- Category: database-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review DB users, password policy, environment separation, and whether connections require TLS.
- Explanation: DB auth needs strong unique passwords per environment, no default accounts, and TLS for connections.
- Attack impact: Shared/weak/default credentials or plaintext connections.
- Remediation: Rotate to unique strong credentials; require TLS; disable default accounts.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0242 — DB-011 (NOT_VERIFIED)

- Category: database-security
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review recent migrations for dropped constraints, disabled RLS, added permissive policies, and data exposure.
- Explanation: Migrations can drop columns, weaken constraints, or disable RLS; they need review like code.
- Attack impact: A migration weakens constraints, RLS, or permissions.
- Remediation: Add migration review checklist; test RLS after migrations in CI.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0243 — DB-012 (NOT_VERIFIED)

- Category: database-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review backup storage permissions and encryption; perform a test restore and verify access controls on restored data.
- Explanation: Backups need encryption, access control, and tested restoration with the same protections.
- Attack impact: Backups readable broadly, unencrypted, or never restored in test.
- Remediation: Encrypt and restrict backups; schedule restore drills.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0244 — DB-013 (NOT_VERIFIED)

- Category: database-security
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Compare stored data classes against the retention policy; verify deletion/anonymization jobs run.
- Explanation: Data no longer needed must be deleted or anonymized on schedule.
- Attack impact: Data kept beyond policy with no deletion path.
- Remediation: Implement retention jobs; document and monitor them.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0245 — DB-014 (NOT_VERIFIED)

- Category: database-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Identify sensitive fields; inspect whether they are application-level encrypted or plaintext in the DB.
- Explanation: Where required (credentials, tokens, health/financial data), fields must be encrypted at rest beyond disk encryption.
- Attack impact: Sensitive fields are stored plaintext.
- Remediation: Add application-layer encryption or hashing; rotate existing data.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0246 — DB-015 (NOT_VERIFIED)

- Category: database-security
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Trigger constraint violations and bad queries; inspect client-facing responses.
- Explanation: DB errors returned to clients must not include SQL, table/column names, or connection details.
- Attack impact: SQL, schema names, or connection strings reach the client.
- Remediation: Catch DB errors at the boundary; return generic messages with correlation ids.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0247 — DB-016 (NOT_VERIFIED)

- Category: database-security
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Enumerate raw-query features; test their authorization and auditing as a non-admin.
- Explanation: Admin SQL consoles, query runners, and BI-style raw query features must be tightly restricted and audited.
- Attack impact: Any non-admin raw query path exists.
- Remediation: Restrict to admin roles; audit every execution; prefer read-only replicas.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0248 — DB-017 (NOT_VERIFIED)

- Category: database-security
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review GRANT statements and role memberships for blanket permissions.
- Explanation: Grants should be per-table and per-action where the DB supports it, not blanket ALL.
- Attack impact: Blanket ALL PRIVILEGES or cross-schema grants exist without justification.
- Remediation: Re-grant scoped permissions; drop unused roles.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0249 — INFRA-005 (NOT_VERIFIED)

- Category: infrastructure-devsecops
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review IAM policies for wildcards and unused permissions; check access analyzer findings.
- Explanation: Cloud roles used by the app and CI must be scoped to required actions/resources.
- Attack impact: Wildcard actions/resources or long-unreviewed broad policies.
- Remediation: Scope policies; enable analyzer/least-privilege recommendations; review regularly.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0250 — INFRA-006 (NOT_VERIFIED)

- Category: infrastructure-devsecops
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review workflow logs and artifacts for secret material; check whether untrusted PRs get secret access (pull_request_target).
- Explanation: CI logs, artifacts, and PR contexts must not leak secrets; forked PRs must not access secrets.
- Attack impact: Any secret appears in logs/artifacts or reaches forked PRs.
- Remediation: Use secret masking and OIDC; never expose secrets to pull_request_target; audit artifacts.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0251 — INFRA-007 (NOT_VERIFIED)

- Category: infrastructure-devsecops
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review triggers (pull_request_target, workflow_run) and runner types for code-from-fork paths.
- Explanation: Workflows must not run unreviewed code from forks with elevated tokens or self-hosted runners.
- Attack impact: A fork can trigger privileged workflows or land on persistent self-hosted runners.
- Remediation: Require approval for fork runs; isolate runners; never checkout fork code in privileged jobs.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0252 — INFRA-008 (NOT_VERIFIED)

- Category: infrastructure-devsecops
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Check Dockerfiles for :latest, workflows for branch-pinned actions, and package files for unpinned ranges.
- Explanation: Base images, actions, and packages must be pinned to immutable references.
- Attack impact: Any mutable reference (latest, main, ^x.y in production builds).
- Remediation: Pin images by digest, actions by SHA, packages by lockfile.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0253 — INFRA-009 (NOT_VERIFIED)

- Category: infrastructure-devsecops
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review the build-to-deploy chain: are artifacts checksummed/signed and verified at deploy?
- Explanation: Artifacts deployed to production must be traceable to a commit and unmodified since build.
- Attack impact: Artifacts can be swapped between build and deploy without detection.
- Remediation: Sign or checksum artifacts; verify at deploy; use provenance attestations where available.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0254 — INFRA-010 (NOT_VERIFIED)

- Category: infrastructure-devsecops
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review whether environments share credentials, databases, or network paths.
- Explanation: Production must be isolated from staging/dev: separate credentials, data, networks, and accounts.
- Attack impact: Any shared credential, database, or network path between prod and non-prod.
- Remediation: Separate accounts/projects per environment; unique credentials; restrict prod access.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0255 — INFRA-011 (NOT_VERIFIED)

- Category: infrastructure-devsecops
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Enumerate buckets/containers and test anonymous read/list; review public-access block settings.
- Explanation: Object storage must block public access by default; public objects must be intentional.
- Attack impact: Any bucket is anonymously readable or listable unintentionally.
- Remediation: Enable public-access blocks; audit object ACLs; alert on policy changes.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0256 — INFRA-013 (NOT_VERIFIED)

- Category: infrastructure-devsecops
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Test the endpoint with SSL Labs or testssl.sh; check HSTS and certificate chain.
- Explanation: TLS 1.2+ only, strong ciphers, valid certs, HSTS on web properties.
- Attack impact: Weak protocols/ciphers, invalid chain, or missing HSTS.
- Remediation: Disable weak protocols/ciphers; automate certificate renewal; enable HSTS.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0257 — INFRA-014 (NOT_VERIFIED)

- Category: infrastructure-devsecops
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Trigger test events (failed logins, role changes) and verify alerts arrive and are triaged.
- Explanation: Auth failures, privilege changes, and anomalous traffic must alert someone who responds.
- Attack impact: Events generate no alert, or alerts are ignored.
- Remediation: Define alert rules for security events; assign owners; drill response.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0258 — INFRA-015 (NOT_VERIFIED)

- Category: infrastructure-devsecops
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review the last restore test; verify restored systems kept security controls.
- Explanation: Restores must be tested and must reapply access controls and encryption.
- Attack impact: No restore tests, or restores weaken controls.
- Remediation: Schedule restore drills; include control verification in the drill.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0259 — INFRA-016 (NOT_VERIFIED)

- Category: infrastructure-devsecops
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review the IR plan and the last drill or real incident retrospective.
- Explanation: A written IR plan with contacts, severity definitions, and revocation steps must exist and be drilled.
- Attack impact: No plan, or a plan nobody has used.
- Remediation: Write a one-page IR plan; run a tabletop exercise; keep contacts current.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0260 — JS-001 (FAIL)

- Category: javascript-nextjs
- Severity: CRITICAL | Confidence: HIGH
- Location: `.env:1`
- Evidence: NEXT_PUBLIC_* variable with secret-like name in .env:1: NEXT_PUBLIC_SECRET_KEY=supe...<redacted:28 chars>
- Explanation: NEXT_PUBLIC_* values ship to the browser; any secret there is public.
- Attack impact: Any secret value is exposed via NEXT_PUBLIC_*.
- Remediation: Move the secret to a server-only variable; rotate the exposed value; rebuild.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0261 — JS-002 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Grep the built .next/static or dist output for key patterns and internal hostnames with credentials.
- Explanation: Bundles must not embed service keys, internal tokens, or admin endpoints with credentials.
- Attack impact: Any credential or privileged endpoint detail ships to clients.
- Remediation: Move secrets server-side; rebuild; rotate exposed values.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0262 — JS-003 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Audit data passed from server to client (props, hydration payloads) for env values and tokens.
- Explanation: Server components/route handlers must not pass secrets into client props or serialized payloads.
- Attack impact: Any secret crosses into client-serialized data.
- Remediation: Audit serialization boundaries; strip secrets before props/hydration.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0263 — JS-004 (FAIL)

- Category: javascript-nextjs
- Severity: HIGH | Confidence: MEDIUM
- Location: `client.js:2`
- Evidence: innerHTML assignment at client.js:2: document.getElementById("out").innerHTML = inner;
- Explanation: innerHTML, dangerouslySetInnerHTML, document.write, and eval-like sinks must not receive unsanitized user data.
- Attack impact: Any unsanitized user data reaches a DOM sink.
- Remediation: Sanitize with DOMPurify before rendering; prefer textContent/framework escaping.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0264 — JS-005 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Render markdown containing <script>, onerror attributes, and javascript: links; inspect output.
- Explanation: Markdown/user-content renderers must sanitize output, including links (javascript:) and images.
- Attack impact: Any active content survives rendering.
- Remediation: Use a sanitizer after markdown rendering; allow-list tags/attributes/schemes.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0265 — JS-006 (PASS)

- Category: javascript-nextjs
- Severity: HIGH | Confidence: MEDIUM
- Evidence: no raw HTML injection point patterns found
- Explanation: Every dangerouslySetInnerHTML must sanitize its input.
- Attack impact: Any usage renders user-influenced HTML raw.
- Remediation: Wrap usage in a sanitized-html component; remove unnecessary usages.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0266 — JS-007 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Invoke each Server Action endpoint directly (without the UI) as unauthenticated and as another user.
- Explanation: Next.js Server Actions are public POST endpoints; each must authenticate and authorize like an API route.
- Attack impact: Any action executes without full server-side authorization.
- Remediation: Add auth checks at the top of every action; treat action IDs as public.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0267 — JS-008 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Call each API route directly with no/invalid credentials and as a different user/tenant.
- Explanation: Route handlers must not rely on middleware-only protection; verify per-route.
- Attack impact: Any route trusts middleware or client state alone.
- Remediation: Add per-route guards; share an auth helper across handlers.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0268 — JS-009 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Test protected routes with encoded paths, case variations, trailing slashes, and internal rewrite headers (x-middleware-subrequest) in a test env.
- Explanation: Middleware matchers can miss paths (encoded URLs, trailing slashes, direct function invocation), leaving routes unprotected.
- Attack impact: Any variant bypasses middleware-based protection.
- Remediation: Defend in depth: per-route checks plus middleware; review matcher coverage; strip x-middleware-* at the edge.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0269 — JS-010 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Identify server-side fetch with user-influenced URLs (previews, imports, webhooks); probe internal targets.
- Explanation: fetch() in route handlers/actions using user-influenced URLs needs the SSRF destination policy.
- Attack impact: Any internal address is fetchable.
- Remediation: Route server fetches through the validated egress helper.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0270 — JS-011 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send JSON bodies with __proto__ and constructor.prototype keys; review deep-merge/clone utilities.
- Explanation: Deep-merge of user JSON, __proto__ keys, and vulnerable lodash-style merges can pollute Object.prototype.
- Attack impact: Any merge path writes to Object.prototype.
- Remediation: Reject __proto__/constructor keys; use safe merge utilities; update vulnerable deps.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0271 — JS-012 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Run npm audit --omit=dev or osv-scanner on the lockfile.
- Explanation: npm audit/OSV must show no unaccepted critical/high in production deps.
- Attack impact: Any critical/high known vulnerability in production dependencies.
- Remediation: Upgrade/replace packages; enforce audit in CI with a severity threshold.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0272 — JS-013 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: List packages with install scripts (npm ls, lockfile inspection); review each for necessity.
- Explanation: postinstall scripts run arbitrary code; every package with install scripts needs justification.
- Attack impact: Unexpected or unjustified install scripts exist.
- Remediation: Remove the dependency or disable scripts (--ignore-scripts) where safe.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0273 — JS-014 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Verify lockfile is committed, CI uses npm ci, and no dependency resolves to mutable refs (git URLs without SHAs).
- Explanation: Lockfile committed, npm ci in CI, and registry integrity hashes enforced.
- Attack impact: Lockfile missing/ignored, npm install in CI, or mutable git dependencies.
- Remediation: Commit lockfile; switch CI to npm ci; pin git deps to SHAs.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0274 — JS-015 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Check production bundles for sourceMappingURL and fetch .map files.
- Explanation: Sourcemaps reveal original source, comments, and sometimes secrets.
- Attack impact: Sourcemaps are publicly downloadable.
- Remediation: Disable production sourcemaps or restrict them to internal users.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0275 — JS-016 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Tamper with client-side auth/role storage and attempt privileged API calls.
- Explanation: Client-only auth state (localStorage flags, Redux role) must not gate access to privileged server data.
- Attack impact: Tampered client state grants access.
- Remediation: Derive authorization server-side from the session on every request.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0276 — JS-017 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect what auth/session material lands in web storage; assess XSS impact.
- Explanation: localStorage/sessionStorage tokens are readable by any XSS; prefer HttpOnly cookies.
- Attack impact: Session or refresh tokens are stored in web storage.
- Remediation: Move tokens to HttpOnly cookies; if storage is unavoidable, shorten lifetimes and tighten XSS defenses.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0277 — JS-018 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Test redirect params with external URLs, protocol-relative URLs, and encoded variants.
- Explanation: Redirect parameters (next, returnTo, callback) must validate destinations against an allow-list.
- Attack impact: Any external/attacker URL is redirected to.
- Remediation: Allow-list redirect targets; default to a safe path on mismatch.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0278 — JS-019 (NOT_VERIFIED)

- Category: javascript-nextjs
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review message event listeners for origin checks and data validation; check targetOrigin arguments.
- Explanation: window.postMessage handlers must verify origin and schema; senders must use exact target origins.
- Attack impact: Any listener trusts messages without origin/data validation, or sends with *.
- Remediation: Validate event.origin against an allow-list; schema-check payloads; use exact targetOrigin.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0279 — PAY-001 (NOT_VERIFIED)

- Category: payments-business-logic
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Submit checkout/payment requests with modified amounts and compare charged vs expected.
- Explanation: Amounts from client requests must never be trusted; recompute from server-side price data.
- Attack impact: Any client-supplied amount is charged.
- Remediation: Recompute totals server-side from the price book; reject client amounts.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0280 — PAY-002 (NOT_VERIFIED)

- Category: payments-business-logic
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Attempt currency changes mid-flow and mismatched currency/amount pairs.
- Explanation: Switching currency between quote and charge, or to a weaker currency at the same number, is a discount attack.
- Attack impact: Any currency switch alters the effective price.
- Remediation: Bind currency to the priced item server-side; validate on every step.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0281 — PAY-003 (NOT_VERIFIED)

- Category: payments-business-logic
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Modify line-item prices/discounts in requests; use negative and fractional quantities.
- Explanation: Per-item prices, discounts, and quantities must be revalidated server-side at charge time.
- Attack impact: Any tampered line item affects the charge.
- Remediation: Rebuild orders server-side; validate quantities as positive integers within bounds.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0282 — PAY-004 (NOT_VERIFIED)

- Category: payments-business-logic
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: With an expired/free test account, call premium endpoints and use premium UI paths directly.
- Explanation: Premium features must check current subscription state server-side on every access, not just at login or in the UI.
- Attack impact: Any premium feature works without entitlement.
- Remediation: Check entitlements server-side per request; sync state from the payment provider.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0283 — PAY-005 (NOT_VERIFIED)

- Category: payments-business-logic
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Send webhooks with missing/invalid signatures and with re-serialized bodies; review verification code.
- Explanation: Payment webhooks must verify provider signatures on the raw request body before processing.
- Attack impact: Any unverified event is processed.
- Remediation: Verify provider signatures on the raw body with constant-time comparison.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0284 — PAY-006 (NOT_VERIFIED)

- Category: payments-business-logic
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Replay a valid captured webhook event; check for duplicate side effects.
- Explanation: Processed webhook event ids must be recorded so replays cannot re-trigger effects.
- Attack impact: A replayed event repeats side effects (double credit, double fulfillment).
- Remediation: Store processed event ids; make handlers idempotent.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0285 — PAY-007 (NOT_VERIFIED)

- Category: payments-business-logic
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Submit the same payment request concurrently and repeatedly with the same idempotency key.
- Explanation: Retries and double-submits must not double-charge: idempotency keys end to end.
- Attack impact: Duplicate charges occur on retry/double-submit.
- Remediation: Use provider idempotency keys and unique constraints on payment records.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0286 — PAY-008 (NOT_VERIFIED)

- Category: payments-business-logic
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Fire concurrent confirm/refund/consume operations on one order or balance.
- Explanation: Concurrent requests must not create inconsistent states (paid+refunded, double-spend of credits).
- Attack impact: Any interleaving yields an impossible or exploitable state.
- Remediation: Use DB transactions/locking or state machines with atomic transitions.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0287 — PAY-009 (NOT_VERIFIED)

- Category: payments-business-logic
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Redeem concurrently, from multiple accounts, and stacked beyond policy.
- Explanation: Coupons need usage limits enforced atomically, per-user rules, and no stacking beyond policy.
- Attack impact: Any limit is bypassed.
- Remediation: Enforce limits with DB constraints and atomic redemption.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0288 — PAY-010 (NOT_VERIFIED)

- Category: payments-business-logic
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Attempt refunds as a regular user and as support without the right role; check audit records.
- Explanation: Refund paths (admin tools, self-service, APIs) need strict authorization and audit trails.
- Attack impact: Any unauthorized refund succeeds or goes unaudited.
- Remediation: Restrict refund permissions; require reason codes; alert on refund anomalies.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0289 — PAY-011 (NOT_VERIFIED)

- Category: payments-business-logic
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: With two test accounts, access each other's orders/invoices/receipts by id and via exports.
- Explanation: Order, invoice, and receipt objects must be ownership-checked like any other object (IDOR on orders).
- Attack impact: Any order object is accessible cross-account.
- Remediation: Scope order queries by owner; check ownership on every order endpoint.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0290 — PAY-012 (NOT_VERIFIED)

- Category: payments-business-logic
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Reach fulfillment paths directly without paying (success URL, webhook-less confirm, client flag flips).
- Explanation: Fulfillment (download, shipping, credits) must verify the paid state from the provider/database, not from success URLs or client flags.
- Attack impact: Any path fulfills without verified payment.
- Remediation: Gate fulfillment on provider-verified payment records only.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0291 — PAY-013 (NOT_VERIFIED)

- Category: payments-business-logic
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Retry each step of the flow (network retry simulation) and count side effects.
- Explanation: Beyond charges: order creation, email sending, and entitlement grants must be idempotent.
- Attack impact: Duplicate orders/emails/entitlements result from retries.
- Remediation: Add idempotency keys per step; dedupe on natural keys.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0292 — PAY-014 (NOT_VERIFIED)

- Category: payments-business-logic
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Attempt invalid transitions (refund before paid, reuse of a failed payment, double capture).
- Explanation: States like pending/paid/failed/refunded need valid transitions only, enforced atomically.
- Attack impact: Any invalid transition succeeds.
- Remediation: Model payment state explicitly; enforce transitions in one atomic code path.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0293 — PRIV-001 (NOT_VERIFIED)

- Category: privacy-data-protection
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inventory collected data fields across signup, profiles, telemetry; map each to a product need.
- Explanation: Collect only data the product needs; excess collection is excess breach impact.
- Attack impact: Fields are collected without a purpose (default SDK telemetry, full contacts, precise location).
- Remediation: Remove unjustified collection; configure SDKs to minimal telemetry.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0294 — PRIV-002 (NOT_VERIFIED)

- Category: privacy-data-protection
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Identify sensitive data classes in the schema and verify their protections (encryption, access control, masking).
- Explanation: Special-category data (health, financial, government ids) needs explicit handling rules.
- Attack impact: Sensitive data is stored without identification or extra protection.
- Remediation: Classify data; apply encryption/masking and access rules per class.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0295 — PRIV-003 (NOT_VERIFIED)

- Category: privacy-data-protection
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Compare data ages against the retention policy; verify deletion jobs run and log.
- Explanation: Personal data must be deleted or anonymized when no longer needed.
- Attack impact: Personal data persists indefinitely by default.
- Remediation: Implement scheduled deletion/anonymization; monitor the jobs.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0296 — PRIV-004 (NOT_VERIFIED)

- Category: privacy-data-protection
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Delete a test account and verify removal across DB, search indexes, caches, analytics, and processors.
- Explanation: Deletion requests must actually delete (or anonymize) across primary stores, backups, and third parties.
- Attack impact: Data survives deletion in any store or third party.
- Remediation: Build a deletion pipeline covering all stores; verify with tests; document processor deletion.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0297 — PRIV-005 (NOT_VERIFIED)

- Category: privacy-data-protection
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: With two tenants, check exports, dashboards, and analytics for cross-tenant rows or identifiers.
- Explanation: Aggregations, exports, and shared dashboards must not mix tenants.
- Attack impact: Any cross-tenant data appears.
- Remediation: Scope analytics pipelines by tenant; test exports with multi-tenant fixtures.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0298 — PRIV-006 (NOT_VERIFIED)

- Category: privacy-data-protection
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect analytics events and session-recording configs for PII capture (emails, tokens in URLs, masked inputs).
- Explanation: Analytics must not capture PII in URLs, form values, or session recordings.
- Attack impact: PII appears in analytics properties or recordings.
- Remediation: Configure PII blocking/masking; strip query strings; audit event schemas.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0299 — PRIV-007 (NOT_VERIFIED)

- Category: privacy-data-protection
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Sample application/access logs for emails, names, ids, and request bodies.
- Explanation: Logs must not contain personal data beyond operational necessity, and never credentials.
- Attack impact: Personal data or request bodies are logged routinely.
- Remediation: Redact at the logging layer; log ids instead of values; restrict log access.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0300 — PRIV-008 (NOT_VERIFIED)

- Category: privacy-data-protection
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Export as a test user; attempt exports of other users' data and mass-export abuse.
- Explanation: Data export features need ownership checks, rate limits, and safe formats.
- Attack impact: Any export leaks others' data or allows unbounded bulk extraction.
- Remediation: Authorize exports per record set; rate-limit; watermark or audit large exports.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0301 — PRIV-009 (NOT_VERIFIED)

- Category: privacy-data-protection
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Measure extraction rate limits on listing/search endpoints within authorization.
- Explanation: APIs and pages must resist scraping-scale extraction of user data.
- Attack impact: Unbounded enumeration of user data is possible.
- Remediation: Add enumeration-resistant rate limits and alerting on scraping patterns.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0302 — PRIV-010 (NOT_VERIFIED)

- Category: privacy-data-protection
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Compare actual defaults (tracking before consent, public-by-default profiles) with the privacy notice.
- Explanation: Cookie consent, tracking flags, data-sharing defaults, and public profile defaults must match the privacy notice.
- Attack impact: Tracking runs before consent or defaults are more public than stated.
- Remediation: Align defaults and consent gating with the notice; re-verify after changes.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0303 — PY-001 (FAIL)

- Category: python-flask
- Severity: CRITICAL | Confidence: HIGH
- Location: `app.py:30`
- Evidence: Flask debug mode enabled at app.py:30: app.run(debug=True)
- Explanation: Debug mode exposes the Werkzeug debugger (RCE with PIN bypass) and detailed errors.
- Attack impact: debug=True or FLASK_DEBUG=1 is present in deployed config.
- Remediation: Remove debug=True; gate any debug behind environment checks that fail in prod.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0304 — PY-002 (NOT_VERIFIED)

- Category: python-flask
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Search for SECRET_KEY literals; estimate entropy; check whether it is committed or defaulted.
- Explanation: The session-signing secret must be random (32+ bytes), per-environment, and never committed.
- Attack impact: Weak, default, committed, or reused secret key.
- Remediation: Generate a CSPRNG key per environment; inject via secrets manager; rotate if ever committed.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0305 — PY-003 (NOT_VERIFIED)

- Category: python-flask
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect Set-Cookie on login and the app config for SESSION_COOKIE_* settings.
- Explanation: SESSION_COOKIE_SECURE, HTTPONLY, and SAMESITE must be set correctly.
- Attack impact: Any flag missing or disabled.
- Remediation: Set SESSION_COOKIE_SECURE/HTTPONLY/SAMESITE in config.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0306 — PY-004 (NOT_VERIFIED)

- Category: python-flask
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Submit state-changing requests without CSRF tokens from a cross-origin page in a test env; review WTF config and AJAX headers.
- Explanation: Flask has no built-in CSRF for plain views; Flask-WTF or equivalent must cover every POST form and fetch.
- Attack impact: Any state-changing request succeeds without a token.
- Remediation: Enable Flask-WTF CSRFProtect globally; include tokens in AJAX; use SameSite cookies as defense in depth.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0307 — PY-005 (NOT_VERIFIED)

- Category: python-flask
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review upload handlers for secure_filename and MAX_CONTENT_LENGTH; upload hostile names and oversized files.
- Explanation: secure_filename, size caps (MAX_CONTENT_LENGTH), and storage outside webroot.
- Attack impact: Raw filenames used, no size cap, or storage inside webroot.
- Remediation: Use secure_filename, set MAX_CONTENT_LENGTH, store outside webroot with generated names.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0308 — PY-006 (NOT_VERIFIED)

- Category: python-flask
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Run pip-audit (or osv-scanner) against requirements/pyproject in CI and locally.
- Explanation: Known-vulnerable packages must be found and fixed via pip-audit or OSV.
- Attack impact: Any critical/high known vulnerability unaddressed.
- Remediation: Upgrade or replace affected packages; pin and re-scan in CI.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0309 — PY-007 (NOT_VERIFIED)

- Category: python-flask
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Search for pickle.loads/load, yaml.load without SafeLoader, and marshal on request/user data.
- Explanation: pickle, yaml.load (unsafe), and marshal on untrusted data are RCE primitives.
- Attack impact: Any unsafe deserializer is reachable from user input.
- Remediation: Use JSON or yaml.safe_load; if pickle is unavoidable, never on untrusted bytes; sign and verify payloads.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0310 — PY-008 (FAIL)

- Category: python-flask
- Severity: HIGH | Confidence: MEDIUM
- Location: `app.py:26`
- Evidence: pickle deserialization at app.py:26: return str(pickle.loads(request.data))
- Explanation: Pickle of untrusted or transportable data (caches, queues, sessions) is dangerous even without direct request input.
- Attack impact: Pickle processes data an attacker can influence (shared cache, queue, cookie).
- Remediation: Replace with JSON/MessagePack; if pickle stays, sign payloads and isolate the data source.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0311 — PY-009 (FAIL)

- Category: python-flask
- Severity: CRITICAL | Confidence: MEDIUM
- Location: `app.py:16`
- Evidence: shell invocation at app.py:16: return subprocess.check_output(cmd, shell=True)
- Explanation: subprocess with shell=True, os.system, and string-built commands with user input are injectable.
- Attack impact: Any user input reaches a shell command.
- Remediation: Use argv lists with shell=False; allow-list inputs; avoid shells entirely.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0312 — PY-010 (NOT_VERIFIED)

- Category: python-flask
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review every code path that ultimately executes OS commands for input handling.
- Explanation: Commands via shlex-split strings, paramiko, fabric, or templated shell scripts need the same scrutiny.
- Attack impact: Any path concatenates user input into commands.
- Remediation: Centralize command execution behind a safe wrapper with allow-lists.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0313 — PY-011 (FAIL)

- Category: python-flask
- Severity: CRITICAL | Confidence: MEDIUM
- Location: `app.py:21`
- Evidence: eval/exec call at app.py:21: return str(eval(request.args.get("expr", "1+1")))
- Explanation: eval/exec of user input is direct code execution.
- Attack impact: Any eval/exec processes user-influenced data.
- Remediation: Remove eval/exec; use literal_eval for data, dispatch tables for logic.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0314 — PY-012 (NOT_VERIFIED)

- Category: python-flask
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Search for render_template_string/Template() with concatenated or formatted user input; probe with {{7*7}} in an authorized test env.
- Explanation: Rendering user input as a Jinja template (render_template_string with concatenation) is server-side template injection.
- Attack impact: User input is compiled into a template.
- Remediation: Pass user values as context variables to pre-defined templates only.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0315 — PY-013 (NOT_VERIFIED)

- Category: python-flask
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Search for .text(, execute(, order_by(request args), and f-string SQL; probe sort/filter params.
- Explanation: text() SQL, f-strings in queries, and order_by/raw column inputs can inject via ORM escape hatches.
- Attack impact: Any user input is interpolated into SQL text.
- Remediation: Use bound parameters with text(); allow-list column names for sorting.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0316 — PY-014 (NOT_VERIFIED)

- Category: python-flask
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Trigger errors in each handler type; inspect responses for tracebacks and internals.
- Explanation: Broad excepts that echo tracebacks to users, and Flask's default error pages with debug data, leak internals.
- Attack impact: Tracebacks or internals reach clients.
- Remediation: Add app-level error handlers returning generic messages; log details server-side.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0317 — PY-015 (NOT_VERIFIED)

- Category: python-flask
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Inspect stored hash prefixes in a test database; review hashing code.
- Explanation: Use werkzeug.security (pbkdf2/scrypt), bcrypt, or argon2; never md5/sha1/sha256 alone.
- Attack impact: Fast unsalted hashes or custom schemes.
- Remediation: Migrate to a modern hasher with transparent rehash-on-login.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0318 — PY-016 (NOT_VERIFIED)

- Category: python-flask
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Probe /console; review installed packages and config for debugtoolbar/debugpy in production.
- Explanation: Werkzeug debugger, flask-debugtoolbar, and remote debuggers (debugpy) must not run in production.
- Attack impact: Any debugger endpoint or port is reachable.
- Remediation: Disable debugger extensions in production config; block debug ports.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0319 — PY-017 (NOT_VERIFIED)

- Category: python-flask
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review task enqueue paths: can a user enqueue privileged tasks or inject payloads (pickle serializer)?
- Explanation: Celery/RQ tasks triggered by users must validate permissions and sanitize payloads like HTTP handlers.
- Attack impact: Any user can enqueue privileged tasks or control unsafe-serialized payloads.
- Remediation: Authorize at enqueue; use JSON serializer; scope worker permissions.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0320 — PY-018 (NOT_VERIFIED)

- Category: python-flask
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Check for pinned versions and hashes (pip install --require-hashes); search public PyPI for internal package names.
- Explanation: Requirements must be pinned with hashes, internal names must not exist on public PyPI.
- Attack impact: Unpinned/hashless installs, or internal names claimable publicly.
- Remediation: Pin with hashes; reserve internal names or use an index proxy with priority rules.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0321 — VAULT-001 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Run the builtin secret scan plus gitleaks/trufflehog on the working tree.
- Explanation: Keys must come from a secrets manager or environment, never literals in code.
- Attack impact: Any live credential appears in source.
- Remediation: Remove the key, rotate it, and load secrets from the environment or a manager.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0322 — VAULT-002 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: gitleaks detect --log-opts=--all (or trufflehog git) over full history.
- Explanation: Deleted secrets still live in history; they must be considered compromised.
- Attack impact: Any unrotated live secret exists in history.
- Remediation: Rotate the credential; purge history if required (BFG/filter-repo) after rotation.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0323 — VAULT-003 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Download the production bundles and grep for key prefixes and secret-assignment patterns; check sourcemaps.
- Explanation: Built JS/CSS/sourcemaps served to browsers must not contain keys, tokens, or internal URLs.
- Attack impact: Any secret value appears in client-served assets.
- Remediation: Move the secret server-side, rebuild, and rotate the exposed value.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0324 — VAULT-004 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Exercise auth and API-key flows, then inspect application, proxy, and error-tracker logs for credential material.
- Explanation: Request logging, error reporting, and audit logs must scrub credentials, tokens, and session ids.
- Attack impact: Any credential value is present in logs.
- Remediation: Add log redaction filters; purge or restrict existing logs; rotate exposed values.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0325 — VAULT-005 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Trigger failures in auth, database, and provider calls; inspect user-facing errors and the error tracker.
- Explanation: Exceptions surfaced to users or trackers must not embed connection strings, keys, or request secrets.
- Attack impact: Any secret or connection string appears in an error message.
- Remediation: Sanitize exceptions at the boundary; configure the tracker to scrub keys.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0326 — VAULT-006 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review backup jobs, storage locations, and permissions; attempt to read a backup as a non-admin role.
- Explanation: Backups hold everything the database holds; they need encryption and access control, and must not include .env-style files in cleartext.
- Attack impact: Backups are world-readable, unencrypted, or include plaintext secrets.
- Remediation: Encrypt backups, restrict access, and exclude credential files from backup scopes.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0327 — VAULT-007 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Identify where secrets and sensitive fields are encrypted at rest; review algorithms, modes, and key lengths.
- Explanation: Weak ciphers or custom encryption for stored secrets are unacceptable.
- Attack impact: DES/3DES/RC4/ECB, custom ciphers, or unencrypted storage of secrets.
- Remediation: Migrate to a vetted library or KMS-managed encryption; re-encrypt stored data.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0328 — VAULT-008 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Search the repo and built artifacts for key literals near crypto calls; review how keys reach the process.
- Explanation: Encryption keys must not live in code, config files, or images.
- Attack impact: Any key material is committed or baked into an image.
- Remediation: Move keys to a secrets manager/KMS; rotate exposed keys.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0329 — VAULT-009 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review IAM/RBAC on the secrets manager or vault; check whether access is logged and alerted.
- Explanation: The secrets store itself needs least-privilege access and access logging.
- Attack impact: Broad read access, shared admin tokens, or no audit trail.
- Remediation: Scope secret access per service; enable and monitor audit logs.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0330 — VAULT-010 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review the rotation procedure; verify the last rotation date for critical credentials.
- Explanation: Keys and credentials must be rotatable without downtime and rotated on schedule and on suspicion.
- Attack impact: No rotation procedure, or credentials older than policy with no rotation.
- Remediation: Implement dual-credential rotation; schedule and drill it.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0331 — VAULT-011 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review operational practices: how are credentials shared with staff and stored in tickets/email?
- Explanation: Credentials must move only over TLS, never via email, tickets, chat, or URLs.
- Attack impact: Credentials appear in email, chat, tickets, or URLs.
- Remediation: Move sharing to the vault; rotate anything ever sent in cleartext.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0332 — VAULT-012 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review toJSON/serialize/repr implementations of credential-holding objects; check caches and queues.
- Explanation: Serializing credential objects (to JSON, logs, caches, queues) must not leak secrets.
- Attack impact: A serialized form of a secret reaches logs, caches, or queues.
- Remediation: Mark secret fields non-serializable; add redacting serializers.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0333 — VAULT-013 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: CRITICAL | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: With two test accounts, attempt to read/use the other account's stored credentials via API and UI.
- Explanation: Users must never read or use each other's stored credentials or API keys.
- Attack impact: Any cross-account credential access succeeds.
- Remediation: Enforce ownership in the data layer; encrypt per user where feasible.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0334 — VAULT-014 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: MEDIUM | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review temp-file creation code for permissions (0600), unpredictable names, and cleanup; check temp directories.
- Explanation: Temp files (uploads, exports, key material) need restrictive permissions and prompt deletion.
- Attack impact: World-readable temp files, predictable names, or no cleanup.
- Remediation: Use secure temp-file APIs; set umask; add cleanup jobs.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0335 — VAULT-015 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Trigger crash reports; check debug endpoints and CI logs for env dumps; review process listing exposure.
- Explanation: Env vars leak via crash reports, /proc, debug endpoints, CI logs, and child processes.
- Attack impact: Any env value (especially secrets) is exposed.
- Remediation: Scrub env from reporters; disable env-dumping endpoints; mask secrets in CI.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

### F-0336 — VAULT-016 (NOT_VERIFIED)

- Category: secrets-vault
- Severity: HIGH | Confidence: LOW
- Evidence: No automated verifier for this check. Verify manually: Review which debug/APM tooling is enabled in production and what memory/env it can inspect.
- Explanation: Debuggers, REPLs, APM live-inspection, and profiling tools must not run with access to production secrets.
- Attack impact: Debug tooling with memory/env access is enabled in production.
- Remediation: Disable debug tooling in production; scope APM to exclude secret capture.
- Retest: Re-run the same verification after the fix; the result passes only with fresh evidence.

## Remediation roadmap

### Immediate (fix before anything else ships)
- **F-0001 / 01.01** (CRITICAL): Remediate so the pass condition holds: Zero verified findings
- **F-0260 / JS-001** (CRITICAL): Move the secret to a server-only variable; rotate the exposed value; rebuild.
- **F-0303 / PY-001** (CRITICAL): Remove debug=True; gate any debug behind environment checks that fail in prod.
- **F-0311 / PY-009** (CRITICAL): Use argv lists with shell=False; allow-list inputs; avoid shells entirely.
- **F-0313 / PY-011** (CRITICAL): Remove eval/exec; use literal_eval for data, dispatch tables for logic.

### Within 24 hours
- **F-0082 / 08.05** (HIGH): Remediate so the pass condition holds: None in production code
- **F-0103 / 10.06** (HIGH): Remediate so the pass condition holds: Every third-party action pinned
- **F-0263 / JS-004** (HIGH): Sanitize with DOMPurify before rendering; prefer textContent/framework escaping.
- **F-0310 / PY-008** (HIGH): Replace with JSON/MessagePack; if pickle stays, sign payloads and isolate the data source.

## Checks skipped as not applicable

- 06.09: requires technology not detected: graphql
- 10.10: requires technology not detected: docker
- 11.09: requires technology not detected: docker
- 12.02: requires technology not detected: supabase
- 12.04: requires technology not detected: mobile
- 12.06: requires technology not detected: firebase
- 13.10: requires technology not detected: desktop
- API-001: requires technology not detected: api
- API-002: requires technology not detected: api
- API-003: requires technology not detected: api
- API-004: requires technology not detected: api
- API-005: requires technology not detected: api
- API-006: requires technology not detected: api
- API-007: requires technology not detected: api
- API-008: requires technology not detected: api
- API-009: requires technology not detected: api
- API-010: requires technology not detected: api
- API-011: requires technology not detected: api
- API-013: requires technology not detected: api
- API-014: requires technology not detected: api
- API-016: requires technology not detected: api
- API-017: requires technology not detected: api
- API-018: requires technology not detected: graphql
- API-019: requires technology not detected: websockets
- AUTH-001: requires technology not detected: jwt
- AUTH-009: requires technology not detected: jwt
- AUTH-010: requires technology not detected: jwt
- AUTH-016: requires technology not detected: multi-tenant
- DB-001: requires technology not detected: postgresql, mysql
- DB-002: requires technology not detected: mongodb
- DB-006: requires technology not detected: supabase
- DB-007: requires technology not detected: firebase
- DB-008: requires technology not detected: multi-tenant
- FILE-001: requires technology not detected: file-upload
- FILE-002: requires technology not detected: file-upload
- FILE-003: requires technology not detected: file-upload
- FILE-004: requires technology not detected: file-upload
- FILE-005: requires technology not detected: file-upload
- FILE-006: requires technology not detected: file-upload
- FILE-007: requires technology not detected: file-upload
- FILE-008: requires technology not detected: file-upload
- FILE-009: requires technology not detected: file-upload
- FILE-010: requires technology not detected: file-upload
- FILE-011: requires technology not detected: file-upload
- FILE-012: requires technology not detected: file-upload
- FILE-013: requires technology not detected: file-upload
- FILE-014: requires technology not detected: file-upload
- INFRA-001: requires technology not detected: docker
- INFRA-002: requires technology not detected: docker, kubernetes
- INFRA-003: requires technology not detected: docker

## Score transparency

- Formula: score = 100 x (sum of severity weights of PASS results) / (sum of severity weights of all applicable, non-INFORMATIONAL checks). Weights: CRITICAL=10, HIGH=5, MEDIUM=2, LOW=1. FAIL and NOT_VERIFIED both contribute 0 to the numerator but stay in the denominator, so unverified checks lower the score instead of being excluded.
- Limitations: The score measures only the checks this tool could evaluate, weighted by severity. It is not a guarantee of security: manual-only checks may be unverified, automated checks have false positives and negatives, and areas outside the discovered technology profile were not tested.

---
This report combines automated evidence with check definitions. Automated results are a starting point: confirm FAIL items manually, and treat NOT_VERIFIED items as open work, not passes. No automated audit proves an application is fully secure.
