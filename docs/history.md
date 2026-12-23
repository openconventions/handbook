# 📅 History

The finished steps of the [roadmap](roadmap.md), in the order they were done. The roadmap shows
the current state and what comes next; the [decisions](decisions/README.md) record why.

## 📦 Phase 1: bases v0

Gate: Example Co builds green with all three bases. Done on 2026-12-20.

1. Scaffold of every repository (Nix dev shell, `scripts/check`, REUSE, agent files).
2. Specification 0.1.0 and schemas v1 of the three bases; examples in the specification are
   validated against their schemas offline (`scripts/validate_examples.py`); independent review
   with all major findings fixed.
3. Core tooling, each with tests, its own `dist/` release and several independent review rounds.
   - `handbook-base`: `tools/oc_release.py` (manifest, `SHA256SUMS`, offline verification,
     refusal to replace foreign folders; vendored into the other bases with a checksum drift
     check), `tools/handbook.py` (`check`, `build`, `audit` with a conformance report) and a seed
     catalogue of nine rules in English and German.
   - `brand-base`: `tools/brand.py` (`check`, `build`) with the platform profile
     `profiles/web-2026.json`; shipped SVGs are re-serialised and may fetch nothing.
   - `design-system-base`: `tools/ds.py` (`check`, `build`, `install`) with Terrazzo 2.11.0,
     contrast in every permutation, brand tokens only from verified brand releases, CSS switchable
     by attribute and system setting, flat values and a catalogue page.
4. Example Co in `examples/` with six repositories (handbook, brand, sub-brand, design system, a
   website with the embedded profile, an app with the separate releases), vendored through vendir
   directory sources; its build is the integration test, offline once Terrazzo is installed.
5. Independent reviews of steps 3 and 4, all findings fixed, local commits.
6. From 2026-12-19 to 2026-12-20, each with independent reviews:
   - the extension model and the kit ([decisions 0021](decisions/0021-extension-model-and-kit.md)
     to [0023](decisions/0023-licences-of-organisation-texts-and-kit.md)): six steps for every base,
     kit components with `apply`, `repository.toml`, own locales and translations, own brand
     profiles and collections, licences travelling with every release;
   - the adoption layer for agents ([decision 0024](decisions/0024-agents-first-adoption.md)): the
     skill `adopt-open-conventions`, `init` in every tool, shared `--json` findings with hints;
   - a feature freeze and the overall review of 2026-12-20
     from five sides, with [decision 0025](decisions/0025-audience-language-and-field-packs.md),
     and all its fixes;
   - the repository `common` for the shared parts
     ([decision 0026](decisions/0026-common-repository.md)).
7. 2026-12-20: the pilot with a real organisation's handbook on an unmerged branch, by a fresh
   agent with only the adoption skill.
