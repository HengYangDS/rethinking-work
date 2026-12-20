## Why

The three reviews of 2026-12-20 (ponytail audit, architecture review candidates A01–A06, and 48 Open Code Review comments, of which 35 were reproduced, 8 uncertain and 5 refuted) found defects and duplicated ownership across the record writer, the supply task, the layout rules, the edition build, the prose gate, the exercise SQL, the configuration and the runtime helpers. The owner asked for every fix to be made and the upper-level structural improvements to land together.

## What Changes

- The acceptance record's fields, coverage rule and release trimming move into `publication/acceptance/record.py`; its write cleans a failed temporary; `_record` restores on any failure; `_read-pdf` reads through the module.
- Supply manifest reading, face matching and extract-after-verify move into `publication/supply/manifests.py`, shared by the recipe and the tests.
- The layout rules read one validated facts bundle; `body_top` refuses empty breaks; unused re-exports are removed.
- The edition archive fills placeholders without sed metacharacter expansion and compares build inputs as exact text.
- The prose gate test reads `vale.ini`; the `[*.typ]` section is narrowed; the block ignore admits two bracket levels; three style rules cover the forms their comments describe.
- The exercise SQL files that mishandle NULLs, duplicates, dates or scope are corrected and list the columns they read, with fixture tests, including three corrections in the two recorded session queries (OCR 31, 32, 33).
- Configuration, CI upload names, `.gitignore`, `.gitattributes` and the licence text are aligned with their declared contracts.
- `model_ruler.py` and `tests/edition.py` handle output limits, timeouts, non-directory `runs`, empty paragraphs and stderr draining without masking errors.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `reader-exercises`: exercise queries state their answer on missing, duplicate and out-of-scope rows.
- `editorial-acceptance`, `edition-delivery`, `layout`, `chinese-prose`, `source-verification`: their implementations are aligned with the requirements they already state, without changing the requirement text.

## Impact

Affected code: `publication/acceptance/record.py`, `publication/supply/manifests.py`, `publication/diagnostics/`, `publication/justfile`, `tests/`, `exercises/cases/`, `exercises/templates/eval/model_ruler.py`, `.config/`, `.ethos/profile.toml`, `.agents/skills/activation.toml`, `.gitignore`, `.gitattributes`, `LICENSE`. No book text, release, tag or publication changes.
