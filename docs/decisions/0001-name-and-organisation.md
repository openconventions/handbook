---
status: accepted
date: 2026-12-19
---

# Name and organisation

## Context and problem statement

The standard needs a name and a GitHub organisation that describe it without implying a product, a
kind of organisation or software only.

## Considered options

- A brand-like coined name
- A descriptive name
- A name with "Baseline" (taken by the web-platform Baseline and OpenSSF OSPS Baseline)

## Decision outcome

**Open Conventions**, GitHub organisation `openconventions`, tagline "Comply or explain." The name
is descriptive on purpose; it is not meant to become a brand. No own domain for now; documentation
and schemas are served by GitHub Pages under `openconventions.github.io`.

### Consequences

Schema `$id` URLs live under `openconventions.github.io/<repo>/schemas/v1/` and never change.
