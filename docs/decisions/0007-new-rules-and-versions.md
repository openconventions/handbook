---
status: accepted
date: 2026-12-19
---

# New rules and versions

## Context and Problem Statement

Updates must reach organisations without surprising them.

## Considered Options

* Everything opt-in
* Everything opt-out
* Packs opt-in, rules within chosen packs opt-out

## Decision Outcome

Chosen option: "Packs opt-in, rules within chosen packs opt-out", because updates must reach
organisations without surprising them.

Packs are chosen explicitly; new rules in chosen packs apply after an update. A new MUST rule, or a
rule raised to MUST, only comes in a major version and is announced one minor version earlier as
SHOULD. A tightened MUST revision or a rule moved to another pack is major; refined or loosened
revisions, new SHOULD or MAY rules, new packs and new files are minor.

### Consequences

* Good, because Renovate update pull requests show every new rule.
* Good, because majors are never merged automatically.
