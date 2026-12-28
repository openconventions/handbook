---
status: accepted
date: 2026-12-28
---

# After the publication

## Context and Problem Statement

The repositories are public since 2026-12-23. A review of all nine found that some rules we set for
ourselves had not caught up with that: the update service that decision 0036 ties to the publication
did not run, the gate linted no code although `CODE-3` asks for it, a release took its tool from the
neighbouring working copy, and an agent could have merged a pull request of a stranger.

## Considered Options

* Update service: Renovate with the components of our own kit, or pins raised by hand until version
  1.0
* Linters: only what finds mistakes, or also formatters for every language
* Release tool: the vendored copy, or the neighbouring repository `common`

## Decision Outcome

Chosen options: "Renovate with the components of our own kit", "only what finds mistakes" and "the
vendored copy".

* **Updates.** Renovate runs with the preset of this handbook and merges by itself what the preset
  allows, after a green gate. The security alerts of the platform are on in every repository.
* **Linters.** The shared `scripts/check` runs `nixfmt`, `shellcheck` and `ruff`, the last one with
  the rules that find mistakes. There is no formatter for Python and shell: it would rewrite about
  25,000 lines once and find nothing.
* **Releases.** Every repository with releases has `scripts/release`, which calls the vendored
  `oc_publish.py`; `common` calls its own.
* **Pull requests from outside.** An agent merges one only after the owner said so (amendment of
  `AGT-4`).
* **Review.** An independent review comes before a release of every repository, not only of the
  bases (amendment of `WORK-3`), because every base ships the code of `common`.
* **Tags and pins.** The platform refuses to move or delete a tag `v*` and to run an action that is
  not pinned to its commit. Secret scanning and push protection are on.

### Consequences

* Good, because the project follows its own standard where its adopters look first.
* Neutral, because an update of a vendored release still needs a person or an agent: `dist/` and the
  kit are built again with it.
* Bad, because pull requests of the update service come every week.
