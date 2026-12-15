# CVSS v4.0 scoring

Owner: FIRST. Specification version 1.2. Use the official calculator for the
number; this file is the memory aid and the reading guide. Self contained.

## Metric groups

CVSS v4.0 has four groups. Base metrics are intrinsic and always scored. Threat
metrics change over time. Environmental metrics describe the user's context.
Supplemental metrics add insight and do not change the score.

### Base metrics

| Code | Metric | Values |
| :--- | :--- | :--- |
| AV | Attack Vector | N Network, A Adjacent, L Local, P Physical |
| AC | Attack Complexity | L Low, H High |
| AT | Attack Requirements | N None, P Present |
| PR | Privileges Required | N None, L Low, H High |
| UI | User Interaction | N None, P Passive, A Active |
| VC | Vulnerable System Confidentiality | H High, L Low, N None |
| VI | Vulnerable System Integrity | H, L, N |
| VA | Vulnerable System Availability | H, L, N |
| SC | Subsequent System Confidentiality | H, L, N |
| SI | Subsequent System Integrity | H, L, N |
| SA | Subsequent System Availability | H, L, N |

Under v4.0 a denial of service style issue (only availability affected) is not
automatically High. Score what is affected, not what the exploit could do in
theory.

### Threat

| Code | Metric | Values |
| :--- | :--- | :--- |
| E | Exploit Maturity | X Not Defined, U Unproven, P Proof of Concept, A Attacked |

### Environmental and supplemental

Context metrics such as Safety (human impact), Automatable, Recovery, Value
Density, Vulnerability Response Effort and Provider Urgency refine the score
with local context. Leave them at default unless the user provides the context.

## Severity ranges

| Rating | Base score |
| :--- | :--- |
| None | 0.0 |
| Low | 0.1 to 3.9 |
| Medium | 4.0 to 6.9 |
| High | 7.0 to 8.9 |
| Critical | 9.0 to 10.0 |

## Vector string

The vector is a compact record of every chosen value, for example:

`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N`

Write the full vector next to the score. A score without a vector cannot be
checked or reproduced.

## Practical priority overrides

State the reason in one line when the practical priority differs from CVSS:

- Unauthenticated access to other users' data is at least High, whatever the
  score says.
- A flaw that needs an admin account and only affects that same admin is lower
  priority than a Medium score suggests unless it crosses a tenant boundary.
- Compliance relevant data (payment, health, identity documents) raises
  priority one step, even if the base score stays the same.
- Defense in depth gaps (missing hardening headers, absent obfuscation) stay Low
  or Informational.

## Worked example

Password reset token never expires. Remote, low complexity, no privileges, no
user interaction, high confidentiality and integrity on the vulnerable system,
no impact on subsequent systems:

`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:N/SC:N/SI:N/SA:N`, base 8.1,
High. Practical priority High: account takeover with a link that leaks from
email logs.
