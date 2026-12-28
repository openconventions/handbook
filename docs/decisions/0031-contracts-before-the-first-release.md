---
status: "accepted; one core line for each rule, see 0033; gate of publication, see 0039"
date: 2026-12-20
---

# Contracts before the first release

## Context and Problem Statement

The first real move and an independent architecture review showed which formats still hurt
adopters, and that the evidence of generality is circular: catalogue v0 was written from the
owner's handbooks, and every move so far is one of the owner's organisations with one stack. After
v0.1.0 every format change is a major version for every organisation; before it, only two moves on
unmerged branches follow along.

## Considered Options

* Keep the formats and fix details after the first release
* Change the formats that adopters struggled with now, and make generality a condition of
  publication

## Decision Outcome

Chosen option: "Change the formats that adopters struggled with now, and make generality a
condition of publication", because it is the last moment these changes are cheap.

Before v0.1.0:

* **Amendments** are Markdown files, one per rule and language, allowed on every catalogue rule;
  on a `MUST` rule an amendment may only add obligations. An amendment may name the repository
  kinds and visibility its text applies to. The agents' core marks every amended rule. The rule
  field `extensible` goes.
* **A repository's explanations** live in its `repository.toml`, in the form `exceptions.toml`
  uses for the organisation; `AGENTS.md` points there instead of carrying a list that tools parse.
* **Schemas** lose values that no tool builds, and the design system checks a brand release
  against the brand's own manifest schema.
* **Unused concepts go**: the full form of the agents' core with the rule field `core`, and the
  rewriting of local links for agents.
* **Neutrality**: what is one owner's habit, such as a workspace layout or the paths of private
  material and agents' worktrees, becomes a parameter or moves to the pack `reference`.

Before publication:

* The normative specification keeps formats, meaning and interfaces; the behaviour of the
  reference tools moves to their documentation.
* Shared code moves to `common`, and the handbook tool becomes a package of modules.
* The whole kit is CC0-1.0, so a repository carries one licence text for it; this replaces the kit
  part of [decision 0023](0023-licences-of-organisation-texts-and-kit.md).
* The gate of publication ([decision 0018](0018-publication.md)) adds an adopter outside the
  owner's stack: without Nix and the owner's agent, preferably not a software organisation.

### Consequences

* Good, because amendments carry an organisation's details on every rule, so own rules are left
  for own subjects, and agents see in the core that a rule is amended.
* Good, because a repository's explanations are machine-readable in one place.
* Bad, because the two moves on branches are updated once more.
* Neutral, because one repository for common and the bases was considered and rejected: the bases
  keep their own versions, and an organisation without a brand needs only handbook-base.
