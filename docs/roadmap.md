# 🎯 Roadmap

As of 2026-12-28.

Open Conventions was built privately until it worked in at least two organisations. Each phase ends
at a gate. The finished steps are in the [history](history.md); the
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

Phases 2 to 4 are done. Eight organisations use the bases for their handbooks, and where they have
one for their brand and their design system ([history](history.md)). All of them belong to the
maintainer's own circle; nobody else has adopted the bases yet.

Two trial runs with invented organisations and a review by fresh eyes came before the publication
([decision 0039](decisions/0039-trial-runs-before-the-publication.md)).

The project follows its own standard: this handbook is a profile built with handbook-base, and all
its repositories follow it ([decision 0036](decisions/0036-the-project-follows-its-own-handbook.md)).

The project has a logo and colours of its own: the repository `brand`, built with brand-base. Every
repository shows them on its pages, which follow [one look](look.md).

What comes next:

- [ ] The documentation website goes online, once it says who provides it and what happens to the
  data of its visitors
- [ ] The first adopter outside the maintainer's circle, best without Nix and without software
- [ ] What they find goes into the bases, and then version 1.0

## 🎯 Phase 5 checklist

- [x] Repositories public (2026-12-23)
- [ ] GitHub Pages for schemas and documentation (the repository `openconventions.github.io`, built
  with Astro Starlight); until then its addresses lead nowhere, and our pages link to the
  documentation in the repositories instead
- [x] Private vulnerability reporting enabled for every repository
- [x] Security alerts, secret scanning and push protection on, tags `v*` protected and actions only
  by commit ([decision 0040](decisions/0040-after-the-publication.md))
- [ ] The Renovate App has access to the repositories
- [x] The main branch of every repository protected against direct pushes and deletion (GitHub
  offers it on the free plan only for public repositories)
- [x] GitHub shows a licence for every repository: it reads only a `LICENSE` file at the root, not
  `LICENSES/` and `REUSE.toml`. `brand` has none, because its artwork is reserved
- [x] Social preview image uploaded for every repository (GitHub offers it only once it is public)
- [x] Code of conduct: none while only the maintainers take part, and never with a contact address
  ([decision 0038](decisions/0038-what-the-project-can-stand-behind.md))
- [x] Copyright holder line confirmed: "2026 Open Conventions contributors"
- [x] Emoji style of the project's own pages decided
  ([decision 0034](decisions/0034-guided-emojis-and-one-look.md))
- [x] Release v0.1.0 of every base, then organisations switch vendir sources to Git tags
