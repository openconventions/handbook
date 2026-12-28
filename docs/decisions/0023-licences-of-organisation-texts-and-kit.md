---
status: "accepted; the kit is CC0-1.0, see 0031"
date: 2026-12-20
---

# Licences of organisation texts and of the kit

## Context and Problem Statement

A built handbook mixes catalogue texts (CC BY 4.0) with an organisation's own rules and
amendments; the kit holds templates that are copied into repositories, code (hooks, scripts,
configuration) and agent skills. Silent defaults would make legal choices for organisations.

## Considered Options

* Own texts default to CC BY 4.0; the whole kit under CC BY 4.0
* Own texts need an explicit licence; the kit licensed by what each part is

## Decision Outcome

Chosen option: "Own texts need an explicit licence; the kit licensed by what each part is",
because silent defaults would make legal choices for organisations.

* An organisation MUST name the licence of its own handbook texts in `organisation.licence`
  (an SPDX identifier, or `LicenseRef-…` with its text, for example for "all rights reserved");
  there is no default. The catalogue part keeps CC BY 4.0 with its attribution.
* The kit of Open Conventions: templates delivered as `scaffold` are CC0-1.0, so a copied file
  belongs to the repository without attribution; hooks, scripts, workflows and configuration are
  Apache-2.0 like all code; agent skills and other texts are CC BY 4.0 like the catalogue.

### Consequences

* Good, because each component states its licence.
* Good, because the build carries the licence texts of every component it ships.
