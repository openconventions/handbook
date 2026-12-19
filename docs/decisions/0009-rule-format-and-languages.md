---
status: accepted
date: 2026-12-19
---

# Rule format and languages

## Context and problem statement

Rules must be readable by people and agents, translatable and machine-checkable.

## Considered options

- One rule per file with front matter
- A rule database

## Decision outcome

One Markdown file per rule and language with TOML front matter; English is canonical, translations
carry the same `revision` and the build fails otherwise. Generated file names use the English area
keys in every language.

### Consequences

Paths are identical in every organisation.
