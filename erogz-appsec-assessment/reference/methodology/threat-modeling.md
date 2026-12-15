# Threat model and scope

A short threat model before testing. One page is enough. The goal is to point
the tests at the paths that matter, not to produce a document.

## Scope sheet

Fill these in before any request:

- **Targets**: URLs, hosts, app builds, package names, repository paths. Only
  what the user owns or is authorized to test.
- **Out of scope**: third party services, production data, other tenants,
  anything the user excludes.
- **Accounts**: which tester accounts and roles exist, who owns them.
- **Data**: what a successful attacker would want here (session tokens, personal
  data, payment data, admin actions, source code, signing keys).
- **Tier**: 1, 2 or 3 from the authorization gate, with the user's answer quoted.

## STRIDE pass

Walk each main flow (login, signup, payment, data export, admin action, update)
and answer the questions. Write one line per credible path.

| Letter | Threat | Questions |
| :--- | :--- | :--- |
| S | Spoofing | Can someone act as another user or service? Weak auth, stolen token, shared secret in client, unverified webhook |
| T | Tampering | Can data in transit or at rest be changed? Missing signature, client side price, unsigned update, writable config |
| R | Repudiation | Can an action be denied with no trace? Missing audit log for money or permission changes |
| I | Information disclosure | Can anyone read data they should not? IDOR, verbose errors, public bucket, secret in bundle, logs with tokens |
| D | Denial of service | Can one actor exhaust a shared resource? No limits on expensive calls, uploads, regex, large queries |
| E | Elevation of privilege | Can a user reach admin or another role? Missing function check, mass assignment of role, JWT claim trust |

## Trust boundaries

List where data crosses a boundary and what enforces the check there:

- browser to API (CORS is not authorization)
- mobile app to API (the client is attacker controlled)
- service to service (mTLS, tokens, network policy)
- backend to third party (webhook signatures, redirect policy)
- update server to desktop app (code signing)
- build pipeline to production (artifact signing, branch protection)

For each boundary write one sentence: what the boundary trusts and what it
verifies. Gaps between the two become test candidates.

## Output in the report

Keep it to: flows listed, top credible paths per letter, and the three to five
paths that received the most testing. No filler, no full threat catalog.
