+++
id = "X-OC-3"
pack = "core"
level = "SHOULD"
applies_to = { kind = ["all"], visibility = ["all"] }
revision = 1
status = "active"
title = "As much as needed, as little as possible"
short = "Conventions name outcomes, not tools; `MUST` and errors only where something breaks or harm follows."
+++

## Rule

- State what must hold and leave to each organisation how strictly it holds it. `MUST` and an error
  of a tool are for what breaks otherwise or does harm.
- Name the outcome. GitHub, Nix, vendir, Renovate and Terrazzo are the reference implementation, not
  a requirement.
- Check every concept for assumptions that fit only one field, language or organisation, and for
  whether an organisation can extend it in a registered place. Add an extension point where a
  plausible use calls for one, and say so where it would be too much.
- The bases contain only what organisations adopt; the project's own management stays in the
  handbook repository.

## Why

Every rule is work in every organisation. One that nobody needs also hides the ones that matter.

## Example

"Tools come from one declared, pinned environment" is a rule; "use Nix" is how the reference setup
follows it.
