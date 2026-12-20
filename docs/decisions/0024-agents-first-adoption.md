---
status: accepted
date: 2026-12-20
---

# Adoption by agents first

## Context and Problem Statement

Organisations will mostly adopt Open Conventions by pointing an AI agent at it. The bases had
about 16,000 words of specification, no generator for a first skeleton and machine-readable
findings in one tool only; an agent had to assemble the way in from the whole specification.

## Considered Options

* Leave adoption to the specification
* An adoption layer for agents: one skill, generators, uniform machine-readable findings

## Decision Outcome

Chosen option: "An adoption layer for agents: one skill, generators, uniform machine-readable
findings", because organisations will mostly adopt Open Conventions by pointing an AI agent at it,
and an agent otherwise has to assemble the way in from the whole specification.

* **One adoption skill** in the Agent Skills format, `adopt-open-conventions`, shipped with
  `handbook-base` and linked from every base: a decision tree (which bases, one repository or
  several), the questions the agent asks the people (licence, packs, Git autonomy, brand and
  design-system needs), the steps, and the commands that prove the result; it also covers updates
  of vendored releases.
* **`init` in every tool** writes a minimal, valid skeleton that checks and builds green at once;
  the agent then fills it in.
* **Uniform findings**: every `check`, `build`, `apply` and `audit` offers `--json` with one
  shared format (level, where, message, hint) and the same exit codes; every finding says how to
  fix it.
* **Minimal path first**: each README starts with the shortest way to a green build and marks the
  extension points as optional.
* The pilot is run by a fresh agent that gets only the adoption skill; where it stumbles, the
  adoption layer is improved.

### Consequences

* Neutral, because the findings format is a schema in `handbook-base`, vendored into the other
  bases with the release library.
