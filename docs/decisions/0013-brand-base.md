---
status: accepted
date: 2026-12-19
---

# Brand base

## Context and Problem Statement

A brand standard must fit any organisation, not only software companies, and artwork from designers
as well as generators.

## Considered Options

* Constructed brands only
* SVG sources with built names

## Decision Outcome

Chosen option: "SVG sources with built names", because a brand standard must fit any organisation,
not only software companies, and artwork from designers as well as generators.

SVG sources (hand-drawn or generated); names built from kind, layout, addition, treatment and
surface; surfaces refer to palette names (`on-brand-teal`); required, recommended and optional
assets; platform sizes in versioned profiles of the tooling; print values given or left empty, never
derived from sRGB; five brand roles (`text`, `brand`, `on-brand`, `brand-text`, `focus`) checked
against each context's background with WCAG 2.2; parent brands pinned with source and version,
inheritance only for sub-brands; profiles "separate" and "embedded".

### Consequences

* Good, because consumers take the whole `dist/` and find files through `usage` and `assets` in the
  manifest.
