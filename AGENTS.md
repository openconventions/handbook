# AGENTS.md – handbook

Read `.agents/handbook.md` first: it is the handbook of the Open Conventions project. This repository
builds it with handbook-base and follows its own build. It also holds the
[decisions](docs/decisions/README.md) and the [roadmap](docs/roadmap.md) of the project; read both
before you change a base.

@.agents/handbook.md

## Commands

- `scripts/check` – the check gate, inside the Nix dev shell: licences, EditorConfig, Markdown, links,
  typos, then the vendored releases, the profile, `dist/`, the kit and the audit of this repository.
- `python3 external/handbook-base/tools/handbook.py build .` – renews `dist/` after a change to
  `handbook.toml`, `exceptions.toml`, `rules/`, `amend/`, `VERSION` or `CHANGELOG.md`; then
  `vendir sync` and `python3 external/handbook-base/tools/handbook.py apply .`.
- `scripts/release` – makes the release of the version in `VERSION` after the gate; `--dry-run`
  tries it, and only `--publish` pushes the tag and publishes.
- `scripts/check-links` – requests every outside link in the pages of all repositories (network);
  the workflow `links` runs it every week.
- A new repository of the project starts with `handbook.py init-repository` and
  `handbook.py apply`; it copies `scripts/check` from here, which is the same file in every
  repository.

## Changing the handbook

- Never edit `dist/` or `external/` by hand; change the sources and build again.
- A detail of a catalogue rule is an amendment (`amend/<ID>.en.md`). An own rule (`rules/oc/`) is
  only for what the catalogue lacks because it concerns making conventions; a rule that would help
  other organisations belongs in the catalogue of handbook-base.
- The handbook is built from a released handbook-base, never from its working state
  ([decision 0036](docs/decisions/0036-the-project-follows-its-own-handbook.md)).

## Working across the repositories

- **Dependency order**: `common` → `handbook-base`, `brand-base` → `design-system-base` →
  `examples`; design-system-base vendors the release of brand-base to check brand releases. The
  bases vendor each other from release tags (`vendir.yml`), Example Co from the neighbours'
  `dist/` folders, so it tests the unreleased state. To change `common` (or brand-base for
  design-system-base): point the consumer's `vendir.yml` at `../<name>/dist` for the work, run
  `vendir sync`, `scripts/build` and the gates in dependency order (the gate then compares
  `external/` with the neighbour's `dist/`), release the changed base, pin the consumers to the new
  tag, and finally re-sync and rebuild Example Co (`scripts/sync`, `scripts/build`) and run its gate.
- **The handbook** comes last: after a release of handbook-base, raise its tag here, release the
  handbook and pin it in the other repositories.
- **The brand** of the project is the repository `brand`, built with brand-base. The other
  repositories vendor the logo from its release tag into `external/brand/` (`.github` into
  `profile/external/brand/`), only for their pages; no `dist/` of a base contains it, so nothing
  above waits for brand.
- **The website** is the repository `openconventions.github.io`. It takes its pages from the releases
  of the bases, so raise their tags in its `vendir.yml` after a release; it writes no text of its own.
- **Gates**: decide on the real exit code of `nix develop --command scripts/check`, never on the
  last line of piped output. Run `git add -N` for new files before it, as Nix sees only what Git
  knows; a `path:` flake would copy ignored files such as `.env` into the Nix store. Run heavy gates
  one at a time.
- **Pilots** in an organisation's repositories run on branches `wip/open-conventions-pilot`, are never
  merged, and report outside the repositories (`../_private/`), with a neutral line in
  `docs/history.md`.

## Deviations from the handbook

Deviations of the whole project are in `exceptions.toml`, those of this repository in
`repository.toml`.
