# Playbook: mobile

Checks for Android, iOS and hybrid apps. Group tests by the MASVS control
groups in `../owasp/masvs.md`. Most checks need the app build and a test device
or emulator. At Tier 1 work from source and config files only.

## Storage (MASVS-STORAGE)

- Tokens, cookies, personal data in shared storage, external storage, world
  readable files.
- Logs, crash reports, keyboard cache, clipboard, screenshots of sensitive
  screens, task switcher previews.
- Backups: Android `allowBackup`, iOS backup exclusion attributes.
- Evidence: file path and value (redacted), or config line.

## Crypto (MASVS-CRYPTO)

- Hardcoded keys, static IVs, ECB mode, weak hashes for passwords, custom
  crypto.
- Key storage in Android Keystore or iOS keychain, access control flags.
- Evidence: file and line, key usage site.

## Auth (MASVS-AUTH)

- Biometric prompt tied to a server side action, not only a local boolean.
- Token storage and lifetime on device, re authentication for sensitive actions.
- Session behavior after logout, after password change, after reinstall.
- Evidence: steps and observed state, request trace where available.

## Network (MASVS-NETWORK)

- Cleartext traffic: Android `usesCleartextTraffic`, network security config,
  iOS ATS exceptions.
- Certificate validation: trust manager overrides, hostname verifier, pinning
  only where the threat model needs it.
- Endpoints and secrets baked into the binary, debug endpoints reachable from
  the client.

## Platform (MASVS-PLATFORM)

- Exported activities, services, receivers and providers, deep link and URL
  scheme validation, intent redirection.
- WebView: JavaScript bridge, file access, universal access, loaded origins.
- Dangerous permissions beyond the feature need.
- Evidence: component name or manifest line, deep link that reaches a protected
  screen.

## Code (MASVS-CODE)

- `debuggable` and `allowBackup` in release, stale target SDK, test endpoints.
- Webview debugging enabled in release, sensitive flags in build config.
- Evidence: build file or manifest line.

## Resilience (MASVS-RESILIENCE)

- Root or jailbreak detection, obfuscation, anti debugging, integrity checks.
- Report as defense in depth. Not a blocker on its own unless the threat model
  says so.

## Privacy (MASVS-PRIVACY)

- Tracking SDKs, data collected beyond the feature, third party sharing.
- Permission rationale, clipboard reads, location precision.

## Rules

- Never test on real user data. Use a staging build or a tester account.
- Do not distribute modified builds beyond the test devices.
- A missing pinning implementation is not a finding unless the threat model
  requires it.
