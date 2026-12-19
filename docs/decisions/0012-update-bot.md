---
status: accepted
date: 2026-12-19
---

# Update bot

## Context and problem statement

Organisations use a hosted Renovate app, Dependabot or a self-hosted Renovate.

## Considered options

- Name one bot
- Parameters

## Decision outcome

DEP-3 (SHOULD) with the parameters `update_bot` and, only for self-hosting, `operations_repo`. The
operations location is the only place where a profile may name another organisation.

### Consequences

Agents know where to look when updates stop.
