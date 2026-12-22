---
status: accepted
date: 2026-12-22
---

# A short core, texts of packs and calm updates

## Context and Problem Statement

Seven organisations have moved their handbooks onto handbook-base. Measured on them:

* The agents' core that every session loads has 104 to 114 lines and about 1,550 words, one line for
  every rule. 59 lines say "(SHOULD)", and 19 to 43 say where an amendment is, although the heading
  above them names the same file.
* All seven amend the same eleven rules, and six of them five more. About half of the sentences in the
  English handbooks and a third in the German ones are nearly the same as another organisation's. Most
  of them describe the reference setup: Nix, vendir, Renovate, GitHub and Claude Code.
* Each release of a base is work in every organisation and in all its repositories, and four releases
  came within two days.

[Decision 0030](0030-no-inheritance-between-handbooks.md) asked to look again if later moves show the
same amendments in several organisations.

## Considered Options

For the core:

* One line for every rule, as [decision 0031](0031-contracts-before-the-first-release.md) left it
* A mark for the rules that every session needs; the area files hold the others

For the repeated amendments:

* A parent handbook that others inherit from
* Texts of the pack `reference` for the rules, and what is good for everyone in the rules themselves

For updates:

* Releases as changes come, and a guide for the update
* Bundled releases, and one command for the update

## Decision Outcome

Chosen options: "A mark for the rules that every session needs", "Texts of the pack `reference`" and
"Bundled releases, and one command for the update", because each removes text or work from every
organisation without a new concept that people have to learn.

* **Core.** A rule's front matter may say `core = true`. The agents' core has a line for every
  `MUST` rule and every marked rule: those that count for every task, and those that an agent cannot
  know or would plausibly get wrong without being told. The others stay in their area file only, so
  the core starts by saying, one line for each area, before which work agents read its file. An
  organisation adds or removes lines in `[settings.core]` of `handbook.toml`, or gets all of them
  with `rules = "all"`; a `MUST` rule stays. A line marks `MUST` only, and an amendment shows there
  only with its own `short`, which does not bring a rule into the core; `check` warns when an
  amendment of a `MUST` rule has none. This changes the part of decision 0031 that dropped the rule
  field `core` and kept one line for every rule; its other parts stay.
* **Texts of packs.** The catalogue may hold a text that a pack adds to a rule of any pack
  (`catalog/packs/<pack>/<ID>.<lang>.md`). The build shows it below the rule, before the
  organisation's amendment, when the pack is adopted. `reference` says there how the reference setup
  follows a rule. This confirms decision 0030: what several organisations share goes into the
  catalogue, and no handbook inherits from another.
* **Updates.** Changes are bundled, about one release a month at most; security fixes come at once.
  This is guidance for the project ([AGENTS.md](../../AGENTS.md)), not a check. `handbook.py update`
  raises the release of handbook-base in a handbook repository, vendors it, runs `check` and `build`,
  and says what changed, which amendments the rules now say themselves and what the core no longer
  shows. It commits nothing; raising the version, vendoring the handbook's own release and `apply`
  follow by hand.

Not chosen: a smaller vendored release for repositories. The full release with its tools stays in every
repository, so each can audit itself offline.

### Consequences

* Good, because the core loses half of its lines and two fifths of its words, which leaves room for
  the repository's own `AGENTS.md`, and agents follow a short file more reliably.
* Good, because an improvement of the reference setup lands in one place, and an organisation's
  amendments hold only its own facts.
* Bad, because a rule outside the core is only followed when the agent reads the area file; the lines
  that say when are therefore part of the catalogue, and an organisation that sees a rule missed adds
  it to its core.
* Neutral, because a changed text of a pack raises no revision of its rule; the changelog names it.