8. 2026-12-20: the gaps that pilot found (an organisation's own
   checks, migrating from an own handbook, levels and scope of existing rules, the size of the
   agents' core, one text for two audiences, and its friction list), with two security review
   rounds of the check runner: checks run only from the auditor's own release, isolated.
9. 2026-12-20: a second, independent pilot with another kind of organisation (German, handbook,
   brand and design system) on unmerged branches.
10. 2026-12-20: the fixes from the second pilot (its blockers,
    costly items and friction list), with
    [decisions 0027](decisions/0027-brand-roles-focus-and-repository-parameters.md) and
    [0028](decisions/0028-git-autonomy-levels.md), reviewed independently; Example Co green.
    Phase 1 is complete.

## 📚 Phase 2: handbook

Decided in [decision 0029](decisions/0029-phase-2-gate-catalogue-v0-and-reference-kit.md).

1. 2026-12-20: catalogue v0 in handbook-base, 73 rules in English and German: the general rules of
   the existing handbooks with parameters for what differs, the packs `governance` and
   `publishing` ([decision 0025](decisions/0025-audience-language-and-field-packs.md)), first `oss`
   and `data` rules, the emoji style as a parameter ([decision 0020](decisions/0020-emoji-style.md)),
   dense IDs ([decision 0019](decisions/0019-compact-rule-ids-once.md)); the seed IDs keep their
   meaning. `MUST` only for what agents may do, secrets and personal data; a short agents' core by
   default.
2. 2026-12-20: the reference kit, the reference implementation as optional kit components in the
   pack `reference` with checks that go with them, the delivery `fetched` for the Renovate preset,
   and the core check `no-secret-files`.
3. 2026-12-20: two independent reviews and a targeted re-review, every finding fixed; Example Co
   green.
4. 2026-12-20, on branches: the first organisation moved onto the bases, with two reviews and their
   fixes; of about 60 own rules 3 remain, with 17
   amendments. The gate is reached once the owner has tagged handbook-base, merged and tagged the
   organisation's handbook and moved its other repositories onto that tag.
5. 2026-12-20: no inheritance between handbooks
   ([decision 0030](decisions/0030-no-inheritance-between-handbooks.md)).
6. 2026-12-20, on branches: the second organisation moved (English, a product with a brand
   consumer), with reviews; it keeps no own rule, 30 amendments. Both moves wait for the owner's
   merges and tags.
7. 2026-12-20: the contracts before the first release
   ([decision 0031](decisions/0031-contracts-before-the-first-release.md)): amendments as files on
   every rule with a short line in the agents' core, explanations in `repository.toml` naming the
   checks they silence, schema clean-up, unused concepts removed, the owner's habits as parameters;
   the audit advises by default with `--strict` for a hard gate, light exceptions, and a threat
   model in the specification; both moves updated and reviewed.
8. Before publication, done so far: the specification split from the reference tools'
   documentation (`docs/reference-tool.md` in every base), the kit under CC0-1.0.

### Phase 2, finished (2026-12-21)

- Release 0.1.0 of `common`, `handbook-base`, `brand-base` and `design-system-base`, signed tags
  and GitHub releases, private until publication; the bases vendor each other from tags.
- The shared code moved to `common` (`oc_tools.py`), the handbook tool became a package, and the
  documentation of every repository follows one structure.
- Both moved organisations merged and tagged their handbooks as one major version with migration
  notes, and moved their other repositories onto that tag; their cross-audits are green.

### Phases 3 and 4, pilot (2026-12-21)

- The pilot organisation's brand moved onto brand-base 0.2.0 as a major release; its design
  system became a repository of its own on design-system-base 0.2.0 with the values the owner
  decided; its product consumes both, and screenshots before and after are pixel-identical.
- Before that, the bases dropped needless strictness (decision 0032): MUST rules and errors only
  where something breaks or harm follows.

### Phases 3 and 4, the other organisations (2026-12-22)

- handbook-base 0.5.0 made the handbooks leaner (decision 0033): a short agents' core, texts of the
  reference setup in the catalogue instead of in every handbook, one command for updates.
- Seven organisations finished: five brands and three design systems moved with them. An organisation
  without a product that shows its brand got no design system.
- The project got its own logo and colours (`brand`) and one look for the pages for people
  (decision 0034).
- The points collected during the moves went into one release of all bases: common 0.4.0,
  handbook-base 0.6.0, brand-base 0.3.0 and design-system-base 0.4.0. The common release tool
  published them, except for the examples, which have no release.
- The eighth organisation finished with its product, whose redesign had to come first. Its brand and
  design system moved with its handbook; before and after, 128 pages of the product look the same.

### The project follows its own handbook (2026-12-22)

- This handbook became a profile built with handbook-base (decision 0036), and the seven other
  repositories follow its release. The audit of all eight is green. One check gate serves them all.

### The last changes before publication (2026-12-22)

- A check of all bases, organisations and documents led to one more bundled release
  (decision 0037): common 0.5.0, handbook-base 0.7.0, brand-base 0.4.0 and design-system-base 0.5.0.
  The self-audit now really runs the checks of the kit.
- The project got a documentation website, built from the releases.

### What the project can stand behind (2026-12-23)

- Every rule and page was checked for its origin and its claims
  ([decision 0038](decisions/0038-what-the-project-can-stand-behind.md)): handbook-base 0.8.0,
  brand-base 0.5.0 and design-system-base 0.6.0.

### Trial runs (2026-12-23)

- An invented garden club by hand and an invented studio with an agent adopted the bases without
  Nix; two reviews read everything as strangers would ([decision
  0039](decisions/0039-trial-runs-before-the-publication.md)): common 0.5.1, handbook-base 0.9.0,
  brand-base 0.5.1 and design-system-base 0.6.1.

### Publication (2026-12-23)

- All nine repositories are public. The documentation website follows later.
