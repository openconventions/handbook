---
status: accepted
date: 2026-12-19
---

# Token converter

## Context and Problem Statement

Writing an own converter means maintaining every output format and every change of DTCG.

## Considered Options

* Own scripts
* Style Dictionary 5
* Terrazzo 2

## Decision Outcome

Chosen option: "Terrazzo 2", because it supports the DTCG resolver (spike on 2026-12-19 passed),
and writing an own converter would mean maintaining every output format and every change of DTCG.

Terrazzo 2 is the reference converter. Its contrast lint checks only the default context, so the
reference pipeline computes contrast per permutation itself; flat values come from a small plugin or
the resolved JSON. Style Dictionary is the fallback.

### Consequences

* Good, because Style Dictionary remains available as the fallback.
* Bad, because Terrazzo's contrast lint checks only the default context, so the reference pipeline
  computes contrast per permutation itself and takes flat values from a small plugin or the
  resolved JSON.
* Neutral, because the specification prescribes no converter.
