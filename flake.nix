{
  description = "Open Conventions: the project's own handbook";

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
