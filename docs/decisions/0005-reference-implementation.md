---
status: accepted
date: 2026-12-19
---

# Tools are a reference, not a requirement

## Context and problem statement

Organisations use different platforms (GitHub, GitLab, Forgejo) and tools.

## Considered options

- Mandate GitHub, Nix, vendir and Renovate
- Phrase requirements as outcomes, maintain one reference chain

## Decision outcome

Requirements are phrased as outcomes ("dependencies are updated automatically"). GitHub, Nix dev
shells, vendir and Renovate are the reference implementation; only that chain is maintained.
Releases are distributed as vendir sources whose tags Renovate updates (Renovate's nix manager only
updates `flake.lock`).

### Consequences

Other tools are allowed; adapters can come upstream later.
