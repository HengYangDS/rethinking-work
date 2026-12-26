## Why

ETHOS 0.3.0-beta.1 was published on 2026-12-26 at 00:12:51 UTC as a pre-release, tagged
`v0.3.0-beta.1` (annotated tag `c2788643`, peeling to `c007b0881`), with the release declaration
`ethos-0.3.0-beta.1.mise.toml`. The owner's rule R-68 asks every governed repository to move its
pin to each new ETHOS release at once. The same release carries the shared rule of Change
`measures-serve-their-outcome` (the design rule on derived measures and protected outcomes), and
the owner's C-48 asks the fleet's third-party supply to move to its latest stable release. This
repository pins ETHOS 0.2.0 with node 26.14.0, just 1.59.0, prettier 3.10.2, ast-grep 0.51.3,
oasdiff 1.42.0, Vale 3.30.0, Ruff 0.17.7, uv 0.13.13 and python 3.14.10 in the lock.

## What Changes

- Move `"github:HengYangDS/ethos"` in `.config/mise/config.toml` from 0.2.0 to 0.3.0-beta.1 and
  regenerate `.config/mise/mise.lock` with native `mise lock` for the three declared platforms.
- Move the third-party tools to their latest stable releases admitted by the 24-hour release age:
  node 26.15.1, just 1.60.0, prettier 3.10.3, ast-grep 0.51.4, oasdiff 1.46.0, Vale 3.33.1,
  Ruff 0.17.8, uv 0.14.0 and the locked python 3.14.10 -> 3.14.11.
- Apply the paradigm repair (`ethos lane repair-paradigm --apply`) so `openspec/config.yaml`'s
  design rules begin with the new shared design rule on derived measures and protected outcomes.
- Rebind the repository runtime to 0.3.0-beta.1 through `ethos hook install`.
- Record the move under `Unreleased` in `CHANGELOG.md`.

**BREAKING**: none. No command, book content or profile section changes.

Out of scope: the model pins; the book prose and exercises; the publication to the forge and the
Lane's retirement, which follow landing.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None (`skip_specs`). The Change moves pins and supply, it changes no behaviour of the product.

## Impact

`.config/mise/config.toml`, `.config/mise/mise.lock`, `.config/mise/locks/npm-prettier/`,
`openspec/config.yaml`, `CHANGELOG.md`, and the host's runtime binding.
