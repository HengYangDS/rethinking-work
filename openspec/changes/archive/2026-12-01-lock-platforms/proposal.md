## Why

Windows left this repository's supply on 2026-11-25 (Change `remove-windows`): the Mise platform table for ETHOS and
the archive's promise name macOS and Linux only. The Python lock was not part of that Change. `uv.lock` still resolves
for every platform, so it carries one package that only Windows installs (colorama, a dependency of pytest under
`sys_platform == 'win32'`) and the Windows wheels of coverage. The owner asked on 2026-12-01 for the Windows
dependencies to be cleared in full.

## What Changes

- `pyproject.toml` declares, under `[tool.uv]`, the platforms the lock resolves for: macOS and Linux.
- `uv.lock` is resolved again under that declaration. No version moves; colorama and the Windows wheels leave.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The declaration is supply configuration; no requirement's behaviour changes.

## Impact

`pyproject.toml`, `uv.lock` and `CHANGELOG.md`. Out of scope: the Linux supply, which stays; the history of Windows in
archived Changes and released changelog entries, which is not rewritten.
