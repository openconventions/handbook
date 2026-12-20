---
status: accepted
date: 2026-12-19
---

# Design-system base

## Context and Problem Statement

Products use different frameworks and platforms; a shared component library would fit none of them.

## Considered Options

* Shared components
* Tokens, base CSS and interaction contracts

## Decision Outcome

Chosen option: "Tokens, base CSS and interaction contracts", because products use different
frameworks and platforms, and a shared component library would fit none of them.

Token-first with DTCG 2025.10 and resolver modifiers (reserved: `colorScheme`, `contrast`, `motion`,
`density`, `brand`, `platform`); one neutral vocabulary (`brand` for identity, `action` for
controls, `danger` for errors and destructive actions; `accent`, `primary`, `secondary`, `error` and
`critical` are not used); values are never fixed by the vocabulary; outputs are outcomes (JSON and
contrast always, CSS for web, flat values for platforms without modes); contrast is checked in every
permutation; CSS prefix `--ds-`, brand prefixes per organisation, both configurable.

### Consequences

* Good, because products keep their own components and implement the documented interaction
  contracts.
