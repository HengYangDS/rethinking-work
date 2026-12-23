# Drop inherited PYTHON* variables from the reader environment

## Why

`tests/test_practice_pack.py` runs the reader's commands in `reader_environment()`, which removes
`PYTHONPATH` and `PYTHONHOME` and sets `PYTHONNOUSERSITE=1`. `ReaderEnvironment` asserts that the
only `PYTHON*` variable left is `PYTHONNOUSERSITE`, so any other inherited variable — on this host
`PYTHONDONTWRITEBYTECODE=1` from the Claude Code shell — fails the test and the full proof launched
from that shell. The test describes the contract: a reader's Python reads no inherited `PYTHON*`
variable.

## What Changes

- `reader_environment()` starts from the process environment without any `PYTHON*` variable and
  sets `PYTHONNOUSERSITE=1` itself.
- The existing test adds `PYTHONDONTWRITEBYTECODE` and `PYTHONUTF8` to the patched environment and
  keeps asserting exactly `{"PYTHONNOUSERSITE": "1"}`.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the reader commands and the proof behave the same when no such variable is inherited;
`.openspec.yaml` sets `skip_specs: true`.

## Impact

`tests/test_practice_pack.py` only; no production code changes.
