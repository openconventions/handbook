---
status: accepted
date: 2026-12-23
---

# What the project can stand behind

## Context and Problem Statement

Before the publication we asked of every rule and page: where does it come from, is it true, and can
the project stand behind it? 62 of the 72 rules come from the handbooks of real organisations. The
other ten were written for fields that Open Conventions wants to reach. Some reasons claimed more
than we can show, one page promised an answer within seven days that nobody had agreed to, and no
page said that most of this work was written by AI agents.

## Considered Options

* Publish as it is and correct what readers find
* Correct it before, and leave out or mark what nobody has tried
* Keep only the rules that come from real organisations

## Decision Outcome

Chosen option: "Correct it before, and leave out or mark what nobody has tried", because trust in a
standard is lost on the first false sentence. Keeping only proven rules would drop the pack
`publishing`, which five organisations use by now.

* **Untried rules.** The pack `research-data` goes until a research group uses it. The pack
  `governance` stays, since a club or a school needs it first, and says that nobody has tried it.
* **Reasons** say only what we can show. A reason that is a guess is worded as one.
* **Written with AI.** The profile of the organisation says so, that people answer for what is
  published, and that agents make the releases on the owner's standing instruction. Contributions
  written with AI are welcome when their sender says so and understands them.
* **People stay responsible.** An agent may review the work of another agent (WORK-3), but a person
  answers for what is taken over. At the default `git_autonomy`, an agent pushes only when told to.
* **Rights of agents.** Real user data is closed to agents by default, as seven of eight
  organisations had chosen. Two values that several organisations had written by hand are now
  parameters: deploying only outside production, and no exceptions for single repositories.
* **No promises for the owner.** `SECURITY.md` names no response time. There is no code of conduct
  while only the maintainers take part (OSS-2). Should one come, it names no contact address and
  points to the reporting of the platform.
* **The copyright line** stays "2026 Open Conventions contributors".
* **No legal advice.** Pages and rules that touch the law say so.
* **Opinions we keep**, because they have a reason and can be left with one: no rebase merges, shared
  parts as committed copies, automatic small updates, a local gate before CI, and design tokens
  without the names `primary`, `secondary`, `accent` and `error`.
* **Repositories.** No new one. This repository loses its internal review reports; the
  [history](../history.md) says what they led to.

### Consequences

* Good, because every sentence that a reader checks should hold.
* Bad, because three rules keep an ID that nobody can use any more.
