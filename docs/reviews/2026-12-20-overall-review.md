# Overall review of 2026-12-20

Five independent reviews before the pilot: two adoption dry runs by fresh agents with only the
adoption skill (a software company with three repositories, a rowing club with one repository in
German), an editorial review for people, an update exercise with conformance to the open
standards, and a platform review. Decisions taken from them:
[0025](../decisions/0025-audience-language-and-field-packs.md). Both dry runs reached the
definition of done; nothing blocked them.

This list is the work package of roadmap step 6d. Each item names the base it belongs to.

## All bases

- **G1 One glossary** in `handbook-base/spec/glossary.md`, linked by every base. One meaning per
  word: the placement `separate`/`embedded` is no "profile"; "kind" always qualified (repository
  kind, component kind, asset kind, collection kind); kit component versus UI component; mode,
  modifier, context and permutation; surface and context in brand-base versus design-system-base;
  variant.
- **G2 People first**: each README says who it is for and what one gets, then a short manual path
  (decision 0025), then the agent path and the minimal commands, then optional extension points.
- **G3 One authoritative place per statement**: the findings format and exit codes only in
  `handbook-base/spec/tooling.md`; the one-repository layout only in the skill's
  `one-repository.md`; the others link.
- **G4 Releases carry their documentation**: `dist/` of every base holds `VERSION`,
  `CHANGELOG.md` and `spec/`; the skill and hints link into the vendored release, not to
  `blob/main`; a "Migration" section in the CHANGELOG is required for every major.
- **G5 Organisations' releases have a CHANGELOG** (`releases.md` already says MUST): every `init`
  writes `CHANGELOG.md`; the build checks that `VERSION` has an entry.
- **G6 Windows**: `oc_release.verify` does not check the executable bit on Windows; every text file
  is written with `\n` line endings (`newline="\n"`); stdout and subprocesses use UTF-8; every
  `init` writes `.gitattributes` (`* text=auto eol=lf`); `ds.py` finds `npm.cmd` and passes file
  URIs to Terrazzo; documentation for symbolic links (Developer Mode, `core.symlinks`, WSL) and a
  hint when a link arrived as a text file.
- **G7 Requirements stated**: Python 3.11+ with `jsonschema` 4.18 or later, Node 20.12 or later,
  the librsvg and cairo versions for byte-identical PDFs; named in README and skill.
- **G8 SemVer patterns** without leading zeros everywhere (manifest, handbook, identity schemas,
  `brand.py`), like `ds.py`.
- **G9 Paths in findings** relative where possible.

## handbook-base

- **H1 Own rules in the handbook language** (decision 0025): own `X-` rules are canonical in the
  profile language; `init`, `init-repository`, generated `AGENTS.md`/`README.md` text and the
  conformance report follow the handbook language through the locales.
- **H2 Field-neutral core**: wording and examples of `PRE-1`, `AGT-3`, `AGT-4`, `SEC-2`, `SEC-4`,
  `DOC-5`, `DOC-7` for every field (members and minutes besides customers and code); one term
  for the operator's order in `AGT-4`; German translations: "anweist", "Entscheidungsnotiz",
  "Minor-Updates", area titles, fewer anglicisms.
- **H3 The skill after the dry runs**: one-repository path complete and correct; topology rule
  ("separate always means its own repository"); `--dark`, `--release`, `--css-prefix` in the
  examples; `directory:` sources for local releases; visibility and fonts in the questions; where
  audit artefacts go; Dependabot does not update vendir sources (Renovate's vendir manager or a
  scheduled job); a recipe without vendir (copy `dist/`, keep executable bits, `verify`); skill
  folders per agent (`.agents/skills`, `.claude/skills`); neutral temporary paths; the update
  section: bump `VERSION` before building, update `parent.version` and `standard.version`, apply
  every minor before the next major, review new rules per repository.
- **H4 Repositories stay REUSE-clean**: `init-repository` writes `REUSE.toml` and
  `.gitattributes`; `apply` copies the licence texts of every vendored release it finds; generated
  `AGENTS.md` gets a "Commands" section.
- **H5 Tools in organisations' releases**: an organisation's handbook release ships
  `tools/handbook.py` and `tools/oc_release.py`, so every repository can run `apply --check` and
  `audit` from its vendored handbook.
- **H6 Updates visible**: `build --since <previous dist>` and `check --since` report rule IDs,
  areas and kit components removed or renumbered without a major, and list new rules; `retired`
  in `catalog.toml` is read; a rule field for an announced rise to MUST warns one minor ahead;
  explanations may record the rule `revision` and warn when it is outdated; a missing
  `manifest.json` of the vendored base is an error, not silence.
- **H7 Scaffolds and links over time**: the audit notes scaffold copies that differ from the
  release original and links of components that no longer exist.

## brand-base

- **B1 A page for designers**: what to deliver (files and example names, export rules, colours,
  fonts with licence, where the guidelines go and in which form), separate from the SVG safety
  details; clear space in one unit; the difference between mono, black and grayscale.
- **B2 `init`**: `--release`; a layout option for marks that are no horizontal logo (crest);
  `CHANGELOG.md` and a "Commands" section in `AGENTS.md`.
- **B3 Byte-identical PDFs**: the build records the `rsvg-convert` version in the manifest and
  `--check` names a version difference as the cause.
- **B4 Schema version**: `$schema` in `identity.json` is the schema's `$id` (`const`), so a tool
  can tell an outdated document and point to the migration.
- **B5 Web guidance**: products add `start_url`, `display` and `id` to the web app manifest and
  `og:image:alt` to their pages; say how.

## design-system-base

- **D1 For front-end developers**: the token grammar with both forms
  (`<category>.<role>[.<variant>][.<state>]` and `<intent>[.<emphasis|variant>][.<state>]`); a
  table mapping the brand's roles to design-system tokens; a five-line consumption example (link
  `css/tokens.css`, `data-theme`, variable names); why the prefix is `--ds-` and how two design
  systems on one page avoid collisions.
- **D2 Deprecation that reaches products**: `deprecated: {name: replacement}` in the vocabulary
  with a warning in `check`; an organisation's `$deprecated` survives into `json/tokens.json`,
  `@deprecated` in `ts/tokens.ts` and a comment in `css/tokens.css`; `build --since <previous
  dist>` reports tokens removed without a major or without an earlier deprecation.
- **D3 One version source**: no version in `vocabulary/v1.json`.
- **D4 DTCG file names**: `init` writes `.tokens.json` files (DTCG SHOULD); both are accepted.
- **D5 Contrast from the shipped value**, as brand-base does (`hex` when present).
- **D6 `init`**: `CHANGELOG.md` and a "Commands" section in `AGENTS.md`; help texts for every
  subcommand.

## The project handbook

- **P1 MADR 4.0**: decisions state "Chosen option: … because …", consequences as good and bad,
  0022 gets its considered options.
- **P2 Rule ID compaction** (decision 0019) before the first tag; decision 0012 still names
  `DEP-3`.
