# AGENTS.md – handbook

The handbook of the Open Conventions project itself: how the project works, its
[decisions](docs/decisions/README.md) and its [roadmap](docs/roadmap.md). Every agent working on
any Open Conventions repository reads the roadmap and the decisions first. The bases
(`handbook-base`, `brand-base`, `design-system-base`) contain only what organisations inherit;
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
  steps.
- **Neutral.** Never name a real organisation, person or customer in any Open Conventions
  repository; examples use "Example Co" and `example.com`. Open standards, platforms and reference
  tools may be named. Material about the owner's own organisations lives outside all repositories
  in `../_private/`.
- **German texts** (translations, locales) use the generic masculine for people ("Designer",
  "Mitarbeiter"), without gender characters.
- **The owner decides** publishing, pushing, tagging and anything with outside effect; commit only
  on the owner's instruction.

## Later

Once `handbook-base` can build handbooks, this repository becomes a profile (`handbook.toml`)
built with it, like any other organisation's handbook.
