# Report template and rules

## Finding template

```markdown
### F3. Password reset token never expires

- **Severity**: High, CVSS v4.0 8.1 `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N`
- **CWE**: CWE-640
- **Standard**: ASVS 5.0 V6, L2; OWASP Top 10:2025 A07
- **Where**: `POST /api/auth/reset/confirm`, `src/auth/reset.ts:42`
- **Accounts**: two tester accounts on the staging build
- **Steps**: request reset, wait 24 hours, submit the old token, observe 200
- **Evidence**: request and response pair, token expiry column
- **Impact**: anyone holding an old reset link takes over the account.
- **Fix**: store an expiry timestamp, reject tokens older than 30 minutes,
  invalidate on use and on password change.
- **Retest**: confirm an expired token returns 400 and a used token fails.
```

Keep the vector string and the practical priority together. If the score does
not reflect the real risk in this context, say why in one line.

## Severity and release advice

| Highest open finding | Advice |
| :--- | :--- |
| Critical or High | Do not release until fixed and retested |
| Medium | Release only with a dated fix plan and a named owner |
| Low and Informational | Release, carry in the backlog |

Practical priority can differ from CVSS in specific cases. See the override list
in `../scoring/cvss-4.0.md` and state the reason in one line.

## Report skeleton

```markdown
## Authorization and scope
Owner or written permission, tier chosen, dates, environment, targets.

## Executive summary
Three to five sentences. Counts by severity. Release advice.

## Surfaces detected
Surface, signal, and why it applies.

## Threat model summary
Main flows, trust boundaries, STRIDE notes, paths worth testing.

## Findings
Table sorted by severity, then detail sections using the template above.

## Fix order
Quick wins first, structural fixes after, with expected effort.

## Tested
Checks completed, with method and tier used.

## Not tested
Check, reason, and what coverage gap it leaves.

## Retest plan
Finding list and the check that closes each one.

## Limit of this assessment
A point in time sample. Not a certification, not a penetration test, not a
guarantee that no other issue exists.
```

## Rules for the table and the merge

- Sort by CVSS v4.0 base score, highest first. Ties go to the wider exposure.
- One root cause, one finding. Two URLs from the same missing check are one row
  with both locations.
- Drop every tool result that has no reproduced path. Mention tool coverage in
  "Tested", not in "Findings".
- No finding without a standard mapping. If no chapter fits, pick the closest
  CWE and say the mapping is by analogy.
- Never write "secure", "certified" or "compliant". The report states what was
  tested and what was not.
