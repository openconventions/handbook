# Roadmap

Open Conventions is built privately and published only after it works in at least two
organisations. Each phase ends at a gate; the [decisions](decisions/README.md) record why the
project looks the way it does.

| Phase | Content | Gate | Status (2026-12-20) |
| --- | --- | --- | --- |
| 0 | Decisions, converter spike | Decisions taken, converter chosen, organisation created | done |
| 1 | Bases v0: specification, schemas, vocabulary, rule format, core tooling, Example Co | Example Co builds green with all three bases | done (2026-12-20) |
| 2 | Handbook: catalogue v0, reference kit, first move | One organisation moved, all its repositories audit green, the move documented as one major with migration notes ([decision 0029](decisions/0029-phase-2-gate-catalogue-v0-and-reference-kit.md)) | in progress |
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
6. Done (2026-12-19 to 2026-12-20), each with independent reviews:
   - the extension model and the kit ([decisions 0021](decisions/0021-extension-model-and-kit.md)
     to [0023](decisions/0023-licences-of-organisation-texts-and-kit.md)): six steps for every base,
     kit components with `apply`, `repository.toml`, own locales and translations, own brand
     profiles and collections, licences travelling with every release;
   - the adoption layer for agents ([decision 0024](decisions/0024-agents-first-adoption.md)): the
     skill `adopt-open-conventions`, `init` in every tool, shared `--json` findings with hints;
   - a feature freeze and the [overall review of 2026-12-20](reviews/2026-12-20-overall-review.md)
     from five sides, with [decision 0025](decisions/0025-audience-language-and-field-packs.md),
     and all its fixes;
   - the repository `common` for the shared parts
     ([decision 0026](decisions/0026-common-repository.md)).
7. Done (2026-12-20): the pilot with a real organisation's handbook on an unmerged branch,
   by a fresh agent with only the adoption skill ([pilot](reviews/2026-12-20-pilot.md)).
8. Done (2026-12-20): the gaps the pilot found (K1–K5 and the friction list), with two security
   review rounds of the check runner: checks run only from the auditor's own release, isolated.
9. Done (2026-12-20): a second, independent pilot with another kind of organisation (German,
   handbook, brand and design system) on unmerged branches ([pilot 2](reviews/2026-12-20-pilot-2.md)).
10. Done (2026-12-20): the fixes from the second pilot (Q1–Q13 and the friction list), with
    [decisions 0027](decisions/0027-brand-roles-focus-and-repository-parameters.md) and
    [0028](decisions/0028-git-autonomy-levels.md), reviewed independently; Example Co green.
    Phase 1 is complete.

## Phase 2 in detail

Decided in [decision 0029](decisions/0029-phase-2-gate-catalogue-v0-and-reference-kit.md).

1. Done (2026-12-20): catalogue v0 in handbook-base, 73 rules in English and German: the general
   rules of the existing handbooks with parameters for what differs, the packs `governance` and
   `publishing` ([decision 0025](decisions/0025-audience-language-and-field-packs.md)), first `oss`
   and `data` rules, the emoji style as a parameter ([decision 0020](decisions/0020-emoji-style.md)),
   dense IDs ([decision 0019](decisions/0019-compact-rule-ids-once.md)); the seed IDs keep their
   meaning. `MUST` only for what agents may do, secrets and personal data; a short agents' core by
   default.
2. Done (2026-12-20): the reference kit, the reference implementation as optional kit components in
   the pack `reference` with checks that go with them, the delivery `fetched` for the Renovate
   preset, and the core check `no-secret-files`.
3. Done (2026-12-20): two independent reviews and a targeted re-review, every finding fixed;
   Example Co green.
4. Done on branches (2026-12-20): the first organisation moved onto the bases, with two reviews and
   their fixes ([first move](reviews/2026-12-20-first-move.md)); of about 60 own rules 3 remain,
   with 17 amendments. The gate is reached once the owner has tagged handbook-base, merged and
   tagged the organisation's handbook and moved its other repositories onto that tag.
5. Done (2026-12-20): no inheritance between handbooks
   ([decision 0030](decisions/0030-no-inheritance-between-handbooks.md)).
6. Done on branches (2026-12-20): the second organisation moved (English, a product with a brand
   consumer), with reviews; it keeps no own rule, 30 amendments. Both moves wait for the owner's
   merges and tags.
7. Done (2026-12-20): the contracts before the first release
   ([decision 0031](decisions/0031-contracts-before-the-first-release.md)): amendments as files on
   every rule with a short line in the agents' core, explanations in `repository.toml` naming the
   checks they silence, schema clean-up, unused concepts removed, the owner's habits as parameters;
   the audit advises by default with `--strict` for a hard gate, light exceptions, and a threat
   model in the specification; both moves updated and reviewed.
8. In progress: before publication. Done: the specification split from the reference tools'
   documentation (`docs/reference-tool.md` in every base), the kit under CC0-1.0. Open: shared code
   in `common` with the handbook tool as a package; checks of platform settings and of references
   between repositories; an adopter outside the owner's stack.

## Phase 3 and 4 in short

- Phase 3: brand pipeline adopted brand by brand; consumers move to `dist/**` plus `usage`.
- Phase 4: the vocabulary applied per organisation; products move to their design system one by
  one with a drift test.

## Phase 5 checklist

- [ ] Repositories public, GitHub Pages for schemas and documentation (Astro Starlight)
- [ ] Private vulnerability reporting enabled for every repository
- [ ] Code of conduct with a contact chosen by the owner
- [ ] Copyright holder line confirmed (`REUSE.toml`)
- [ ] Emoji style of the project's own pages decided ([decision 0020](decisions/0020-emoji-style.md))
- [ ] An adopter outside the owner's stack (no Nix, not the owner's agent, preferably not
  software) green ([decision 0031](decisions/0031-contracts-before-the-first-release.md))
- [ ] Release v0.1.0 of every base, then organisations switch vendir sources to Git tags
