---
status: accepted
date: 2026-12-19
---

# Extension points in detail

## Context and Problem Statement

[Decision 0021](0021-extension-model-and-kit.md) set one extension model and a kit, and named
four gaps. Designing them, and the review of Example Co, raised the details below. Each extension
point needs a plausible use, not only a possible one.

## Considered Options

* Own packs of organisations, and packs from third parties now
* No own packs, packs from third parties later

## Decision Outcome

Chosen option: "No own packs, packs from third parties later", because an organisation's own rules
always apply, so a pack, which is a unit of choice, adds nothing; a pack shared by many
organisations of one field is plausible, but nobody needs it yet.

* **No own packs.** An organisation's own rules always apply, so a pack, which is a unit of
  choice, adds nothing; own families and areas group them. This replaces the gap "own packs" of
  decision 0021.
* **Packs from third parties later.** A pack shared by many organisations of one field (for
  example schools) is plausible, but nobody needs it yet. It can come later without changing
  existing IDs: an extra catalogue source in the profile, with rule IDs in a publisher namespace
  `X-<PUBLISHER>-<FAMILY>-<n>`.
* **Languages.** An organisation's handbook repository may add `locales/<lang>.toml` (labels) and
  translations of catalogue rules in `translations/<lang>/`; a translation carries the canonical
  revision and falls back to English when it is outdated, with a warning. Titles of own areas take
  one title per language.
* **A declaration per repository**: `repository.toml` at the root of every repository that
  follows a handbook, with its name, kind, visibility, the handbook folder and deselected kit
  components. The audit takes the name from it instead of the folder; `applies_to` of rules and
  kit components is evaluated against it.
* **Own platform profiles** in a brand: `profiles/x-<name>.json` in the brand repository, valid
  against the profile schema of brand-base.
* **The kit**: `kit/<id>/component.toml` in handbook-base and `kit/x-<id>/` in an organisation's
  handbook repository, built into the handbook release; `handbook.py apply` links `reference`
  components into a repository and copies `scaffold` components once; the audit checks the links.
* **One source for versions**: every release takes its version from a `VERSION` file next to its
  sources, also a handbook (`[release]` keeps only the name) and an embedded brand or design
  system (`design/VERSION`); embedded releases are built into `dist/brand/` and
  `dist/design-system/` of the product.
* **Licences travel with releases**: every `dist/` carries its licence texts and a `REUSE.toml`;
  a brand or design system names its licence in its configuration.

### Consequences

* Neutral, because the bases gain these points before the pilot; Example Co shows each of them
  once.
