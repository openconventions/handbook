# AGENTS.md – handbook

The handbook of the Open Conventions project itself: how the project works, its
[decisions](docs/decisions/README.md) and its [roadmap](docs/roadmap.md). Every agent working on
any Open Conventions repository reads the roadmap and the decisions first. The bases
(`handbook-base`, `brand-base`, `design-system-base`) contain only what organisations adopt;
project management never goes there.

## Commands

- `scripts/check` – the check gate (licences, EditorConfig, Markdown, links, typos) inside the Nix
  dev shell.

## How to work on Open Conventions

- **Best practice with sources.** Before proposing a format, tool or rule, check its current state
  with sources (version, maintenance, licence, nixpkgs availability) and build on open standards
  ([decision 0004](docs/decisions/0004-open-standards.md)).
- **Pragmatic.** State what must hold, leave how strictly to each organisation; MUST only where
  something is clearly harmful otherwise ([decision 0017](docs/decisions/0017-pragmatism.md)).
- **Extensible, then general.** Check every concept for assumptions that fit only one field,
  language or organisation, and above all for whether organisations can extend it in a registered
  place ([decision 0021](docs/decisions/0021-extension-model-and-kit.md)); add an extension point
  where best practice and a plausible use call for one, and say so where it would be
  over-engineering.
- **Outcomes, not tools.** Requirements name results; GitHub, Nix, vendir, Renovate and Terrazzo
  are the reference implementation ([decision 0005](docs/decisions/0005-reference-implementation.md)).
- **Consistent across bases.** Own additions use `X-`/`x-`; schemas are versioned contracts with
  stable `$id`s; every repository uses the same scaffold, gate and release library.
- **Verified.** `scripts/check` green in every touched repository; examples in specifications
  carry `<!-- validate: <schema> -->`; an independent review by a fresh agent before commits.
- **Recorded.** A decision that changes the project gets a new file in `docs/decisions/` (MADR,
  never rewritten, superseded by a new one); `docs/roadmap.md` shows the current state and the next
  steps; finished steps move to `docs/history.md`.
- **Neutral.** Never name a real organisation, person or customer in any Open Conventions
  repository; examples use "Example Co" and `example.com`. Open standards, platforms and reference
  tools may be named. Material about the owner's own organisations lives outside all repositories
  in `../_private/`.
- **One look.** Pages for people follow [the look of our pages](docs/look.md): the head and order
  of a README, the logo and the emojis with their meaning; files for agents, specifications and
  rules carry no emojis ([decision 0034](docs/decisions/0034-guided-emojis-and-one-look.md)).
- **German texts** (translations, locales) use the generic masculine for people ("Designer",
  "Mitarbeiter"), without gender characters.
- **The owner decides** publication (making repositories public) and anything outside these
  repositories; agents commit, push, merge, tag and release in them (owner's instruction of
  2026-12-20).

## Working across the repositories

- **Dependency order**: `common` → `handbook-base`, `brand-base` → `design-system-base` →
  `examples`; design-system-base vendors the release of brand-base to check brand releases. The
  bases vendor each other from release tags (`vendir.yml`), Example Co from the neighbours'
  `dist/` folders, so it tests the unreleased state. To change `common` (or brand-base for
  design-system-base): point the consumer's `vendir.yml` at `../<name>/dist` for the work, run
  `vendir sync`, `scripts/build` and the gates in dependency order (the gate then compares
  `external/` with the neighbour's `dist/`), release the changed base (`## [X.Y.Z]` in its
  changelog, signed tag, GitHub release), pin the consumers to the new tag, and finally re-sync
  and rebuild Example Co (`scripts/sync`, `scripts/build`) and run its gate.
- **The brand** of the project is the repository `brand`, built with brand-base. The other
  repositories vendor the logo from its release tag into `external/brand/` (`.github` into
  `profile/external/brand/`), only for their pages; no `dist/` of a base contains it, so nothing
  above waits for brand.
- **Release cadence**: collect changes under "Unreleased" and release them together, about once a
  month at most; every release is work in every organisation and its repositories. A security fix
  is released at once ([decision 0033](docs/decisions/0033-short-core-pack-texts-and-calm-updates.md)).
- **Gates**: decide on the real exit code of `nix develop path:$PWD --command scripts/check`,
  never on the last line of piped output. Run heavy gates one at a time.
- **Commits**: signed, after `gitleaks git --staged --redact --no-banner`; in the owner's
  organisation repositories check the author identity first.
- **Reviews**: a fresh agent with the `review-findings` skill and the code, not the conclusion;
  security-relevant parts (SVG and office safety, the check runner, resolver sources) get a
  targeted re-review after fixes; stop when only edge cases of a documented threat model remain,
  and write that threat model into the specification.
- **Pilots** run on branches `wip/open-conventions-pilot` in worktrees
  `<repo>/.claude/worktrees/open-conventions-pilot`, committed locally, never merged; their reports
  live outside the repositories (`../_private/`), a neutral summary in `docs/reviews/`.
- **New repositories**: `scripts/scaffold.py <root> <repo>` writes the shared scaffold for one
  named repository; compare the result with an existing repository, which may have moved on.
- **The concept document** on claude.ai is the history up to decision 0016; this repository's
  decisions and roadmap are authoritative.

## Later

Once `handbook-base` can build handbooks, this repository becomes a profile (`handbook.toml`)
built with it, like any other organisation's handbook.
