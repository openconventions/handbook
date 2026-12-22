# 🎯 Roadmap

As of 2026-12-22.

Open Conventions is built privately and published only after it works in at least two
organisations. Each phase ends at a gate. The finished steps are in the [history](history.md); the
[decisions](decisions/README.md) record why the project looks the way it does.

- ✅ done
- 🎯 open

| Phase | Gate |
| --- | --- |
| ✅ **0 Decisions**, converter spike | Decisions taken, converter chosen, organisation created |
| ✅ **1 Bases v0**: specification, schemas, vocabulary, rule format, core tooling | Example Co builds green with all three bases |
| ✅ **2 Handbook**: catalogue v0, reference kit, first move | One organisation moved, all its repositories audit green, the move documented as one major with migration notes ([decision 0029](decisions/0029-phase-2-gate-catalogue-v0-and-reference-kit.md)) |
| ✅ **3 Brand**: pipeline, migration per brand | The pilot brand moved onto brand-base and released; its consumers updated and green ([decision 0032](decisions/0032-phase-3-gate-and-less-ceremony-in-the-bases.md)) |
| ✅ **4 Design system**: vocabulary v1, outputs, products one by one | Values per organisation decided; first product without own copies |
| 🎯 **5 Publication** | Name, licences, community files, Pages, vulnerability reporting |

## 🎯 Now

Phases 2 to 4 are done. Seven organisations are complete on the bases: their handbooks, and where they
have one their brand and their design system, with every repository that uses them
([history](history.md)). The eighth and last one moves in one go, when the redesign of its product is
finished. Before that, the seven take over the current releases, calmly and one after the other.

The current releases carry what these moves showed: release notes of private repositories stay out of
public pull requests, Git hooks run again after a move, an update names the duties a shorter text may
lose, and one tool makes the releases ([decision 0035](decisions/0035-one-release-tool.md)).

Finally this project handbook becomes a profile built with handbook-base.

The project has a logo and colours of its own: the repository `brand`, built with brand-base. Every
repository shows them on its pages, which follow [one look](look.md).

What remains before publication:

- [ ] Checks of platform settings and of references between repositories
- [ ] An adopter outside the owner's stack (no Nix, not the owner's agent, preferably not
  software) green ([decision 0031](decisions/0031-contracts-before-the-first-release.md))

## ✅ Phase 5 checklist

- [ ] Repositories public, GitHub Pages for schemas and documentation (Astro Starlight)
- [ ] Private vulnerability reporting enabled for every repository
- [ ] GitHub shows a licence for every repository: it reads only a `LICENSE` file at the root, not
  `LICENSES/` and `REUSE.toml`
- [ ] Social preview image uploaded for every repository (GitHub offers it only once it is public)
- [ ] Code of conduct with a contact chosen by the owner
- [ ] Copyright holder line confirmed (`REUSE.toml`)
- [x] Emoji style of the project's own pages decided
  ([decision 0034](decisions/0034-guided-emojis-and-one-look.md))
- [x] Release v0.1.0 of every base, then organisations switch vendir sources to Git tags
