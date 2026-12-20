---
status: accepted
date: 2026-12-20
---

# A common repository for what every base shares

## Context and Problem Statement

The release library (`oc_release.py`), the manifest and findings schemas and the specifications
that apply to every base (release contract, tooling, extension model, glossary) lived in
`handbook-base` and were copied by hand into the other bases. A brand-only adopter had to read the
handbook base for them, and their schema `$id`s carried the handbook base's name, which can no
longer change after the first release.

## Considered Options

* Keep them in `handbook-base` and automate the copying
* Move them into a repository of their own before the first release

## Decision Outcome

Chosen option: "Move them into a repository of their own before the first release", because
shared parts need one owner and their schema `$id`s must be final before anything is released.

The repository `openconventions/common` holds the release contract, the tooling specification, the
extension model, the glossary, `oc_release.py` and the manifest and findings schemas, with `$id`s
under `https://openconventions.github.io/common/schemas/v1/`. It releases `dist/` like a base; the
three bases vendor it with vendir into `external/common/` and verify it against its manifest
instead of hand-made copies. Organisations do not extend it, so it is no base.

### Consequences

* Good, because each base and each adopter reads the shared rules in one place.
* Good, because updates of the shared parts reach the bases through the same vendoring as every
  other release.
* Neutral, because it is one more repository with its own release.
