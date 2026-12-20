---
status: accepted
date: 2026-12-19
---

# Own rules and names

## Context and Problem Statement

Organisations add their own rules, asset kinds, roles and modes; they must never collide with later
versions of the standard.

## Considered Options

* Numbers from 100
* A prefix

## Decision Outcome

Chosen option: "A prefix", because what an organisation adds must never collide with later
versions of the standard.

Everything an organisation adds carries the prefix `X-` (rules and families, e.g. `X-ENV-1`,
`X-HW-1`) or `x-` (asset kinds, vocabulary values, design-system roles and modifiers), as SPDX does
with `LicenseRef-`. Catalogue IDs never start with `X-`, are never reused, and a rule on a different
subject gets a new ID while a refined one gets a new `revision`.

### Consequences

* Neutral, because own families are mapped to an area in the profile or go to the area `own`.
