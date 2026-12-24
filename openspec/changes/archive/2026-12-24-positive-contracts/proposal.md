# State the four tests as positive contracts and align the agent entry

## Why

`ethos lane repair-paradigm --json` reports five items for this repository under the product design contract's
Construction And Evolution Discipline (read 2026-12-24, ETHOS 0.2.0; the same items under 0.2.0-beta.18):

- four tests deny one malformed output by substring instead of stating what the command accepts: `ch#2` in
  `tests/test_diagnostics_ledger.py`, `0.01 USD` in `tests/test_model_ruler.py`, `errors: 12` in
  `tests/test_record_edges.py`, `status: 1connection` in `tests/test_supply.py`;
- `AGENTS.md` opens with a sentence the product's standard entry does not carry.

The owner asked for the five to be changed on 2026-12-24.

## What Changes

- Each of the four tests asserts the complete accepted output by equality: the chapter lines of the slack frame, the
  model ruler's whole frame, the record check's evidence and the fetch failure's evidence.
- `AGENTS.md`'s first paragraph reads as the product's standard entry.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. No product code changes; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`AGENTS.md` and four test files.
