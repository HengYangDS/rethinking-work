## 1. Record, supply and diagnostics

- [x] 1.1 Move the record's field shapes, coverage, trimming and PDF digest into `publication/acceptance/record.py`, clean a failed temporary, restore `_record` on any failure and test them. Complete when the record tests pass.
- [x] 1.2 Add `publication/supply/manifests.py`, use it from `ci-supply` with extract-after-verify, and test it offline. Complete when the supply tests pass.
- [x] 1.3 Refuse empty breaks in `body_top` and remove unused re-exports. Complete when the diagnostics tests pass.

## 2. Edition build, prose gate and exercises

- [x] 2.1 Replace sed placeholder filling with literal Python replacement and compare build inputs exactly. Complete when the archive tests pass.
- [x] 2.2 Read `vale.ini` in the prose gate test, narrow `[*.typ]`, allow two bracket levels and fix the three style rules with cases. Complete when the prose gate and Vale pass.
- [x] 2.3 Fix the exercise SQL files and the three recorded session queries, add fixture tests and update the session README. Complete when the exercise tests pass.

## 3. Configuration, CI, hygiene and runtime

- [x] 3.1 Add timeouts to the two gates, reasons to `verification.toml`, trigger words and pre-reads to the prose Skill, upload names to `pipeline.cue`, and correct `.gitignore`, `.gitattributes` and the licence text; regenerate `verify.yml`. Complete when the layout checks pass.
- [x] 3.2 Fix `model_ruler.py` and `tests/edition.py` output limits, timeouts, `runs`, empty paragraphs and stderr draining. Complete when their tests pass.
