# OWASP MASVS and MASTG

Mobile Application Security Verification Standard. Control groups for mobile
clients (Android, iOS and hybrids such as React Native, Flutter and Capacitor).
This file is self contained; it summarizes the groups and the test focus.

Source for attribution: <https://mas.owasp.org/MASVS/>.

## Control groups

| Group | Scope | What to test |
| :--- | :--- | :--- |
| MASVS-STORAGE | Sensitive data at rest on the device | Tokens and personal data in shared storage, logs, backups, keyboard cache, screenshots of sensitive screens, clipboard |
| MASVS-CRYPTO | Cryptography and key management | Hardcoded keys, weak modes, custom crypto, key storage in Android Keystore or iOS keychain |
| MASVS-AUTH | Authentication and authorization on the device | Biometric prompts bound to a server action, token storage, re authentication for sensitive operations |
| MASVS-NETWORK | Communication with remote endpoints | Cleartext traffic, certificate validation, trust manager overrides, pinning where the threat model needs it |
| MASVS-PLATFORM | Interaction with the OS and other apps | Exported components, intents and URL schemes, deep link validation, WebView settings, dangerous permissions |
| MASVS-CODE | Data processing and staying up to date | Debuggable and backup flags in release, target platform level, platform security flags, memory and file hygiene |
| MASVS-RESILIENCE | Reverse engineering and tampering resistance | Root or jailbreak detection, obfuscation, anti debugging, integrity checks |
| MASVS-PRIVACY | Privacy controls | Data collection, tracking SDKs, permissions beyond the feature, third party sharing |

## Levels

MASVS uses two verification levels: L1 (standard security) and L2 (defense in
depth, includes resilience). MASVS-RESILIENCE belongs to L2. Report resilience
gaps as defense in depth, not as a release blocker on their own.

## Companion guide

The OWASP Mobile Application Security Testing Guide (MASTG) holds the concrete
tests, and MASWE lists mobile weaknesses. Tests in the playbook
(`../playbooks/mobile.md`) are grouped to match the MASVS groups above.

## What not to report as a mobile finding

- Missing obfuscation alone, without a stated threat model.
- Root detection missing on an app with no sensitive local data.
- Simulator or emulator detection as a standalone issue.
