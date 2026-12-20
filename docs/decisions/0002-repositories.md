---
status: accepted
date: 2026-12-19
---

# Repositories

## Context and Problem Statement

Repositories that organisations extend must be distinguishable from the project's own handbook,
brand and design system.

## Considered Options

* Suffix `-convention`
* Suffix `-spec` (only a specification)
* Suffix `-template` (nothing is copied)
* Suffix `-base`

## Decision Outcome

Chosen option: "Suffix `-base`", because the suffix names the relation (an organisation extends
it), not the content, as in `tsconfig/bases`.

Bases carry the suffix `-base` (`handbook-base`, `brand-base`, `design-system-base`). Further
repositories: `examples` (a fictional organisation and the integration test), `.github` (profile and
default files), later `openconventions.github.io` and the project's own `handbook`, `brand` and
`design-system` built with its own bases (dogfooding).

### Consequences

* Neutral, because an organisation's repository names its base with a version, e.g.
  `extends = "openconventions/brand-base@v1"`.
