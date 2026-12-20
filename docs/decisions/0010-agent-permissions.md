---
status: accepted
date: 2026-12-19
---

# Agent permissions

## Context and Problem Statement

Organisations differ in how freely agents may use Git.

## Considered Options

* One fixed model
* A parameter with a fixed core

## Decision Outcome

Chosen option: "A parameter with a fixed core", because organisations differ in how freely agents
may use Git.

A fixed MUST core (never deploy, change production or read production data without the operator's
explicit order; publish to users only on explicit request; a merge or tag that deploys by itself
counts as deploying) plus the parameter `git_autonomy` = `propose`, `local`, `branch` or `merge`,
default `local`.

### Consequences

* Neutral, because each organisation sets its level in its profile.
