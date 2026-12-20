---
status: accepted
date: 2026-12-20
---

# No inheritance between handbooks

## Context and Problem Statement

[Decision 0029](0029-phase-2-gate-catalogue-v0-and-reference-kit.md) left open whether a handbook
may inherit from another one, such as a house handbook shared by several organisations of one
owner. It was to be decided from the copies that remain once the first organisation had moved.
After that move, about 60 own rules had become catalogue rules or amendments; 3 own rules remained
(a stricter list of what agents never do on live systems, the rule for the data of the
organisation's people, and the names of its hosts), and the 17 amendments carry facts of that
organisation only.

## Considered Options

* A parent handbook in the profile, whose rules, amendments and parameters a handbook inherits
* No inheritance; organisations share through the catalogue and the kit

## Decision Outcome

Chosen option: "No inheritance; organisations share through the catalogue and the kit", because
what remains after a move belongs to one organisation, so a parent would share almost nothing and
would couple organisations that are kept apart on purpose.

What several organisations need goes into the catalogue (a rule, a parameter) or the kit (a
component); what one organisation needs stays in its handbook. The question is opened again only if
later moves show the same amendments in several organisations.

### Consequences

* Good, because the model stays two levels (catalogue and organisation) and one improvement still
  lands in one place.
* Neutral, because an owner of several organisations keeps a few similar amendments in each.
