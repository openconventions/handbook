"""Writes the shared scaffold files into every Open Conventions repository.

Repo-specific files (README.md, AGENTS.md, spec/, schemas/) are written separately.
Run: python3 -I scaffold.py <root> [repo ...]   (root = ~/git/openconventions; default: every repo)
"""

import json
import sys
from pathlib import Path

REPOS = [".github", "handbook", "common", "handbook-base", "brand-base", "design-system-base", "examples"]

EDITORCONFIG = """root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
trim_trailing_whitespace = true
indent_style = space
indent_size = 2

[*.py]
indent_size = 4

"""

GITATTRIBUTES = """* text=auto eol=lf
flake.lock linguist-generated
dist/** linguist-generated
"""

GITIGNORE = """# Secrets and local configuration
.env
.env.*
!.env.example

# Editors and operating systems
.DS_Store
.idea/
.vscode/
*.swp

# Nix
.direnv/
result
result-*

# Python and Node caches
__pycache__/
*.pyc
node_modules/

# Worktrees of agents
.claude/worktrees/
"""

SETTINGS = {
    "$schema": "https://json.schemastore.org/claude-code-settings.json",
    "permissions": {
        "deny": [
            f"{verb}(**/{pattern})"
            for verb in ("Read", "Edit")
            for pattern in (
                ".env",
                ".env.local",
                ".env.*.local",
                ".env.development",
                ".env.staging",
                ".env.test",
                ".env.production",
                "*.pem",
                "*.key",
            )
        ]
    },
}

FLAKE = """{
  description = "Open Conventions: TITLE";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs =
    { nixpkgs, ... }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "aarch64-darwin"
      ];
      forAll = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in
    {
      devShells = forAll (pkgs: {
        default = pkgs.mkShell {
          packages = [
            pkgs.git
            pkgs.gh
            pkgs.python3
            # Vendoring the logo from the release of brand (vendir sync)
            pkgs.vendir
            # The check gate (scripts/check)
            pkgs.reuse
            pkgs.editorconfig-checker
            pkgs.markdownlint-cli2
            pkgs.lychee
            pkgs.typos
            pkgs.check-jsonschema
            pkgs.nixfmt
          ];
        };
      });
      formatter = forAll (pkgs: pkgs.nixfmt);
    };
}
"""

CHECK = """#!/usr/bin/env bash
# The check gate: everything that must be green before a change counts as done.
# Run inside the dev shell (direnv or `nix develop`).
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

step() { printf '\\n== %s\\n' "$*"; }

step "licences (REUSE)"
reuse lint --quiet

step "editorconfig"
editorconfig-checker

step "markdown"
markdownlint-cli2 "**/*.md" "#node_modules" "#dist" "#CLAUDE.md"

step "links and anchors"
lychee --offline --include-fragments --no-progress "**/*.md"

step "typos"
typos

shopt -s nullglob
schemas=(schemas/v*/*.schema.json)
shopt -u nullglob
if ((${#schemas[@]})); then
  step "JSON Schemas are valid 2020-12 schemas"
  check-jsonschema --check-metaschema "${schemas[@]}"
fi

if [ -x scripts/check-local ]; then
  step "repository checks"
  scripts/check-local
fi

printf '\\ncheck: all green\\n'
"""

MARKDOWNLINT = """# markdownlint-cli2 configuration shared by all Open Conventions repositories.
config:
  default: true
  MD013:
    line_length: 100
    tables: false
    code_blocks: false
  MD024:
    siblings_only: true
  MD033: false
  # A README starts with the logo, then its title.
  MD041:
    allow_preamble: true
"""

REUSE_TOML = """version = 1

[[annotations]]
path = ["**/*.md", "spec/**", "docs/**"]
precedence = "closest"
SPDX-FileCopyrightText = "2026 Open Conventions contributors"
SPDX-License-Identifier = "CC-BY-4.0"

[[annotations]]
path = [
  "schemas/**",
  "external/**",
  "scripts/**",
  "src/**",
  "tests/**",
  "vendir.yml",
  "vendir.lock.yml",
  "flake.nix",
  "flake.lock",
  "VERSION",
  ".editorconfig",
  ".gitattributes",
  ".gitignore",
  ".envrc",
  ".markdownlint-cli2.yaml",
  ".editorconfig-checker.json",
  ".claude/**",
  "REUSE.toml",
]
precedence = "closest"
SPDX-FileCopyrightText = "2026 Open Conventions contributors"
SPDX-License-Identifier = "Apache-2.0"
"""

CHANGELOG = """# Changelog

All notable changes to this repository are documented here. The format follows
[Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Repository scaffold: dev shell, check gate, licences (REUSE), agent instructions.
"""

TITLES = {
    ".github": "organisation profile and default community files",
    "common": "shared parts of every base",
    "handbook-base": "handbook base",
    "brand-base": "brand base",
    "design-system-base": "design-system base",
    "examples": "examples",
    "handbook": "the project's own handbook",
}


def write(path: Path, text: str, executable: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    if executable:
        path.chmod(0o755)


def main(root: Path, repos: list[str]) -> None:
    for repo in repos or REPOS:
        assert repo in REPOS, repo
        base = root / repo
        write(base / ".editorconfig", EDITORCONFIG)
        write(base / ".gitattributes", GITATTRIBUTES)
        write(base / ".gitignore", GITIGNORE)
        write(base / ".envrc", "use flake\n")
        write(base / ".markdownlint-cli2.yaml", MARKDOWNLINT)
        write(base / ".editorconfig-checker.json", '{\n  "Disable": {\n    "IndentSize": true\n  }\n}\n')
        write(base / ".claude/settings.json", json.dumps(SETTINGS, indent=2) + "\n")
        write(base / "CLAUDE.md", "@AGENTS.md\n")
        write(base / "REUSE.toml", REUSE_TOML)
        write(base / "VERSION", "0.1.0\n")
        write(base / "CHANGELOG.md", CHANGELOG)
        write(base / "flake.nix", FLAKE.replace("TITLE", TITLES[repo]))
        write(base / "scripts/check", CHECK, executable=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]).expanduser(), sys.argv[2:])
