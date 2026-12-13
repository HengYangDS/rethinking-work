## Why

The `Unreleased` entry that names the lock's new `linux-arm64` rows says `mise lock` carries them
「beside each declared tool's linux-x64 and macos-arm64 rows」. `npm:prettier` is a declared tool
with no per-platform rows at all: its lock entry is one `aube = { path, digest }` value. The sentence
therefore states something false for one of the eleven declared tools. A review read it that way on
2026-12-13 13:5x.

## What Changes

- The entry names the nine tools that the lock holds per platform instead of every declared tool.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None.

## Impact

Files: `CHANGELOG.md`, and this Change. No lock, declaration, pin or source change.
