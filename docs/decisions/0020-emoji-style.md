---
status: "superseded by 0034"
date: 2026-12-19
---

# Emoji style

## Context and Problem Statement

Some organisations give their pages for people a fixed emoji style, while public and normative
texts stay plain. In one set of existing repositories, emojis appear mostly in second-level
headings and table cells, then in list items, titles, navigation and fact lines and callouts.
Open Conventions needs a style for its own repositories and a way for organisations to keep
theirs.

## Considered Options

* `none` and `headings` (titles and second-level headings only)
* `none` and `guided` (every place that suits the layout), extensible
* `none`, `headings` and `guided`
* A list parameter of allowed places

## Decision Outcome

Chosen option: "`none` and `guided` (every place that suits the layout), extensible", because
`headings` alone would forbid about half of an existing emoji style (tables, lists, callouts), and
a list of places would need a new parameter type and make handbooks less alike.

Proposed, to be confirmed before publication (phase 5):

* **Open Conventions** writes without emojis for now; whether its pages for people get emojis is
  decided again before publication.
* **The catalogue** takes the style as an extensible rule with the parameter `emoji_style`:
  * `none`: no emojis;
  * `guided`: emojis where they suit the layout: exactly one in the title, one in every
    second-level heading, the navigation and fact lines, callouts, table cells or a narrow emoji
    column, list items; at most one per element, from a legend, never in running text, none from
    the third heading level down.
* Public repositories, release notes for outsiders, legal texts and agent files (`AGENTS.md`,
  `.agents/`) always use `none`.
* An organisation narrows or extends `guided` through an amendment in its profile, not through a
  deviation.
* **Generated handbook pages** follow the profile setting `[settings.docs] emoji_style` (`none` or
  `guided`, with a legend of emojis per area, level and deviation kind): `guided` places one emoji
  in the title and in every second-level heading of the generated `docs/` pages; files for agents
  (`agents/`) never carry emojis. The catalogue rule above governs the pages people write.

### Consequences

* Neutral, because the rule arrives with catalogue v0 in phase 2.
