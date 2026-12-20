# Roadmap

Open Conventions is built privately and published only after it works in at least two
organisations. Each phase ends at a gate; the [decisions](decisions/README.md) record why the
project looks the way it does.

| Phase | Content | Gate | Status (2026-12-19) |
| --- | --- | --- | --- |
| 0 | Decisions, converter spike | Decisions taken, converter chosen, organisation created | done |
| 1 | Bases v0: specification, schemas, vocabulary, rule format, core tooling, Example Co | Example Co builds green with all three bases | in progress (steps 1–5 done; extension model, kit and pilot open) |
| 2 | Handbook: one tool, catalogue v0, pilots | Pilot organisation with unchanged `dist/` layout; consumers see only a minor update | open |
| 3 | Brand: pipeline, migration per brand | Pilot brand builds byte-identical; consumer update pull requests green | open |
| 4 | Design system: vocabulary v1, outputs, products one by one | Values per organisation decided; first product without own copies | open |
| 5 | Publication | Name, licences, community files, Pages, vulnerability reporting | open |

## Phase 1 in detail

1. Done: scaffold of every repository (Nix dev shell, `scripts/check`, REUSE, agent files).
2. Done: specification 0.1.0 and schemas v1 of the three bases; examples in the specification are
   validated against their schemas offline (`scripts/validate_examples.py`); independent review
   with all major findings fixed.
3. Done: core tooling, each with tests, its own `dist/` release and several independent review
   rounds.
   - `handbook-base`: `tools/oc_release.py` (manifest, `SHA256SUMS`, offline verification,
     refusal to replace foreign folders; vendored into the other bases with a checksum drift
     check), `tools/handbook.py` (`check`, `build`, `audit` with a conformance report) and a seed
     catalogue of nine rules in English and German.
   - `brand-base`: `tools/brand.py` (`check`, `build`) with the platform profile
     `profiles/web-2026.json`; shipped SVGs are re-serialised and may fetch nothing.
   - `design-system-base`: `tools/ds.py` (`check`, `build`, `install`) with Terrazzo 2.11.0,
     contrast in every permutation, brand tokens only from verified brand releases, CSS switchable
     by attribute and system setting, flat values and a catalogue page.
4. Done: Example Co in `examples/` with six repositories (handbook, brand, sub-brand, design
   system, a website with the embedded profile, an app with the separate releases), vendored
   through vendir directory sources; its build is the integration test, offline once Terrazzo is
   installed.
5. Done: independent reviews of steps 3 and 4, all findings fixed, local commits.
6. Open: the extension model and the kit ([decision 0021](decisions/0021-extension-model-and-kit.md)),
   in this order: `spec/extension-model.md` in `handbook-base`, referenced by every base; own
   packs, own locales and translations, a declaration per repository, own brand platform
   profiles; the kit of components (`component.toml`, delivery `reference` or `scaffold`).
   Also fix what Example Co found in the bases: `brand.py` does not verify its own vendored base;
   the required brand variants (symbol, colour, black and white) are not checked; `extensions.md`
   of a design system is not checked; the embedded profile reads `VERSION` from two places and
   does not say where embedded releases are built; `handbook-base` has no `VERSION` file like the
   other bases; titles of own areas cannot be translated.
   From the review of Example Co: releases of the bases and of organisations carry no licence
   texts or SPDX data, so a vendored release is not REUSE-compliant on its own; the audit takes a
   repository's name from its folder, which the declaration per repository should replace. To
   weigh while designing: own packs (the review judged them over-engineering while `applies_to` is
   informative) versus packs from third parties, such as a pack for schools that several schools
   share.
6b. Open: the adoption layer for agents ([decision 0024](decisions/0024-agents-first-adoption.md)):
   the skill `adopt-open-conventions`, `init` in every tool, uniform `--json` findings with hints,
   READMEs with the minimal path first.
6c. Open, decided 2026-12-20: a feature freeze until the pilot (no new extension points), then
   one overall review from four sides in parallel: adoption dry runs by fresh agents that get only
   the adoption skill (a fictional software company and a fictional association); an editorial
   review for people (readability, one terminology across the bases); an update exercise (0.1 to
   0.2 with a breaking change and its migration) together with conformance to the open standards;
   platform independence (without Nix, macOS and Windows, GitLab or Forgejo). Then the fixes.
6d. In progress: the fixes from the [overall review of 2026-12-20](reviews/2026-12-20-overall-review.md)
   (items G1–G9, H1–H7, B1–B5, D1–D6, P1–P2).
6e. In progress: the repository `common` ([decision 0026](decisions/0026-common-repository.md)).
7. Open: an early pilot. Move one small real handbook onto the bases on a branch, without
   merging, before the catalogue grows; adjust the bases to what the pilot shows. A fresh agent
   that gets only the adoption skill runs it.

## Phase 2 to 4 in short

- Phase 2: catalogue v0 from about 42 general rules plus 16 rules with parameters; then the
  one-time compaction of rule IDs with a mapping table
  ([decision 0019](decisions/0019-compact-rule-ids-once.md)); the emoji style as a parameter
  ([decision 0020](decisions/0020-emoji-style.md)); one handbook tool with switches
  instead of copies; pilots with small organisations first.
- Phase 3: brand pipeline adopted brand by brand; consumers move to `dist/**` plus `usage`.
- Phase 4: the vocabulary applied per organisation; products move to their design system one by
  one with a drift test.

## Phase 5 checklist

- [ ] Repositories public, GitHub Pages for schemas and documentation (Astro Starlight)
- [ ] Private vulnerability reporting enabled for every repository
- [ ] Code of conduct with a contact chosen by the owner
- [ ] Copyright holder line confirmed (`REUSE.toml`)
- [ ] Emoji style of the project's own pages decided ([decision 0020](decisions/0020-emoji-style.md))
- [ ] Release v0.1.0 of every base, then organisations switch vendir sources to Git tags
