# Proposal

## Why

Two checks in this repository stop with an exception where they should report a finding.

The portable-inputs check in `tests/test_publication.py` reads every file under `book/`, `publication/`, `diagrams/` and `exercises/` as UTF-8 text. One binary file in those trees — a figure, a font, an archived edition — makes the check die with `UnicodeDecodeError` and name no rule, though the rule it holds is about absolute host paths, which bytes carry as well as text does.

The release writer in `publication/acceptance/record.py` reads the record's reviews and compares their times of reading to bound what a release keeps. A review that carries no time of reading — a hand-edited entry, or one an older writer left — raises `KeyError` from the bound's two lookups, where the module's contract is to refuse, name the reason and exit 2 having written nothing.

## What Changes

- The portable-inputs check reads bytes, so a file of any encoding is searched for the host paths the rule names and the check reports that rule's finding instead of a decode error.
- The release writer refuses a record whose review carries no time of reading, before it computes the bound, printing the reason and writing nothing.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `editorial-acceptance`: the requirement that a review record hold exactly its declared fields gains the case of a missing time of reading, which the release writer refuses.

## Impact

`tests/test_publication.py` (one check), `publication/acceptance/record.py` (one guard), `tests/test_record.py` (one case). No reader-facing text, no page count, no version. Out of scope: the record's other fields, which `tests/test_acceptance.py` validates on the committed record, and any change to what a release keeps.
