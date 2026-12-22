---
status: accepted
date: 2026-12-22
---

# One release tool, vendored with the bases

## Context and Problem Statement

[Decision 0032](0032-phase-3-gate-and-less-ceremony-in-the-bases.md) left a tool for release notes for
later, once a second organisation needs one. Since then, several organisations wrote their own
`scripts/release` for their brand and design system. All do the same: the tag from `VERSION`, a check
of the tag, the notes from the changelog section, a ZIP of `dist/`, a trial run. They differ in what
only some of them learned: a run that broke off is completed, a published file is never replaced, the
check gate does not see the token.

## Considered Options

* A script template that `init` copies into every repository
* A tool in `common` that the bases ship, with a short script in the repository that calls it

## Decision Outcome

Chosen option: "A tool in `common` that the bases ship, with a short script in the repository that
calls it", because the notes, the ZIP and the verification are functions of `common` already, a copied
script would have to bring its own, and a fix then reaches every repository with the next vendored
release instead of by hand.

* `tools/oc_publish.py` checks, writes the notes and the ZIP and creates the signed tag. It pushes and
  publishes only when told so with `--publish`, and then only what is missing.
* `brand.py init` and `ds.py init` write `scripts/release` for a repository of its own; an embedded
  brand or design system is released with its product.
* The check gate stays the repository's (`scripts/check`, or `--gate`); GitHub is the reference
  platform, and without it the tag and the two files are published by hand.

### Consequences

* Good, because several scripts become one with tests.
* Neutral, because an organisation keeps its own script when it needs more; no rule asks for this one.
* Bad, because the tool knows only GitHub releases.
