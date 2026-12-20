---
status: accepted
date: 2026-12-20
---

# Own brand roles, focus on the brand fill and parameters per repository

## Context and Problem Statement

A second pilot moved a real organisation's handbook, brand and design system onto the bases. Its
website used brand roles beyond the five a brand has; its focus colour failed 3:1 against the brand
fill although it passed against the background; and one repository needed a stricter Git autonomy
than the organisation's, which today only an exception with an expiry allows.

## Considered Options

* Keep five brand roles, focus checked against background and brand fill, parameters only per
  organisation
* Own `x-` brand roles, a separate role for focus on the brand fill, stricter parameters per
  repository

## Decision Outcome

Chosen option: "Own `x-` brand roles, a separate role for focus on the brand fill, stricter
parameters per repository", because small organisations use their brand without a design system,
WCAG 2.2 asks for focus contrast against the colours the focus indicator actually touches, and
being stricter is never a deviation.

* **Own brand roles**: a brand MAY add roles `x-<name>` per context, each with the contrast pair
  and ratio it must meet, checked like the five; the five stay required.
* **Focus**: `focus` MUST reach 3:1 against the context's background; an optional role
  `focus-on-brand` reaches 3:1 against `brand` for focus shown on the brand fill; without it the
  check warns.
* **Parameters per repository**: a rule MAY declare the order of a parameter's values from
  loosest to strictest; a repository MAY set a stricter value in `repository.toml` without a
  deviation; a looser value stays a deviation (explanation or exception by level).

### Consequences

* Good, because brands without a design system keep their working roles.
* Good, because a strict repository needs no exception.
* Neutral, because rules with ordered parameters say which direction is stricter.
