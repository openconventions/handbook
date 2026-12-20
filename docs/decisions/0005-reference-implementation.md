---
status: accepted
date: 2026-12-19
---

# Tools are a reference, not a requirement

## Context and Problem Statement

Organisations use different platforms (GitHub, GitLab, Forgejo) and tools.

## Considered Options

* Mandate GitHub, Nix, vendir and Renovate
* Phrase requirements as outcomes, maintain one reference chain

## Decision Outcome

Chosen option: "Phrase requirements as outcomes, maintain one reference chain", because
organisations use different platforms (GitHub, GitLab, Forgejo) and tools.

Requirements are phrased as outcomes ("dependencies are updated automatically"). GitHub, Nix dev
shells, vendir and Renovate are the reference implementation; only that chain is maintained.
Releases are distributed as vendir sources whose tags Renovate updates (Renovate's nix manager only
updates `flake.lock`).

### Consequences

* Good, because other tools are allowed.
* Neutral, because only the reference chain is maintained; adapters can come upstream later.
