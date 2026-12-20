---
status: accepted
date: 2026-12-19
---

# Compact rule IDs once before the first release

## Context and Problem Statement

The seed catalogue takes over rule IDs from existing handbooks, so it has gaps (`AGT-3` and
`AGT-4`, but no `AGT-1` yet). Gaps are harmless for stable identifiers, but a new standard is
easier to read with dense numbers, and nothing outside the project refers to the catalogue yet.

## Considered Options

* Keep every gap; IDs are never renumbered
* Compact the IDs once, when catalogue v0 is complete and before the first release
* Compact the seed catalogue now

## Decision Outcome

Chosen option: "Compact the IDs once, when catalogue v0 is complete and before the first release",
because a new standard is easier to read with dense numbers, and nothing outside the project refers
to the catalogue yet.

Compact the IDs **once**, in phase 2, when catalogue v0 is complete and before any organisation
adopts a release: each family is numbered from 1 without gaps, in a sensible order of its rules.
The compaction comes with a mapping table from the old to the new IDs, used to migrate every
handbook, `AGENTS.md`, exception and reference. From the first release on, decision
[0008](0008-own-names.md) holds without exception: IDs are never reused or renumbered, and later
gaps from retired rules stay.

### Consequences

* Good, because until the compaction the seed catalogue keeps the existing IDs, so pilots and
  migrations can compare rules one to one.
* Neutral, because the migration of the owner's organisations happens in one step with the mapping
  table.
