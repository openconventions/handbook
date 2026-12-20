# First move of 2026-12-20

A fresh agent with only the adoption skill moved a real organisation (English; a handbook of about
60 rules, an infrastructure repository that steers hosts and a device image) onto catalogue v0 and
the reference kit, on branches that wait for the owner's merge and tags. Two independent reviews
followed, each with its fixes. The organisation's details stay outside this repository.

## Result

- Of about 60 own rules, 3 remain: a stricter list of what agents never do on live systems (beside
  the closed `MUST` rule AGT-4), the organisation's rule for the data of its people, and the names
  of its hosts. 17 amendments carry the organisation's details on catalogue rules.
- All three repositories audit with 0 errors and 0 warnings from the organisation's handbook
  release, with every check of the kit; `check --since` maps every old ID.
- The move is one major version with `### Migration` notes, which is the gate of phase 2
  ([decision 0029](../decisions/0029-phase-2-gate-catalogue-v0-and-reference-kit.md)) once the
  owner has merged and tagged.

## What the move changed in Open Conventions

- Every catalogue rule but PRE-1 and the `MUST` rules is extensible, so details go into amendments
  instead of copies; the `MUST` rules stay closed because an amendment could weaken them without an
  exception.
- The reference check `update-gate` for the update service's gate; the Renovate preset keeps own
  releases outside the PR limit, skips lock file maintenance for vendir and takes a time zone.
- `check --since` reads `-> retired` and notes old IDs kept under a catalogue rule of the same ID;
  own pages take an emoji; `init-repository` copies the organisation's own licence terms; the
  kit's flake brings PyYAML and sets the hooks path only where the hooks exist; the skill describes
  a move before the first tags.

## Open for later

- Amendments do not show in the agents' core; agents see them in the area file.
- An amendment cannot narrow its text to some repository kinds.
- `check --since` notes a same-ID rule only for a bare line, not for an explicit `X -> X`.
- Deny rules for the commands that agents must never run on hosts are kept by hand in each
  repository; an option of the component `claude-settings`, and a pointer to sandboxing or a hook
  as the hard boundary, would help.
- The checks the old handbook tool ran against the Git platform's settings and against references
  between repositories have no successor yet.
