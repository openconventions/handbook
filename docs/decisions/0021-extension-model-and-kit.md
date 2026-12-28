---
status: "accepted; no own packs, see 0022"
date: 2026-12-19
---

# One extension model and a kit of components

## Context and Problem Statement

Open Conventions should fit organisations of any field, not only software companies, and still
be easy to specialise for one organisation. The bases specialise in different ways under
different names, and a handbook release of an organisation also needs files besides rules (agent
skills, hooks, configuration presets, templates), which the bases do not cover yet.

## Considered Options

* A fixed list of file types for software repositories
* One extension model for every base, and a kit of components in a general format

## Decision Outcome

Chosen option: "One extension model for every base, and a kit of components in a general format",
because Open Conventions should fit organisations of any field and still be easy to specialise,
while the bases specialise in different ways under different names and a handbook release also
needs files besides rules.

**One extension model**, written once in `handbook-base/spec/extension-model.md` and referenced
by every base, with six steps: vocabulary and schema of the base; selection (packs, profiles,
modifiers); parameters with defaults; own additions with `X-`/`x-` in a registered place;
deviation with a reason; a built release that consumers reference instead of copying.

**A kit of components** in `handbook-base`, modelled on Dev Container Features and Agent Skills:
one folder per component with `component.toml` (id, kind, pack, options with defaults,
`implements` with the rule IDs it fulfils, delivery) and its files. Kinds are general (`skill`,
`hook`, `config`, `template`, `workflow`, `script`, own kinds with `x-`). Delivery is
`reference` (stays in the vendored release and stays current; the repository points to it) or
`scaffold` (copied once, then owned by the repository). Organisations add own components with
`x-` in their handbook repository.

Gaps closed with it: own packs of an organisation; an organisation's own locales and translations
of catalogue rules, checked by revision; a small declaration per repository (kind, visibility,
deselected components) that audits and components use; own platform profiles in brand-base.

Profiles that build on other profiles (a group and its members) stay possible later; they are
not needed now.

### Consequences

* Neutral, because the kit, the extension model and the four gaps come before the first pilot;
  each part gets its own tests and review.
