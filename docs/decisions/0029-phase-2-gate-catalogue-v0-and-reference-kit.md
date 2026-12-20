---
status: accepted
date: 2026-12-20
---

# Phase 2: gate, catalogue v0 and the reference kit

## Context and Problem Statement

Both pilots reached the definition of done, but with only nine catalogue rules each moved
organisation kept about 60 own `X-` rules and built about a dozen nearly identical own kit
components (a check script and workflow, hooks, an update-service preset, agent entry files, an
ignore file). Moved like that, organisations would again maintain copies of the same rules and
files, the problem Open Conventions started from. The gate of phase 2, "unchanged `dist/` layout;
consumers see only a minor update", also no longer fits: moving onto the bases is a major for the
repositories of an organisation (new area files, rule IDs, the repository declaration, `apply`).

## Considered Options

* A lean catalogue of about 40 general rules; everything else stays with the organisations
* A broad catalogue with parameters for what differs between organisations, and the reference
  implementation as optional kit components
* A broad catalogue plus handbooks that inherit from a parent handbook

## Decision Outcome

Chosen option: "A broad catalogue with parameters for what differs between organisations, and the
reference implementation as optional kit components", because it removes the copies without new
mechanics, and inheritance between handbooks can be judged better once one organisation has moved.

* **Gate of phase 2**: one organisation moved onto the bases, all its repositories audit green,
  the move documented as one major version with migration notes.
* **Catalogue v0** holds the general rules of the existing handbooks, worded for every field where
  the subject allows it, plus the packs `governance` and `publishing`
  ([decision 0025](0025-audience-language-and-field-packs.md)) and first rules for `oss` and
  `data`. What differs between organisations becomes a parameter (language of prose, emoji style,
  when CI runs, staging, the WCAG level, the update schedule); only facts of one organisation stay
  own rules. `MUST` is kept for what agents may do, secrets and personal data, which technical
  blocks and the law back; everything else is `SHOULD`, so organisations depart with a reason
  instead of an exception.
* **The compaction of the IDs** ([decision 0019](0019-compact-rule-ids-once.md)) happens in the
  same step: catalogue v0 is written with dense IDs. The IDs of the seed catalogue keep their
  meaning; organisations that move map their old IDs once, with a table they keep themselves.
* **The reference kit**: handbook-base ships the reference implementation
  ([decision 0005](0005-reference-implementation.md)) as optional kit components that an
  organisation adopts on purpose; no rule requires them.
* **A short agents' core by default**: one line per rule, the full text in the area files that
  agents read when their work touches an area. The core and a repository's `AGENTS.md` load in
  every session and stay short together; agent vendors recommend that (Claude Code: under 200
  lines for its memory file, imports included), and what must hold without exception is secured
  by deny rules and hooks rather than by more text.
* **Inheritance** between handbooks is decided after the first organisation has moved, from the
  copies that remain.

### Consequences

* Good, because moved organisations keep few own rules and components, so one improvement lands in
  one place.
* Good, because the gate states what the pilots showed instead of a promise they disproved.
* Bad, because a broad catalogue is more to read and to keep current; parameters keep it to one
  text per subject.
* Neutral, because decision 0019 is carried out as planned, before the first release.
