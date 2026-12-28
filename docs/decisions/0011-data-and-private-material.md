---
status: "accepted; what agents may read is in `AGT-4` now"
date: 2026-12-19
---

# Real data and private material

## Context and Problem Statement

Real data and material from live systems must stay out of repositories, without over-strict rules.

## Considered Options

* Strict data classes, encryption and retention
* A few clear rules, strictness left to the organisation

## Decision Outcome

Chosen option: "A few clear rules, strictness left to the organisation", because real data and
material from live systems must stay out of repositories, without over-strict rules.

SEC-2 (MUST): no secrets, keys or real personal or customer data in a repository, its history or
build outputs. SEC-4 (SHOULD): such material lives outside the repository in `private_dir` (default
`../_private/<repo>/`). SEC-5 (SHOULD): record data flows before new personal data, recipients or
purposes. SEC-6 (SHOULD): agents read real data according to `agent_real_data` = `never`,
`on_request` (default) or `allowed`.

### Consequences

* Good, because organisations add stricter rules of their own where they need them.
