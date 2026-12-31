# Refresh the Vale pin to 3.33.2

## Why

The owner asked on 2026-12-25 and again on 2026-12-30 that every governed repository's pinned
third-party supply move to its latest stable release (C-48). This repository's only stale pin is
Vale, the book's prose checker: `.config/mise/config.toml` names 3.33.1 while 3.33.2 has been
published and admitted.

## What Changes

- `.config/mise/config.toml`: `vale = "3.33.1"` becomes `vale = "3.33.2"`.
- `.config/mise/mise.lock`: relocked for Vale 3.33.2 on every declared platform.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None.

## Impact

Prose checks only: the same Vale styles in `.config/checks/vale` run under 3.33.2. No source,
Python dependency, publication or toolchain pin changes.
