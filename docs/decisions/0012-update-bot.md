---
status: "accepted; the two parameters were dropped before 1.0"
date: 2026-12-19
---

# Update bot

## Context and Problem Statement

Organisations use a hosted Renovate app, Dependabot or a self-hosted Renovate.

## Considered Options

* Name one bot
* Parameters

## Decision Outcome

Chosen option: "Parameters", because organisations use a hosted Renovate app, Dependabot or a
self-hosted Renovate.

DEP-3 (SHOULD) with the parameters `update_bot` and, only for self-hosting, `operations_repo`. The
operations location is the only place where a profile may name another organisation.

### Consequences

* Good, because agents know where to look when updates stop.
