+++
id = "X-OC-2"
pack = "core"
level = "SHOULD"
applies_to = { kind = ["all"], visibility = ["all"] }
revision = 1
status = "active"
title = "Best practice with sources, open standards first"
short = "A proposed format, tool or rule rests on an open standard where one exists and on sources checked now."
+++

## Rule

Before proposing a format, a tool or a rule, check its current state with sources: version,
maintenance, licence and availability in nixpkgs. Build on an open standard where one exists. Name
the sources in the decision.

## Why

A convention that repeats an old habit, or replaces a standard with an invention, costs every
organisation that adopts it.

## Example

The licences of files follow REUSE 3.3 instead of a list of our own
([decision 0004](https://github.com/openconventions/handbook/blob/main/docs/decisions/0004-open-standards.md)).
