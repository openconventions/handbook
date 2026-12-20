---
status: accepted
date: 2026-12-20
---

# Audience, language of own rules and field packs

## Context and problem statement

Two adoption dry runs, by a fictional software company and a fictional rowing club, both
succeeded with only the adoption skill. The club run and an editorial review showed where Open
Conventions still assumes software, English and several repositories.

## Decision outcome

- **Audience**: any organisation whose work lives in at least one repository, in any field. An
  agent runs the tools by default; a person can do it too, at human scale: each README gives a
  short manual path besides the agent path, files stay editable by hand (TOML, JSON, Markdown),
  the text output of the tools stays readable for people next to `--json`, and the number of
  required files and commands stays small. `core` keeps its rules but is worded for every field,
  with examples from more than software.
- **Language of own rules**: an organisation's own rules are canonical in the language of its
  handbook; English stays canonical for the catalogue. Files that `init` writes and reports such
  as the conformance report follow the handbook language through the locales.
- **Field packs**: catalogue v0 gets two packs for every field, `governance` (decisions and
  minutes, roles instead of names, hand-overs) and `publishing` (publications, consent for photos
  and names, legal notices), worded without software assumptions.

### Consequences

The fixes of the overall review include the neutral wording of `core`, the manual path and the
language rule; the two packs are written with catalogue v0 in phase 2.
