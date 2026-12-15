# Playbook: web

Checks for browser facing web applications. Map findings to ASVS 5.0 chapters
and Top 10:2025. Tier decides whether a check is code only, passive or active.

## Frontend and browser

- XSS: stored, reflected, DOM sinks (`innerHTML`, `eval`, `document.write`),
  dangerous HTML insertion, template escaping.
- CSP: present, no `unsafe-inline` or `unsafe-eval` where avoidable, no
  wildcard script source.
- CSRF on state changing requests: SameSite, token, origin check.
- Clickjacking headers and frame ancestors.
- `postMessage`: origin checked on both sides, no wildcard target origin.
- Open redirect in return URLs and login redirects.
- Sensitive data in localStorage, sessionStorage, URLs, referrer, browser cache.
- Third party scripts: integrity, loaded over HTTPS, no secrets in them.

## Session and cookies

- HttpOnly, Secure, SameSite, prefix, scope.
- Rotation on login and privilege change, fixation on logout.
- Idle and absolute timeout.
- Cookie consent and session interaction, no session in URL.

## Access control

- Forced browsing to admin, internal and hidden routes.
- IDOR in URLs, query parameters, form fields, batch endpoints.
- Horizontal and vertical role checks on the same feature.
- Direct object references in download and export handlers.

## Injection and server side

- SQL, NoSQL, LDAP, template, command, header injection.
- SSRF in URL inputs, webhooks, image or document importers, previews.
- Path traversal in file paths, downloads, archives.
- File upload: type, size, storage location, served content type, active
  content, virus scanning where relevant.
- Unsafe deserialization, XML external entities where XML is parsed.
- Server side includes and expression languages.

## Business logic

- Price, quantity, currency, coupon and discount tampering.
- Step skipping in multi step flows, replay of a completed step.
- Race conditions on coupons, balance, inventory, invite links.
- Enumeration of reset tokens, invite codes, order numbers.
- Limits on bulk actions and exports.

## Headers and transport

- HSTS, X-Content-Type-Options, Referrer-Policy, Permissions-Policy.
- CSP, frame ancestors.
- TLS version and ciphers.
- Error pages without stack traces, framework or database details.

## Evidence to collect

Request and response pair, account and role, URL, relevant line of code if
available. A browser screenshot alone never proves a server side failure.
