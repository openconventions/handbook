---
status: accepted
date: 2026-12-19
---

# Emoji style

## Context and problem statement

Some organisations give their pages for people a fixed emoji style (one emoji in the title and in
every second-level heading, a fact line, callouts), while public and normative texts stay plain.
Open Conventions needs a style for its own repositories and a way for organisations to keep theirs.

## Considered options

- Emojis in the pages of Open Conventions
- No emojis in Open Conventions; the style is a parameter for organisations
- No emojis anywhere

## Decision outcome

Open Conventions writes without emojis: its texts are public and normative, emojis are read
aloud by screen readers and change heading anchors (`## 🚀 Quick start` becomes `#-quick-start`).
The catalogue takes the style as a rule with a parameter, for example `emoji_style` = `none` or
`headings`: public repositories, release notes for outsiders, legal texts and agent files
(`AGENTS.md`, `.agents/`) always use `none`; pages for people inside an organisation follow its
setting.

### Consequences

The rules arrive with catalogue v0 in phase 2; organisations with an emoji style keep it by
setting the parameter.
