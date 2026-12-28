<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)"
    srcset="external/brand/logo/svg/open-conventions-logo-horizontal-color-on-dark.svg">
  <img alt="Open Conventions" width="340"
    src="external/brand/logo/svg/open-conventions-logo-horizontal-color-on-light.svg">
</picture>

# handbook

**How the Open Conventions project works.**<br>
Rules, decisions and roadmap, for the people and agents who build it.

[Roadmap](docs/roadmap.md) ·
[Decisions](docs/decisions/README.md) ·
[Open&nbsp;Conventions][open-conventions]

</div>

Do you want a handbook for your own organisation? Then start with [handbook-base].

## 📖 Documentation

| I want to … | Read |
| --- | --- |
| know the rules of the project | [Handbook](dist/docs/handbook.md) |
| see where the project stands | [Roadmap](docs/roadmap.md) |
| see what is done | [History](docs/history.md) |
| understand why something is the way it is | [Decisions](docs/decisions/README.md) |
| write a page that looks like the others | [Look of our pages](docs/look.md) |

## 🤝 Contribute

People start with [how to contribute][contributing], AI agents with [AGENTS.md](AGENTS.md).
`scripts/check` is the gate, in the Nix dev shell.

`scripts/release` makes the release of the version in `VERSION`: `--dry-run` tries it, and only
`--publish` pushes the tag and publishes.

## 📜 Licence

Texts: CC BY 4.0. Scripts and configuration: Apache-2.0. The logo keeps
[its own terms](LICENSES/LicenseRef-OpenConventions-Brand.txt). Details: [`REUSE.toml`](REUSE.toml).

[open-conventions]: https://github.com/openconventions
[handbook-base]: https://github.com/openconventions/handbook-base
[contributing]: https://github.com/openconventions/.github/blob/main/CONTRIBUTING.md
