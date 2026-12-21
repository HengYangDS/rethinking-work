## Why

ETHOS's repository paradigm reports seven Screen Surface gaps in this repository (`fleet-gaps-20261221.md`, relayed on 2026-12-21). Four authored files write to standard output directly, three of them also write diagnostics to standard error directly, and `.ethos/profile.toml` declares no `[screen] modules`:

- `publication/acceptance/record.py` — screen-output, structured-logging
- `publication/supply/manifests.py` — screen-output, structured-logging
- `publication/diagnostics/page_diagnostics.py` — screen-output
- `exercises/templates/eval/model_ruler.py` — screen-output, structured-logging

The standard is the Screen Surface section of ETHOS's product design contract (2026-12-20): a command's result is one value with two renderings from its presentation module, a human frame and a JSON document; diagnostics go to standard error through the language's structured logger, configured once in that module.

## What Changes

- `publication/presentation.py` is the one presentation module of the three publication scripts: it renders a result as a human frame or a JSON document and configures the logger for diagnostics.
- `exercises/templates/eval/presentation.py` is the same module beside `model_ruler.py`, because the exercises template ships in the edition archive without `publication/`.
- The four scripts render every result, refusals included, through their presentation module; a refusal carries one problem: title, evidence, impact and fix.
- Each script takes `--json`: standard output then holds the JSON document and nothing else; without it, the human frame is printed, a refusal on standard error. The exit status tells success from failure in both.
- The `[screen] modules` declaration waits for the ETHOS 0.2.0-beta.18 rebind: the pinned 0.2.0-beta.15 rejects the key as `extra_forbidden:screen`.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: the layout requirements name the ledger rows, a page report's lines and a rule's line, which stay; the reader-exercises requirements name the model ruler's standard-library limit, which its sibling module keeps. No requirement text changes; `skip_specs` records that.

## Impact

The four scripts, their README notes (`publication/README.md`, `exercises/templates/eval/README.md`), the tests that hold their output (`tests/test_record.py`, `tests/test_supply.py`, `tests/test_diagnostics.py`, `tests/test_diagnostics_rules.py`, `tests/test_model_ruler.py`, `tests/test_practice_pack.py`), a new `tests/test_presentation.py`, `.ethos/profile.toml`, and the exercises template folder, which gains `presentation.py`.
