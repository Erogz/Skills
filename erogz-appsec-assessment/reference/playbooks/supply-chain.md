# Playbook: supply chain and build

Use when A03:2025 or A08:2025 is in scope, or when the repository is the main
artifact. Runs at Tier 1 on files alone.

## Source and dependencies

- Dependencies from public registry, git URL or local path. Unpinned git URLs
  and tarball URLs are high risk.
- Lockfile present and committed, no drift against the manifest.
- Install scripts, postinstall hooks, typosquatted names, abandoned packages.
- Known vulnerable versions: record package, version, advisory identifier.
- Evidence: manifest or lockfile line, advisory ID. Never copy a secret value.

## CI and build

- Workflow permissions: default token permissions, write access on pull
  requests, secrets exposed to fork builds.
- Unpinned third party actions or build steps. Pin by full commit hash.
- Build scripts that fetch remote code and execute it.
- Artifact signing, provenance, reproducible build where relevant.
- Evidence: workflow file and line.

## Release

- Release signing keys in the repository or CI variables accessible to broad
  groups.
- Update or distribution manifests that anyone can write.
- SBOM present (SPDX or CycloneDX), SLSA level claimed versus actual.
- Container images: root user, secrets in layers, unpinned base tags.
- Evidence: config file and line, layer or manifest entry.

## Secrets in history

- Secrets in current files and in git history. Rotations needed if a live
  credential was ever committed.
- Report: type, file, at most a short prefix. Say whether rotation is required.

## Process notes (NIST SSDF SP 800-218)

Use only as context for recommendations, not as findings: threat modeling early,
secure coding standards, code review, test definitions, vulnerability response
process. A process gap becomes a finding only when it has a concrete missing
control on a reachable path.
