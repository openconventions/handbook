---
status: accepted
date: 2026-12-19
---

# New rules and versions

## Context and problem statement

Updates must reach organisations without surprising them.

## Considered options

- Everything opt-in
- Everything opt-out
- Packs opt-in, rules within chosen packs opt-out

## Decision outcome

Packs are chosen explicitly; new rules in chosen packs apply after an update. A new MUST rule, or a
rule raised to MUST, only comes in a major version and is announced one minor version earlier as
SHOULD. A tightened MUST revision or a rule moved to another pack is major; refined or loosened
revisions, new SHOULD or MAY rules, new packs and new files are minor.

### Consequences

Renovate update pull requests show every new rule; majors are never merged automatically.
