+++
id = "X-OC-1"
pack = "core"
level = "MUST"
core = true
applies_to = { kind = ["all"], visibility = ["all"] }
revision = 1
status = "active"
title = "No real organisation, person or customer"
short = "Never name a real organisation, person or customer in these repositories; examples use Example Co and `example.com`."
+++

## Rule

Name no real organisation, person or customer in files, commits, issues, pull requests or release
notes of Open Conventions. Examples use "Example Co" and `example.com`. Open standards, platforms and
reference tools may be named. What an adoption taught us is written down neutrally; material about
the organisation itself stays in `../_private/`, outside all repositories.

## Why

The conventions are for everyone, and an organisation that adopts them has not agreed to be shown.
Git history keeps a name after the file has lost it.

## Example

"An organisation with eleven repositories lost its Git hooks after the move" says what happened
without saying to whom.
