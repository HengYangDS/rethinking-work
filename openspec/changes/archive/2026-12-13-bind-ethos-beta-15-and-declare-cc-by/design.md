## Context

See [proposal.md](proposal.md). The repository adopts each ETHOS release as its supply, and the release that
carries the licence-agnostic check is also the one the 2026-12-04 licence Change named as the moment its
`LicenseRef-` interim would be retired.

## Goals / Non-Goals

**Goals:**

- Run every gate and lifecycle command of the repository on 0.2.0-beta.15.
- Declare the grant as the SPDX identifier `CC-BY-4.0`, the form the 2026-12-04 design promised.

**Non-Goals:**

- Building or releasing an edition: this Change touches no `book/`, `publication/` or `exercises/` file, so the
  recorded acceptance reviews keep covering the head.
- Changing any other declared tool, lock or check.

## Decisions

### D1 — Adopt 0.2.0-beta.15 as the supply

The declaration rows are copied from the release's own `ethos-0.2.0-beta.15.mise.toml`, whose bytes match the
asset GH publishes, and each archive checksum is checked against `SHA256SUMS` in the same batch; native `mise
lock` writes the lock. The repository's `minimum_release_age = "24h"` governs what Mise resolves from a range;
this declaration names one version by URL and checksum and resolves nothing.

### D2 — The declaration moves to `CC-BY-4.0`

`pyproject.toml` carried `license = "LicenseRef-CC-BY-4.0"` because the paradigm then accepted a grant only
through a `LicenseRef-` identifier. 0.2.0-beta.15's `declared-license-grant` reads one declared SPDX expression
and no longer restricts the licence's kind, so the standard identifier replaces the private reference. Package
metadata now carries the id a reader can resolve, and the private reference is retired everywhere.

### D3 — One Change for the supply move and the declaration

The SPDX identifier is the release's own feature: the check that reads it arrives with beta.15. Splitting them
would make one Change whose only effect is to wait for the other.

### D4 — What the release's breaking changes meet here

Three are named in its Changelog. `ethos land --release` no longer accepts `--tag`: `CONTRIBUTING.md` never
passes it (the string does not occur). `governance_context.agent_guidance.sources[].sections` is gone: the
repository reads the guidance by path, and no file reads `sections`. The docs registry drops `unindexed_plans`:
the field is not present. The full proof, which runs every gate, is the reading that confirms all three.

## Risks / Trade-offs

- **The release is hours old.** A withdrawn release would leave a declaration pointing at gone assets;
  `mise install --locked` would refuse, and the previous declaration is one Change away. Mitigation: the
  runtime the family already selects (0.2.0-beta.15, read at the lane's status) is kept as the rollback.
- **The `LicenseRef-` form disappearing breaks the old pin.** 0.2.0-beta.14 read `LicenseRef-`; this Change
  lands the SPDX identifier together with the release that reads it, so the tree is never on a pair that fails.

## Migration Plan

Copy the declaration, lock it, read the family's runtime selection, declare `CC-BY-4.0`, run the gates and the
proof, land. To roll back, restore the beta.14 declaration and `LicenseRef-CC-BY-4.0` in a new Change, and bind
the held beta.14 runtime from a Work Lane with `hook install --runtime <beta.14 runtime>`.

## Open Questions

None.
