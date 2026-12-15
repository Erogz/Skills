# <img src="assets/icons/lock.svg" width="22" height="22" alt=""> Security Policy

## <sub><img src="assets/icons/shield.svg" width="24" height="24" alt="" align="top"></sub> Supported versions

Only the `main` branch receives fixes. A skill folder copied into an agent
keeps the state of the commit it came from.

| Branch | Supported |
| :--- | :--- |
| `main` | Yes |
| older commits | No |

## <sub><img src="assets/icons/chat.svg" width="24" height="24" alt="" align="top"></sub> Reporting a vulnerability

Please do not open a public issue for a security problem. Use GitHub private
vulnerability reporting instead:

https://github.com/Erogz/Skills/security/advisories/new

Include what you found, where it lives in the repo, how to reproduce it, and
the impact you expect. A small proof of concept helps. Do not include real user
data, live credentials or third party material you are not allowed to share.

## <sub><img src="assets/icons/target.svg" width="24" height="24" alt="" align="top"></sub> Scope

In scope:

- Skill instructions that could leak data, run untrusted code or bypass their own safety limits.
- Scripts under `assets/`, including the icon and font builders.
- The static site: `index.html`, `assets/site.css` and `assets/site.js`.
- Supply chain issues in bundled references, links or scripts.

Out of scope:

- Reports that need a compromised local machine or browser extension.
- Missing server hardening. The site is static, stores no data and has no backend.
- Scanner output without a reproducible path or a concrete impact.

## <sub><img src="assets/icons/scan.svg" width="24" height="24" alt="" align="top"></sub> What to expect

This is a small project maintained by one person. Reports are reviewed as time
allows. A valid report gets a fix and a note in the commit that references the
advisory. Please allow time for a fix before public disclosure.
