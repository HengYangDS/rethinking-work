## Why

The repository declares and runs ETHOS 0.2.0-beta.13. ETHOS 0.2.0-beta.14 was published on 7 December 2026 (14:06
CST), upgrades directly from 0.2.0-beta.13, and publishes its own Mise declaration, whose platform checksums equal
the release's `SHA256SUMS` and the forge's asset digests. The workstation's version policy takes the latest
release. Four governed repositories bind it already (read 2026-12-09 21:4x:
`data-department-work-guidelines`, `filmkit`, `ddwg-essentials-film` and `architecture-publications`); the two
that still pin 0.2.0-beta.12 rebind in their own lanes.

Of the release entry's changes (ETHOS `CHANGELOG.md`, section 0.2.0-beta.14), this repository meets these:

- **BREAKING** for releases: `ethos land --release` derives its tag from `VERSION` and keeps a named tag only when it
  equals that name. The repository's releases name `v` followed by `VERSION`, its protected tags are `v*`, and its
  changelog names each version, so its release steps keep their form.
- A new proposal ref no longer counts the commits that its remote's release branch already holds.
- The paradigm reports seven obligations that block nothing, among them the opening of `AGENTS.md` and the
  changelog's preamble. What they report on this repository is read here. The one gap they report, the opening of
  `AGENTS.md`, is answered by a Change of its own: owned by this session, drafted after this lane lands, and
  reviewed on 2026-12-10.

ETHOS's own move to Python 3.14 concerns only its runtime: the repository keeps the Python line it declares.

## What Changes

- Replace the `[tools."http:ethos"]` table of `.config/mise/config.toml` with the rows of the release's own
  declaration, `ethos-0.2.0-beta.14.mise.toml`: version 0.2.0-beta.14 and one row each for linux-arm64, linux-x64
  and macos-arm64, each with its URL, checksum and `bin_path`. Lock it again with native `mise lock`.
- Bind the repository family to the 0.2.0-beta.14 runtime through the locked console's `hook install`, keeping
  0.2.0-beta.13 as the rollback.
- Record the move under Changed in the Changelog's Unreleased section.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The book, its checks and its publication behave as before, so `.openspec.yaml` sets `skip_specs: true`.

## Impact

`.config/mise/config.toml`, `.config/mise/mise.lock`, `CHANGELOG.md` and the repository-common runtime selection,
which every lane of the repository runs on; a lane started before this move keeps its declaration and runs the
selected runtime. The other tools' lock entries do not change. The release age (`minimum_release_age = "24h"`) stays
as it is: the release is older than a day, and the declaration names one version by URL and checksum. Out of scope:
answering the new paradigm obligations, and any change to the book, its tests, gates or declared commands.
