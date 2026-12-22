# 🎨 The look of our pages

The pages for people in every Open Conventions repository look alike: calm, short and quick to
scan. [Decision 0034](decisions/0034-guided-emojis-and-one-look.md) says why. This page is only
about our own repositories; an organisation that adopts a base chooses its own look.

## 📖 The README

1. **Head**, centred: the logo, the name of the repository, one line that says what it is, one line
   that says for whom, and a line of links.
2. **Sections**, always in this order. Leave out what does not apply:
   - 🌱 What you get
   - 🚀 Quick start
   - 🧭 How it works
   - 🔧 Make it yours
   - 📖 Documentation
   - 🤝 Contribute
   - 📜 Licence

The first screen says what it is, for whom, and how to start. Write plain words and short sentences.
Details belong on a page in `docs/` or in the specification, not in the README. Keep tables to two
narrow columns, so that they fit on a phone.

## 🎨 The logo

A repository shows the horizontal logo of [brand] from its own files: an image in a private
repository does not load on the page of another one, and a copy keeps every page independent.
`vendir.yml` pins a release of brand and copies the two files for light and dark pages, the
manifest and the licence into `external/brand/` (in `.github`, `profile/external/brand/`). To
update it, change the tag, run `vendir sync` and copy the licence text into `LICENSES/`.

The logo is no part of the releases of the bases: their `dist/` does not contain it. So brand can
build on brand-base, and no release waits for another.

## 🧭 Emojis

An emoji is a signpost: one meaning everywhere, from the list below.

- **Where**: the profile, READMEs, contribution and security notes, the roadmap, pages in `docs/`
  and the description of a repository on GitHub, which starts with one.
- **How many**: one in the title, except where the logo stands above it, and one in every
  second-level heading. Otherwise only in table cells and list items, at most one each. Never in
  running text, and none from the third heading level down.
- **Never**: specifications, rules, schemas, files for agents (`AGENTS.md`, `CLAUDE.md`, skills),
  rights and licences, code, commit messages, changelogs, decisions and reviews.

An emoji in a heading changes its link: `## 🚀 Quick start` becomes `#-quick-start`. The gate finds
broken links inside a repository; search the other repositories by hand. Take only emojis that need
no variation selector (U+FE0F), which would end up in the link.

| Emoji | Meaning |
| --- | --- |
| 🌱 | What you get |
| 🚀 | Start, set up for the first time |
| 🧭 | How it works, where things are |
| 🔧 | Adapt and configure |
| 📖 | Documentation, read on |
| 🤝 | Contribute |
| 📜 | Licence and rights |
| 📦 | Releases and repositories |
| 📚 | Handbook |
| 🎨 | Brand, colours and look |
| 🧩 | Design system |
| 🧰 | Reference tools and shared code |
| 💻 | Commands and code |
| 📁 | Files |
| 📥 | Needs, install, bring in |
| ✅ | Checks, done |
| 🔍 | Audit and review |
| 🔄 | Update, repeat for others |
| 📱 | Products and platforms |
| 🌍 | Languages, open to everyone |
| ♿ | Accessibility |
| 🔒 | Security |
| 💡 | Idea, proposal, reason |
| 📝 | Decisions |
| 🎯 | Now, open, focus |
| 🔜 | Next |
| 🔭 | Later |
| 📅 | History |
| 👋 | Welcome, the organisation's profile |
| 🏢 | The example organisation |
| 🌿 | Our own logo, the oak leaf |

The pages that the handbook build writes use the same list and a few more of their own:

| Emoji | Meaning |
| --- | --- |
| 🤖 | Agents and permissions |
| 🌿 | Git |
| 🚢 | Releases and CI |
| 🔀 | Deviations |
| ⏳ | Exceptions |
| ❗ | A `MUST` rule |
| 📏 | A `SHOULD` rule |

Add a new emoji here before you use it.

[brand]: https://github.com/openconventions/brand
