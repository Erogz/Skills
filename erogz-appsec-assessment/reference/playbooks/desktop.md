# Playbook: desktop

Checks for desktop applications: Electron, Tauri, WPF, WinForms, Qt, GTK,
SwiftUI, AppKit. There is no OWASP verification standard for desktop; this file
and the common playbook are the checklist. Weight the update path and IPC first.

## Update path

- Packages and updates are signed and the signature is verified before install.
- TLS and certificate validation for the update server.
- Rollback protection and version downgrade behavior.
- Update channel and manifest integrity. Who can publish an update?
- Evidence: config or code path showing verification, or its absence.

## IPC and renderer (Electron and Tauri)

- Electron: `contextIsolation` on, `nodeIntegration` off, `sandbox` on,
  `webSecurity` on, no remote content loaded in a privileged window.
- Preload API: narrow allow list, input validation on every exposed function.
- CSP in the renderer, no `unsafe-eval`.
- Tauri: allowlist scope for commands, filesystem and shell plugins.
- Native: local IPC ports or named pipes, permissions on shared memory.
- Evidence: `webPreferences` snippet or config line, IPC handler that trusts
  renderer input.

## Local storage and secrets

- Tokens, API keys or passwords in config files, SQLite, registry or macOS preference files.
- World readable files, weak file permissions, unencrypted sensitive data.
- Use of the OS keychain where available.
- Evidence: file path and redacted value.

## File handling

- Path traversal in open, save, import and export.
- Archive extraction, overwrite of arbitrary paths.
- File type confusion, active content executed after open.
- Temporary files with weak permissions.
- Evidence: path payload and resulting file location.

## Deep links and arguments

- Custom URL schemes and file associations: validation, command injection into
  shell or process arguments.
- Single instance handlers and open URL events.
- Evidence: crafted link and observed process or file action.

## Privileges

- Elevation prompts, helper services, auto start entries, scheduled tasks.
- What a low privilege user can make the elevated component do.
- Evidence: command or config and the action reached with low rights.

## Telemetry and packaged content

- Crash dumps and logs with tokens, personal data or paths.
- The app archive is readable. Treat source, keys and endpoints in the bundle
  as public. Obfuscation is not protection.
- Evidence: bundle path, leaked value redacted.

## Scope note

Third party plugins and extensions are separate software. List them as out of
scope unless the user adds them.
