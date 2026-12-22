+++
id = "X-OC-4"
pack = "core"
level = "SHOULD"
applies_to = { kind = ["all"], visibility = ["all"] }
revision = 1
status = "active"
title = "The bases stay consistent"
short = "Schemas are versioned contracts with stable IDs; own additions start with `X-` or `x-`; examples are validated."
+++

## Rule

- A schema is a versioned contract with a stable `$id`; a breaking change gets a new major version.
- What an organisation adds itself starts with `X-` or `x-`, in every base.
- Shared code and terms live in `common`; a base vendors them instead of keeping a copy.
- Examples in specifications carry `<!-- validate: <schema> -->`, so that the gate checks them.

## Why

Whoever knows one base should find the way in the next one, and an update must not break what an
organisation added.

## Example

`X-HW-1` can never collide with a rule that the catalogue adds later.
