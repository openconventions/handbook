---
status: accepted
date: 2026-12-22
---

# Guided emojis and one look for the pages for people

## Context and Problem Statement

[Decision 0020](0020-emoji-style.md) let Open Conventions write without emojis for now and left
open whether its pages for people get them before publication. Since then the project has a logo and
colours of its own, in the repository `brand` that [decision 0002](0002-repositories.md) foresaw.
The entry pages are long, each has another order, and nothing shows that they belong together.

## Considered Options

For emojis:

* None, as before
* `guided` on pages for people, with one legend

For the look:

* Each repository on its own
* One head and one order of sections in every README, with the logo

For the logo in a repository:

* A link to the file in the repository `brand`
* The files vendored from a release of `brand`, outside the release of the repository

## Decision Outcome

Chosen options: "`guided` on pages for people, with one legend", "One head and one order of sections
in every README" and "The files vendored from a release of `brand`", because fixed signposts and
short pages are quicker to scan, readers recognise the project in every repository, and an image in
a private repository does not load on the page of another one, while a copy works in every case.

* **Emojis.** The organisation profile, READMEs, contribution and security notes, the roadmap and
  pages in `docs/` use `guided`: one emoji in the title where no logo stands above it, one in every
  second-level heading, otherwise only in table cells and list items. Each has one meaning, from the
  legend in [the look of our pages](../look.md). Specifications, rules, schemas, files for agents,
  rights and licences, code, commit messages, changelogs, decisions and reviews stay without.
* **Look.** Every README starts with the logo for light and dark pages, the name, what it is, for
  whom, and a line of links; its sections follow one order. Details move to `docs/` or to the
  specification.
* **Brand.** `brand` is a repository of the project, built with brand-base. The other repositories
  vendor the two logo files, the manifest and the licence from its release tag, only for their
  pages. They are no part of the `dist/` of a base, so brand depends on brand-base and no base
  depends on brand.
* **Only for this project.** The look binds no organisation that adopts a base; each has its own.

This settles what decision 0020 left open for the project's own pages, and replaces its sentence
that public repositories always use `none` for them. The rule `DOC-3` of the catalogue still says so
for every organisation; the next bundled release loosens it, so that each organisation chooses.

### Consequences

* Good, because every repository says on its first screen what it is, for whom and how to start.
* Good, because the look changes in one place, and the logo updates like any vendored release.
* Bad, because screen readers read every emoji aloud, which is why there is one per heading and none
  in running text.
* Bad, because an emoji changes the link of its heading; links from outside to old headings break
  once, before publication.
