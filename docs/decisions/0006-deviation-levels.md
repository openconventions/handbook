---
status: "accepted; refined by 0032"
date: 2026-12-19
---

# Deviation levels

## Context and Problem Statement

Organisations must be able to deviate from any rule, without making MUST meaningless.

## Considered Options

* Every rule deviates with a reason
* MUST never deviates
* Graded by level

## Decision Outcome

Chosen option: "Graded by level", because organisations must be able to deviate from any rule
without making MUST meaningless.

Graded by BCP 14 level: a MUST rule only through a registered exception (rule, revision, scope,
reason, risk, mitigation, approver role, granted, expires; at most `exception_max_months`, default
12); a SHOULD rule with an explanation (comply or explain); a MAY rule freely. Setting a parameter
is never a deviation.

### Consequences

* Good, because audits list explanations and exceptions separately and produce a conformance
  report.
