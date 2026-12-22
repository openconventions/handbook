# Roadmap

As of 2026-12-21.

Open Conventions is built privately and published only after it works in at least two
organisations. Each phase ends at a gate. The finished steps are in the [history](history.md); the
[decisions](decisions/README.md) record why the project looks the way it does.

| Phase | Content | Gate | Status |
| --- | --- | --- | --- |
| 0 | Decisions, converter spike | Decisions taken, converter chosen, organisation created | done |
| 1 | Bases v0: specification, schemas, vocabulary, rule format, core tooling, Example Co | Example Co builds green with all three bases | done |
| 2 | Handbook: catalogue v0, reference kit, first move | One organisation moved, all its repositories audit green, the move documented as one major with migration notes ([decision 0029](decisions/0029-phase-2-gate-catalogue-v0-and-reference-kit.md)) | done |
| 3 | Brand: pipeline, migration per brand | The pilot brand moved onto brand-base and released; its consumers updated and green ([decision 0032](decisions/0032-phase-3-gate-and-less-ceremony-in-the-bases.md)) | done |
| 4 | Design system: vocabulary v1, outputs, products one by one | Values per organisation decided; first product without own copies | done |
| 5 | Publication | Name, licences, community files, Pages, vulnerability reporting | open |

## Now

Phases 2 to 4 are done. Seven organisations moved their handbooks onto handbook-base. The pilot
organisation also moved its brand onto brand-base and its design system onto design-system-base,
in a repository of its own, and its product consumes both without own copies of the values
([history](history.md)).

Next: one bundled release makes the handbooks leaner before anyone else moves
([decision 0033](decisions/0033-short-core-pack-texts-and-calm-updates.md)): a short agents' core,
texts of the reference setup in the catalogue instead of in every handbook, and one command for
updates. Then the brands and design systems of the other organisations move, one organisation at a
time; finally this project handbook becomes a profile built with handbook-base.

What remains before publication:

- [ ] Checks of platform settings and of references between repositories
- [ ] An adopter outside the owner's stack (no Nix, not the owner's agent, preferably not
  software) green ([decision 0031](decisions/0031-contracts-before-the-first-release.md))

## Next

- Phase 3: the brand pipeline, adopted brand by brand; consumers move to `dist/**` plus `usage`.
  The bases keep MUST and errors for what breaks or harms without them, everything else is a
  recommendation or a warning ([decision 0032](decisions/0032-phase-3-gate-and-less-ceremony-in-the-bases.md)).
- Phase 4: the vocabulary applied per organisation; products move to their design system one by
  one with a drift test.

## Later

- A shared tool for release notes (tag from `VERSION`, notes from the changelog section, the
  archive from `dist/`), once a second organisation needs one besides the bases.

## Phase 5 checklist

- [ ] Repositories public, GitHub Pages for schemas and documentation (Astro Starlight)
- [ ] Private vulnerability reporting enabled for every repository
- [ ] Code of conduct with a contact chosen by the owner
- [ ] Copyright holder line confirmed (`REUSE.toml`)
- [ ] Emoji style of the project's own pages decided ([decision 0020](decisions/0020-emoji-style.md))
- [ ] Release v0.1.0 of every base, then organisations switch vendir sources to Git tags
