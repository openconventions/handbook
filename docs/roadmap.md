# Roadmap

Open Conventions is built privately and published only after it works in at least two
organisations. Each phase ends at a gate; the [decisions](decisions/README.md) record why the
project looks the way it does.

| Phase | Content | Gate | Status (2026-12-19) |
| --- | --- | --- | --- |
| 0 | Decisions, converter spike | Decisions taken, converter chosen, organisation created | done |
| 1 | Bases v0: specification, schemas, vocabulary, rule format, core tooling, Example Co | Example Co builds green with all three bases | in progress |
| 2 | Handbook: one tool, catalogue v0, pilots | Pilot organisation with unchanged `dist/` layout; consumers see only a minor update | open |
| 3 | Brand: pipeline, migration per brand | Pilot brand builds byte-identical; consumer update pull requests green | open |
| 4 | Design system: vocabulary v1, outputs, products one by one | Values per organisation decided; first product without own copies | open |
| 5 | Publication | Name, licences, community files, Pages, vulnerability reporting | open |

## Phase 1 in detail

1. Done: scaffold of every repository (Nix dev shell, `scripts/check`, REUSE, agent files).
2. Done: specification 0.1.0 and schemas v1 of the three bases; examples in the specification are
   validated against their schemas offline (`scripts/validate_examples.py`); independent review
   with all major findings fixed.
3. In progress: core tooling.
   - `handbook-base/tools/oc_release.py`: release manifest, `SHA256SUMS`, offline verification,
     deterministic ZIP (done, shared by all bases through `external/handbook-base/`).
   - `handbook-base/tools/handbook.py`: `check`, `build`, `audit`; a seed catalogue of about eight
     rules in English and German; the base's own `dist/`.
   - `brand-base/tools/brand.py`: `check`, `build` with the platform profile `profiles/web-2026.json`.
   - `design-system-base/tools/ds.py`: `check`, `build` with Terrazzo, contrast per permutation,
     flat values, catalogue page.
4. Open: Example Co in `examples/` (handbook profile, brand with a sub-brand, design system with
   light, dark and high contrast, a website with the embedded profile), consuming the bases'
   `dist/` through vendir directory sources until the repositories are published; its build is the
   integration test.
5. Open: independent review of steps 3 and 4, then local commits.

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
