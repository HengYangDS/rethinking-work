## Context

See [proposal.md](proposal.md). The move follows the lane order of the 0.2.0-beta.11 and 0.2.0-beta.12 binds: bind
the release in the lane, prove the archived head, land, and publish `dev`. ETHOS follows an accepted branch's pin,
and keeps a receipt for a lane that departs from it, only when that pin is the `github:HengYangDS/ethos` form
(`adapters/repo/runtime/pin_selection.py`, the same in 0.2.0-beta.13 and 0.2.0-beta.14). This repository declares
the `[tools."http:ethos"]` table, which ETHOS reads as the earlier form: a plain `hook install` leaves the
selection where it is, and a lane's `hook install --runtime <dir> --reason <text>` moves it without a receipt. The
repository's table took its URLs from `version` and named two platforms with no checksum; the release's own
declaration names three platforms, each with its checksum.

## Goals / Non-Goals

**Goals:**

- Run every gate and lifecycle command of the repository, locally and in the hosted jobs, on 0.2.0-beta.14.
- Keep the 0.2.0-beta.13 runtime as the rollback until the landing is accepted.
- Record what the `agents-entry` and `changelog-preamble` obligations report on this repository, for the Change that
  answers them.

**Non-Goals:**

- Changing the book, its tests, gates or declared commands.
- Answering the new obligations here: each changes a file that readers or agents read first.
- Moving the hosted jobs' own Mise version or any other locked tool.
- Moving the declaration to the `github:HengYangDS/ethos` pin form: the release's own published declaration, which
  this Change copies, uses the `http:ethos` table.

## Decisions

- Copy the rows of `ethos-0.2.0-beta.14.mise.toml` into the table, after checking each archive checksum against the
  release's `SHA256SUMS` and that archive's published digest. Alternatives considered: change only `version`, as
  the 0.2.0-beta.12 bind did, which keeps the table short but leaves it a subset of the published one, without its
  checksums and without linux-arm64; and keep the `{{version}}` template and add the checksums and the third row.
  Both were declined: the table now equals the asset byte for byte, which makes a later release's rows a
  comparison rather than a reading of a hand-kept declaration, and the version string it repeats is the one
  place a mismatch between upload and declaration would show. Mise resolves the lock, not this table.
- Lock with `mise lock http:ethos --platform linux-arm64,linux-x64,macos-arm64`, so that ETHOS alone gains the third
  platform and the other tools' entries stay as they are. The lock keeps its format version.
- Bind from the lane with the locked console's `hook install --runtime <0.2.0-beta.14 runtime> --reason <text>`,
  which keeps the replaced selection as `ROLLBACK`; then read the `CURRENT` and `ROLLBACK` selections and
  `ethos status`. Reason: one installed runtime decides every lane of the family, and the gates of this lane must run
  the release it declares. Under the `http:ethos` table the call leaves no receipt, so the selection rests on the
  `CURRENT` file until the next explicit call.
- Regenerate the pipelines only if `ethos lane project --check` reports drift under the new runtime.

## Risks / Trade-offs

- [A gate that passed under 0.2.0-beta.13 fails under 0.2.0-beta.14] → The light gates run after the bind and the
  full proof before landing; a failure is repaired at its owner, or the 0.2.0-beta.13 declaration is restored in a new
  Change and the retained runtime bound again.
- [Another lane is mid-proof when the selection changes] → The host queue is read before the bind; no proof of this
  repository is admitted or queued at that moment.
- [A later whole-lock run without `--platform` targets the lock's three platforms for every tool] → Mise's default
  takes the platforms already in the lockfile; such a run is its own Change and reads its dry run first.
- [A rollback after the bind] → Restore the 0.2.0-beta.13 declaration and lock in a new Change, then bind that
  retained runtime from a Work Lane with `hook install --runtime <0.2.0-beta.13 runtime> --reason <text>`, and run
  the full proof before it lands.

## Migration Plan

Copy the declaration and lock it, install the locked supply, bind the runtime, check the pipelines, run the light
gates and prove the archived head; then publish the proposal ref, land, close out and publish `dev`. To roll back,
follow the last risk above.
