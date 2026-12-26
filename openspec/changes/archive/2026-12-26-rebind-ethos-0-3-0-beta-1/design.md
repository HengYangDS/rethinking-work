## Context

`.config/mise/config.toml` pins `github:HengYangDS/ethos` at 0.2.0 with node 26.14.0, just
1.59.0, prettier 3.10.2, ast-grep 0.51.3, oasdiff 1.42.0, Vale 3.30.0, Ruff 0.17.7, uv 0.13.13
and the python 3.14 line. `.config/mise/mise.lock` locks twelve tools for the three declared
platforms with provenance; `.config/mise/locks/npm-prettier/3.10.2/` holds prettier's npm lock.

## Goals / Non-Goals

**Goals:**

- The pin names 0.3.0-beta.1 and the lock holds its three archives with provenance.
- The tools sit at the latest stable releases the 24-hour age admits, with python 3.14.11 in the
  lock.
- `openspec/config.yaml` carries the new shared design rule on derived measures.

**Non-Goals:**

- Changing the book prose, exercises, model pins or any command.

## Decisions

### 1. One Change for the pin, the shared rule and the supply move

R-68 moves the pin at once; C-48 and the shared rule are adopted in the same repository Change
so each repository sees one landing.

### 2. The shared rule arrives through repair-paradigm

`ethos lane repair-paradigm --apply` writes the paradigm's common design rules first in
`openspec/config.yaml` and keeps the repository's own rules after them; no rule text is copied by
hand.

### 3. The runtime rebinds through the product's activation route

`ethos hook install --runtime` selects the 0.3.0-beta.1 runtime and records the rollback digest.

## Risks / Trade-offs

- A new release or tool version can change behaviour the suite relies on -> the Change lands only
  after `mise run check`, readiness and the full proof pass on the lane head. If a supply upgrade
  adds a gap, the pin move lands first and the upgrade is split into its own Change.
