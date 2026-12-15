# CWE quick map

Common findings mapped to a weakness identifier and the primary standard
reference. Use this table to fill the CWE and Standard fields. When the exact
CWE is unclear, pick the closest and say the mapping is by analogy.

| Finding | CWE | Primary reference |
| :--- | :--- | :--- |
| SQL injection | CWE-89 | ASVS V1, Top 10 A05 |
| Command injection | CWE-78 | ASVS V1, Top 10 A05 |
| Cross site scripting | CWE-79 | ASVS V1 and V3, Top 10 A05 |
| Server side request forgery | CWE-918 | ASVS V1 and V2, API7, Top 10 A01 |
| Path traversal | CWE-22 | ASVS V5, Top 10 A01 |
| Unrestricted file upload | CWE-434 | ASVS V5, Top 10 A05 |
| Insecure deserialization | CWE-502 | ASVS V1, Top 10 A08 |
| XML external entity | CWE-611 | ASVS V1, Top 10 A05 |
| OS command via template | CWE-94 | ASVS V1, Top 10 A05 |
| Cross site request forgery | CWE-352 | ASVS V3, Top 10 A01 |
| Open redirect | CWE-601 | ASVS V3, Top 10 A01 |
| Clickjacking | CWE-1021 | ASVS V3, Top 10 A02 |
| IDOR on object identifier | CWE-639 | ASVS V8, API1, Top 10 A01 |
| Missing function level authorization | CWE-862 | ASVS V8, API5, Top 10 A01 |
| Privilege escalation through role field | CWE-915 | ASVS V8, API3, Top 10 A01 |
| JWT signature not verified | CWE-347 | ASVS V9, Top 10 A07 |
| Weak password requirements | CWE-521 | ASVS V6, Top 10 A07 |
| Session fixation | CWE-384 | ASVS V7, Top 10 A07 |
| Session cookie without secure attributes | CWE-614 | ASVS V7, Top 10 A07 |
| Hardcoded credentials | CWE-798 | ASVS V13, Top 10 A04 |
| Use of broken hash | CWE-328 | ASVS V11, Top 10 A04 |
| Cleartext transmission | CWE-319 | ASVS V12, Top 10 A04 |
| Missing rate limit on authentication | CWE-307 | ASVS V2 and V6, Top 10 A07 |
| Race condition in business flow | CWE-362 | ASVS V2, Top 10 A06 |
| Error message with sensitive detail | CWE-209 | ASVS V16, Top 10 A10 |
| Fail open on exception | CWE-636 | ASVS V16, Top 10 A10 |
| Missing audit log for privileged action | CWE-778 | ASVS V16, Top 10 A09 |
| Vulnerable dependency | CWE-1395 | ASVS V15, Top 10 A03 |
| Missing integrity check on update | CWE-494 | ASVS V15, Top 10 A08 |
| Cleartext or weakly encrypted local storage | CWE-312 | MASVS-STORAGE, Top 10 A04 |
| Dangerous permissions in mobile app | CWE-250 | MASVS-PLATFORM |
| Debuggable release build | CWE-489 | MASVS-CODE |
| Insecure WebView bridge | CWE-749 | MASVS-PLATFORM |
| Unvalidated deep link | CWE-939 | MASVS-PLATFORM |
| Electron renderer with Node integration | CWE-749 | Desktop playbook |
| Auto update without signature | CWE-494 | Desktop playbook |

## Notes

- Use the CWE from the root cause, not from the symptom. Account takeover is a
  symptom; a password reset token without expiry maps to CWE-640.
- One finding gets one primary CWE. Mention a second only if it adds clarity.
- Do not cite a CWE you cannot match with a one line explanation.
