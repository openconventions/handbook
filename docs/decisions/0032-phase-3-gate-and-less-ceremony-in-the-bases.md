---
status: accepted
date: 2026-12-21
---

# Phase 3 gate and less ceremony in the bases

## Context and Problem Statement

The gate of phase 3 read "Pilot brand builds byte-identical". Preparing the first move of a real
brand showed that this cannot hold for a migration and proves little: a move renames files and
custom properties, ships canonical SVGs with a `<title>`, renders with another renderer version and
moves product tokens into the design system, so not one file of the old release keeps its bytes.
An equivalence report against the old release would need its own tool and would mostly show what
everybody already knows. The same preparation, and the owner's review of the bases, found more
ceremony of this kind: logo variants that every brand had to have or excuse in `deviations`, a
contact that guidelines had to name, required tokens and sections that failed a build although
nothing breaks without them. [Decision 0017](0017-pragmatism.md) asks for minimal defaults and MUST
only where something is clearly harmful otherwise; the bases did not apply it everywhere.

## Considered Options

* Keep the gate and prove it with an equivalence report against the brand's last own release
* A gate that names the outcome: the brand moved onto brand-base and released, its consumers
  updated and green; and a strictness pass over the bases

## Decision Outcome

Chosen option: "A gate that names the outcome", because a migration renames things on purpose,
and byte identity with the old release is ceremony that costs more than it shows.

* **Gate of phase 3**: the pilot brand is moved onto brand-base and released, and its consumers
  are updated and green. Reproducibility stays a property of every release (`build --check`
  rebuilds `dist/` byte for byte), not a comparison with the time before.
* **Strictness pass**: in brand-base and design-system-base, a MUST and a check that fails are
  kept only where something breaks or harm follows without them: the formats and fields tools and
  consumers rely on, safe SVG, office and PDF files, print values that are never derived from
  screen values, licence texts that travel with a release, and the contrast checks of WCAG 2.2 and
  of the pairs an organisation declares. Everything else becomes a recommendation with a good
  default, a warning instead of an error, or an optional field, and nothing forces a deviation
  entry for a normal choice. Schemas v1 change only by adding or loosening.
* **handbook-base** takes the same pass: `MUST` and an error of its tools stay for the formats and
  fields the tools read, secrets and personal data (SEC-1, SEC-2), what agents do on live systems
  (AGT-4), a `MUST` rule left without a valid exception, a vendored release that does not verify,
  licence texts that travel, references that lead nowhere and a misspelt `kit.strict` entry, which
  would silently switch off a gate. Everything else, such as a missing changelog, a rule without a
  reason, lengths and budgets, emoji style and entries that change nothing, is a warning or a note,
  and catalogue rules that forced a deviation for an ordinary choice are loosened in new revisions.
* **Retiring rules**: a rule that adds little, or repeats others, is retired, never renumbered. Its
  ID stays known: its amendments, explanations, exceptions and mappings of old IDs become notes and
  the build leaves them out, so nothing breaks and retiring is a minor change without a deprecation
  step, like lowering `MUST` to `SHOULD` (`spec/releases.md` of common).
* **Schemas v1** change only by adding or loosening: fields become optional with a default (such as
  a rule's `applies_to` and `status`), and limits that were advice (lengths) move from the schema
  into warnings of the tools.
* **Refined decisions**, which stay valid otherwise:
  * [Decision 0006](0006-deviation-levels.md): comply or explain stays, but an explanation is
    recorded for a lasting departure from a `SHOULD` rule, not for every choice; an exception of a
    `SHOULD` rule counts, and only an expired exception of a `MUST` rule fails the audit.
  * [Decision 0020](0020-emoji-style.md): files for agents still carry no emojis, but an emoji that
    would reach them is a warning, not an error, and the build no longer refuses such a file.
  * [Decision 0027](0027-brand-roles-focus-and-repository-parameters.md): an own brand role whose
    contrast pair is missing is a warning; a looser repository parameter is an error only where a
    `MUST` rule uses it, otherwise a warning.
* **Later**: a tool for release notes (tag from `VERSION`, notes from the changelog section, the
  archive from `dist/`) that every base and organisation could share, once a second organisation
  needs one.

### Consequences

* Good, because a move is judged by what its consumers see, and a brand without black and white
  logos, a contact page or every token of the full design system still builds.
* Good, because warnings stay meaningful: a warning names a recommendation, an error a breakage.
* Bad, because a brand may now release with less than the full recommended set; the warnings and
  the preview page show what is missing.
* Neutral, because the releases of brand-base, design-system-base and handbook-base that carry the
  pass are minor versions before 1.0.0, and existing brands, design systems and handbooks keep
  building; an organisation that amended a retired rule deletes the amendment or moves its text to
  the rules that replace it.
