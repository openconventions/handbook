---
status: accepted
date: 2026-12-23
decision-makers: owner
---

# Trial runs before the publication

## Context and Problem Statement

Decision 0031 asks for an adopter outside the owner's stack before the publication. Nobody outside
can see private repositories, so finding one first is hard. How do we learn what a stranger runs
into?

## Considered Options

* Wait for a real adopter from outside.
* Trial runs with invented organisations, followed by the publication.
* Publish without a trial.

## Decision Outcome

Chosen option: "Trial runs with invented organisations", because they find what a stranger would
run into, and a real adopter can only come once the project is public. They replace the condition
of decision 0031. They are no proof that others get along with it: AI agents played both
organisations, and the documentation says that nobody outside the maintainer's circle has adopted
it yet.

* **A garden club**, by hand from the quick start: no Nix, no vendir, no software, in German.
* **A studio with a website**, set up by an agent from the skill: handbook, brand, design system and
  website, without Nix.

Both ran in empty containers and ended with a green audit. What they changed, in handbook-base
0.9.0:

* `core` is for everyone. Rules about builds, neighbouring repositories and agent files moved to the
  packs `software` and `agents`, and packs for everyone name no rule that may be missing.
* A reader sees an exception where the rule is, not only on a page of its own.
* A private handbook does not get into a public repository by following the instructions.
* The documentation works to the end without vendir and without the pack `reference`.

### Consequences

* Good, because the first strangers do not meet these obstacles.
* Bad, because the first real feedback comes only after the publication.
