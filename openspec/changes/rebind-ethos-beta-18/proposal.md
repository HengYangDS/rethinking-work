# Rebind ETHOS to 0.2.0-beta.18 and declare the screen modules

## Why

The repository pins ETHOS `0.2.0-beta.15`. ETHOS 0.2.0-beta.18 was published on 22 December 2026 (tag
`a1512bc5`, peeling to `75c0a7def`) and is the first release whose repository profile accepts `[screen]` in
`.ethos/profile.toml`. Change `r65-screen-surface` deferred that declaration to this rebind because the pinned
0.2.0-beta.15 refuses the key (`extra_forbidden:screen`) and an invalid profile blocks every prewrite. The version
policy takes the latest release, and the repository's presentation modules are ready to be declared.

## What Changes

- `.config/mise/config.toml` pins `"github:HengYangDS/ethos" = "0.2.0-beta.18"`, and `.config/mise/mise.lock` is
  written again with native `mise lock`.
- `.ethos/profile.toml` declares `[screen] modules = ["publication/presentation.py", "exercises/templates/eval/presentation.py"]`.
- `publication/README.md` names that declaration again, as `r65-screen-surface` deferred it.
- `CHANGELOG.md` records the move under Unreleased / Changed.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The book, its checks and its publication behave as before, so `.openspec.yaml` sets `skip_specs: true`.

## Impact

`.config/mise/config.toml`, `.config/mise/mise.lock`, `.ethos/profile.toml`, `publication/README.md` and
`CHANGELOG.md`, plus the repository family's runtime selection, which every lane runs on. Out of scope: the book,
its tests, gates and declared commands, and the CLI Surface contract that ETHOS dev carries and 0.2.0-beta.18 does
not.
