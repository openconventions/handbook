---
status: accepted
date: 2026-12-19
---

# Repositories

## Context and problem statement

Repositories that organisations extend must be distinguishable from the project's own handbook,
brand and design system.

## Considered options

- Suffix `-convention`
- Suffix `-spec` (only a specification)
- Suffix `-template` (nothing is copied)
- Suffix `-base`

## Decision outcome

Bases carry the suffix `-base` (`handbook-base`, `brand-base`, `design-system-base`); the suffix
names the relation (an organisation extends it), not the content, as in `tsconfig/bases`. Further
repositories: `examples` (a fictional organisation and the integration test), `.github` (profile and
default files), later `openconventions.github.io` and the project's own `handbook`, `brand` and
`design-system` built with its own bases (dogfooding).

### Consequences

An organisation's repository names its base with a version, e.g. `extends =
"openconventions/brand-base@v1"`.
