---
status: "accepted; update service, see 0040"
date: 2026-12-22
---

# The project follows its own handbook

## Context and Problem Statement

Eight organisations build their handbook with handbook-base, but the project that makes it kept its
own rules by hand in the `AGENTS.md` of this repository. The other repositories only pointed here, so
someone who clones one of them did not have the rules, and no audit checked them. Rules for public
repositories were hardly used by anyone yet.

## Considered Options

* This repository and the seven others follow a handbook built with handbook-base
* Only this repository becomes a profile; the others keep pointing at it
* The handbook stays written by hand

## Decision Outcome

Chosen option: "This repository and the seven others follow a handbook built with handbook-base",
because a standard that its makers do not use convinces nobody, contributors get the rules with every
clone, and our own use finds mistakes before others do.

* What is particular to the project is four own rules (`rules/oc/`) and a few amendments; the
  `AGENTS.md` of this repository keeps only how to work across the repositories.
* The repositories count as public in `repository.toml`, because they are written for the public.
* Agents may tag and release here: an exception to `AGT-4`, granted by the owner.
* An update service starts with the publication; until then pins are raised by hand.
* The handbook is built from the released handbook-base, never from its working state. So
  handbook-base can follow the handbook without waiting for itself.

### Consequences

* Good, because every repository declares its deviations and one audit covers all.
* Neutral, because the contribution guide for people stays in `.github`.
* Bad, because a release of handbook-base now also brings a release of the handbook and a new pin in
  seven repositories, about once a month at most.
