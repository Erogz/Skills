# Playbook: common checks

Apply to every surface at the tier the user chose. Each line: what to check and
the evidence that proves a finding. A tool report alone is never evidence.

## Authentication

- Login, password reset, email verification, MFA enrollment and recovery.
- Reset token: entropy, single use, expiry, invalidation on password change.
- Account enumeration through messages, status codes or timing.
- Lockout and rate limit on login and reset.
- Default accounts, test accounts in production, shared credentials.
- Evidence: request and response pair, difference between valid and invalid
  inputs, timing sample for enumeration.

## Session and tokens

- Token lifetime, idle and absolute timeout, rotation on privilege change.
- Logout invalidates server side where the design expects it.
- Cookie attributes: HttpOnly, Secure, SameSite, path and domain scope.
- Token storage on client: localStorage versus memory, logs, URLs, referrer.
- JWT or SAML: signature verified, algorithm allow list, exp, nbf, aud, iss.
- Evidence: decoded token, a replay after logout, a token accepted after it
  should be invalid.

## Authorization

- Every object and every action tested with the lowest role and with a second
  account of the same role.
- Object level: swap IDs across accounts and tenants.
- Property level: fields the response exposes per role; fields the request can
  set that the UI hides.
- Function level: method change, admin routes, hidden actions, batch endpoints.
- Default deny: new or unknown role gets nothing.
- Evidence: request from account A returning or changing data owned by B.

## Secrets and configuration

- Hardcoded keys, tokens, private keys, credentials in code, history, build
  output, mobile bundles and CI files.
- Debug modes, stack traces, verbose headers, directory listing, default admin
  paths, sample files.
- Security headers, TLS settings, CORS allow list.
- Evidence: file and line for a secret, with the value redacted to at most a
  short prefix. Response body or header for a config leak.

## Dependencies and supply chain

- Known vulnerable versions, abandoned packages, install scripts, lockfile
  drift, typosquatting, unpinned CI actions.
- Evidence: package, version, advisory or the exact malicious line.

## Error handling, logging, alerting

- Fail open on errors: missing check when a service times out or returns 500.
- Sensitive data in error responses, logs or crash reports.
- Security events recorded without secrets or personal data.
- A path from a logged event to an alert for high severity actions.
- Evidence: response body, log line, or the missing alert path.

## Evidence checklist

Every verified finding records: target, account and role, exact request or
step, response or observed state, timestamp or build, and the check that
proves it. No proof, no finding.
