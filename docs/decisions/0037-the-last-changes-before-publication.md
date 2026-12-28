---
status: "accepted; "below 1.0" means the bases, not `brand`"
date: 2026-12-22
---

# The last changes before publication

## Context and Problem Statement

Once the repositories are public, every change of a name or a format costs people we do not know.
Before that, we checked all bases, all eight organisations and every document once more. The check
found a self-audit that skipped the checks of the kit and still reported success, names that meant
different things in different bases, fields that nobody used, and rules that most organisations had
extended in the same way.

## Considered Options

* One bundled release of every base with all changes that break something, before the publication
* Only fix the mistakes now and change names later, with a period in which both work
* A new repository for what handbooks have in common

## Decision Outcome

Chosen option: "One bundled release of every base with all changes that break something, before the
publication", because today eight known organisations have to follow, and later nobody knows how
many. A new repository is not needed: what handbooks have in common belongs in the catalogue.

* **Names.** `release` is the name of a release, `<owner>/<repository>`, in every base. `name` is the
  name that people read.
* **Producers are strict, consumers are tolerant.** A base checks its own files strictly, but ignores
  unknown fields in the release of another base. A newer minor version is a warning, a newer major
  version an error. So one base can be released without breaking the others.
* **The rules for AI agents are a pack of their own**, `agents`. An organisation that only wants rules
  for people leaves it out.
* **What at least half of the organisations added moves into the base**: whether agents may deploy or
  read user data, a legend of emojis, pages about creating a repository, and a skill for the
  maintenance of dependencies.
* **What nobody used goes**: the template for decision records, `kit.strict` and several fields.
* **The rules name no products.** The pack `reference` says how our reference setup follows them.
* **The versions stay below 1.0** until an organisation outside the owner's own ones uses the bases.
* **The documentation website** is a repository of its own, `openconventions.github.io`. It takes its
  text from the releases and writes none itself. It also serves the schemas at their addresses.

### Consequences

* Good, because newcomers meet fewer words and fewer fields, and the self-audit tells the truth.
* Bad, because all eight organisations have to change their profile once more.
