# Changelog

All notable changes to this repository are documented here. The format follows
[Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.5.0] - 2026-12-28

What a review of all repositories found.

### Added

- [Decision 0040](docs/decisions/0040-after-the-publication.md): what changes after the publication.
- An amendment of AGT-4: an agent merges a pull request from outside only after the owner said so.
- The Renovate components of the kit, with the preset the repositories extend.
- `scripts/release` makes the release with the vendored release tool, and the workflow `links`
  requests every outside link of the project once a week.

### Changed

- Built with handbook-base 0.10.0. Repositories take over the new deny rules of the kit for Claude
  Code by hand.
- WORK-3: an independent review comes before a release of every repository, not only of a base, and
  the release library, the release tool and the kit get a second look too.
- The gate lints Nix, shell and Python (CODE-3). Two explanations are new, CODE-3 and DOC-6, and the
  one for DEP-1 is gone, because the update service runs now.
- Older decisions name the later ones that changed them, in the index and in the record itself.

## [0.4.0] - 2026-12-23

### Added

- [Decision 0039](docs/decisions/0039-trial-runs-before-the-publication.md): trial runs before the
  publication.

### Changed

- Built with handbook-base 0.9.0.
- The roadmap and the deviations read right in public: who uses the bases so far, and what comes
  next.

## [0.3.0] - 2026-12-23

### Added

- [Decision 0038](docs/decisions/0038-what-the-project-can-stand-behind.md): what the project can stand
  behind.

### Changed

- Built with handbook-base 0.8.0.
- WORK-3 and the exception for AGT-4 say what happens: an independent review comes before every release
  that is more than a correction.

### Removed

- The internal review reports in `docs/reviews/`.

## [0.2.0] - 2026-12-22

### Migration

- A repository that audits itself with this release now also runs the checks of the kit. Fix what
  they find, or explain the rule in `repository.toml`.
- `.editorconfig` belongs to the repository: replace a link into `external/handbook/` by a copy.

### Added

- The pack `agents`, which holds the rules for AI agents since handbook-base 0.7.0.
- Pages about creating a repository.
- [Decision 0037](docs/decisions/0037-the-last-changes-before-publication.md): the last changes before
  publication.

### Changed

- Built with handbook-base 0.7.0.

## [0.1.1] - 2026-12-22

### Changed

- `scripts/check` is one file for every repository of the project: it leaves out vendored and
  generated files everywhere and checks that the repository follows the handbook.
- The template for decision records is no longer delivered, because decisions of the project are only
  in this repository.

### Removed

- `scripts/scaffold.py`: every repository exists by now, and the handbook tool starts a new one.

## [0.1.0] - 2026-12-22

The first release. The handbook of the project is built with handbook-base 0.6.0 and vendored by the
project's repositories.

### Added

- The handbook as a profile: packs `core`, `software`, `release`, `oss`, `brand` and `reference`, four
  own rules (`X-OC-1` to `X-OC-4`) and amendments with what is particular to this project (decision
  0036).
- Repository scaffold: dev shell, check gate, licences (REUSE), agent instructions.
- Decisions 0001 to 0028 (MADR), the roadmap and the working agreements for agents.

### Changed

- The roadmap shows only the current state, what comes next and the publication checklist; the
  finished steps of phases 1 and 2 moved to `docs/history.md`.
- `README.md` points people to the contribution guide and agents to `AGENTS.md`, links the reviews
  and this changelog and states the licences.
- `AGENTS.md` says that organisations adopt the bases, not inherit them (decision 0030).
- Decision 0032: the gate of phase 3 is a brand moved onto brand-base and released with its
  consumers green, no longer a byte-identical build; the bases keep MUST and errors only for what
  breaks or harms without them. The roadmap shows the new gate and a shared release-notes tool for
  later.
- Decision 0033: a short agents' core with a mark for core rules (changes part of decision 0031),
  texts of packs in the catalogue instead of repeated amendments (confirms decision 0030), and
  bundled releases with one update command. `AGENTS.md` names the release cadence, and the roadmap
  says that seven organisations moved their handbooks.
- Decision 0034: guided emojis on pages for people, one look for every README, and the repository
  `brand`, whose logo the others vendor. `docs/look.md` holds the look and the legend; the README,
  the roadmap, the history and the index of the decisions follow it.
