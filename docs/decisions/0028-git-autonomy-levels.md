---
status: accepted
date: 2026-12-20
---

# Five levels of Git autonomy

## Context and Problem Statement

[Decision 0010](0010-agent-permissions.md) set the levels `propose`, `local`, `branch` and `merge`.
Two pilots showed that `propose` was read both as "changes no files" and as "changes files but
does not commit", and that people without Git experience need exactly the second: the agent edits,
a person looks at the change and takes it over.

## Considered Options

* Four levels, `propose` changes files but does not commit
* Four levels, `propose` changes no files
* Five levels, with `edit` between `propose` and `local`

## Decision Outcome

Chosen option: "Five levels, with `edit` between `propose` and `local`", because both readings
have a real use and one word for each keeps the rule unambiguous.

* `propose`: the agent suggests changes and changes no files.
* `edit`: the agent changes files in the working tree and does not commit; the operator reviews and
  takes them over.
* `local`: the agent also commits locally; pushing needs an instruction.
* `branch`: the agent also pushes its own branches and opens pull or merge requests.
* `merge`: the agent also merges once the required checks are green.

The default stays `local`. The levels are ordered from `merge` (loosest) to `propose` (strictest),
so a repository may choose a stricter level than its organisation without a deviation
([decision 0027](0027-brand-roles-focus-and-repository-parameters.md)). Pushing a version tag is
publishing a release and needs the operator's explicit instruction at every level.

### Consequences

* Good, because organisations without Git experience get a level that fits how they work.
* Neutral, because this refines decision 0010, which stays valid otherwise.
