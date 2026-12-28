---
status: "accepted; `treefmt`, diffoscope and Scorecard were never introduced, linters see 0040"
date: 2026-12-19
---

# Upstream tools or own code

## Context and Problem Statement

Self-built scripts should be replaced where an established tool is genuinely better.

## Considered Options

* Replace everything
* Keep everything
* Decide per area

## Decision Outcome

Chosen option: "Decide per area", because self-built scripts should be replaced where an
established tool is genuinely better.

Replace: token lint and contrast (Terrazzo, per mode), link and anchor checks (lychee). Add:
treefmt, markdownlint-cli2, typos, editorconfig-checker, check-jsonschema, a Nix-built `dist/` with
`--rebuild` and diffoscope, `SHA256SUMS`, GitHub rulesets as data, OpenSSF Scorecard for public
repositories, `.github` default files, GitHub template repositories, Astro Starlight for the
documentation site. Keep: git hooks, release and changelog scripts, plain flakes, the offline
release verifier, the handbook build and audit, the brand pipeline. Not: Allstar, Repolinter
(archived), devenv, Vale, release-please and semantic-release, Storybook, RealFaviconGenerator,
OSCAL as source format, Conftest for now.

### Consequences

* Good, because each kept piece is smaller than the configuration of a foreign tool.
