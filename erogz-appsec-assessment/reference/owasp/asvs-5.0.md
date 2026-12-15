# OWASP ASVS 5.0

Application Security Verification Standard, version 5.0.0, released 30 May 2025.
About 345 verifiable requirements across 17 chapters. Each requirement is
written to be tested pass or fail. This file is self contained; it summarizes
the chapters and levels so a review can map findings without network access.

Source for attribution: <https://asvs.owasp.org/>.

## Levels

Levels are cumulative: L2 includes all L1, L3 includes all L2.

| Level | Share of requirements | When to use |
| :--- | :--- | :--- |
| L1 | about 20% | Minimum baseline, early products, low risk |
| L2 | about 70% | Default target for most applications |
| L3 | 100% | High value systems, defense in depth, regulated data |

State the level at the start of the assessment. If the user has no preference,
use L2.

## Chapters and what each one checks

| Chapter | Topic | Control objective in short | Typical checks |
| :--- | :--- | :--- | :--- |
| V1 | Encoding and Sanitization | Untrusted data must not be interpreted by an interpreter | Parameterized queries, output encoding, safe template use, no dynamic eval |
| V2 | Validation and Business Logic | Input matches business expectations and flows cannot be bypassed | Allow lists, limits on quantities and rates, abuse case controls, sequential flow |
| V3 | Web Frontend Security | Protection from attacks through the browser | CSP, DOM sinks, CSRF, clickjacking, postMessage origin, no secrets in frontend |
| V4 | API and Web Service | Safe configuration of APIs consumed by browsers and services | Schema validation, method and content type checks, GraphQL limits, message integrity |
| V5 | File Handling | Files must not enable denial of service, unauthorized access or storage exhaustion | Extension and content type checks, size limits, storage outside webroot, antivirus where relevant |
| V6 | Authentication | Establish identity and resist impersonation | Password policy, MFA, reset flows, credential stuffing defenses, no default accounts |
| V7 | Session Management | Sessions cannot be obtained, reused or abused by attackers | Cookie attributes, rotation, logout, fixation, idle and absolute timeout |
| V8 | Authorization | Access only to what entitlements permit, least privilege | Object and function level checks, deny by default, tenant isolation, documented rules |
| V9 | Self contained Tokens | Safe use of tokens that carry claims, such as JWT and SAML | Signature verification, algorithm allow list, expiry, audience and issuer checks, revocation |
| V10 | OAuth and OIDC | Safe delegated authorization and federated identity | Redirect URI exact match, PKCE, state and nonce, token audience, scope limits |
| V11 | Cryptography | Sound primitives, key management, fail safe | Approved algorithms, random values, key rotation, no custom crypto, secure key storage |
| V12 | Secure Communication | Protect data in transit between clients and services | TLS versions and ciphers, certificate validation, HSTS, internal service encryption |
| V13 | Configuration | Defaults are safe for internet exposure | Hardening, disabled debug, secret management, no default credentials, headers |
| V14 | Data Protection | Limit unauthorized access to sensitive data on client devices and in bulk | Data classification, encryption at rest, no sensitive data in logs or caches, mass export limits |
| V15 | Secure Coding and Architecture | Clean architecture and coding practices that support security | Trust boundaries, dependency management, build integrity, secure defaults, error handling structure |
| V16 | Security Logging and Error Handling | Security events recorded, errors handled without disclosure | Event coverage, no secrets in logs, alerting path, generic error responses, fail closed paths |
| V17 | WebRTC | Security of real time voice, video and data systems | Signaling authentication, media encryption, TURN and STUN exposure, permission prompts |

Source for chapter text: OWASP ASVS 5.0 repository, `5.0/en`.

## Mapping a finding

Name the chapter, the level it applies to, and a short requirement theme. Example:
"ASVS 5.0 V7 Session Management, L2: session token not rotated on login".

Do not list all 17 chapters in a finding. Pick the one that matches the failed
control. If a requirement is not clearly covered, say the mapping is by analogy.

## Companion documents

- OWASP WSTG v4.2: how to test each control on a running target.
- OWASP Cheat Sheet Series: how to implement a control.
- OWASP API Security Top 10 2023: risk view for APIs, see `api-top10-2023.md`.
- OWASP MASVS: mobile control groups, see `masvs.md`.

Where the ASVS does not cover a surface, use the playbooks in
`../playbooks/`.
