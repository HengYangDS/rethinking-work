# Tasks: r65-screen-surface

## 1. Presentation modules

- [x] 1.1 Write `publication/presentation.py`: `SCHEMA_VERSION`, `Problem`, `Refused`, `Section`, `Result`, `Parser`, `emit`, `configure` and the logger handler; frame layout (label column, display-width wrap on a terminal, colour gate), JSON document (2-space indent, declared order, trailing newline), `LOG_FORMAT` override.
- [x] 1.2 Write `exercises/templates/eval/presentation.py` with the same contract beside `model_ruler.py`, standard library only.
- [x] 1.3 Add `tests/test_presentation.py`: document key order and indentation, refusal `problem` object, human frame labels and state, wrap on a terminal-width stream, no ANSI off a terminal, colour gate (`NO_COLOR`, `TERM=dumb`), logger JSON lines off a terminal, human records on a terminal and under `LOG_FORMAT=human`, `LOG_FORMAT=json`, levels.
- [x] 1.4 `openspec validate r65-screen-surface --strict` passes with `skip_specs: true` in `.openspec.yaml`, since no requirement text changes.

## 2. Scripts through their presentation module

- [x] 2.1 `publication/acceptance/record.py`: results and refusals through `publication/presentation.py`, `--json`, refusals as problems, check failure as a failed result, `release_pdf` refusal as before; update `tests/test_record.py` and add `--json` and refusal-frame cases.
- [x] 2.2 `publication/supply/manifests.py`: results and refusals through the module, `--json`; update `tests/test_supply.py` and add `--json` and refusal-frame cases.
- [x] 2.3 `publication/diagnostics/page_diagnostics.py`: reports return values, refusals as problems, `--json` for all five commands; `read_rows` reads the new frame and the earlier ledger; update `tests/test_diagnostics.py` and `tests/test_diagnostics_rules.py`; keep `tests/edition.py`'s imports.
- [x] 2.4 `exercises/templates/eval/model_ruler.py`: results through its `presentation.py`, `--json`, per-call lines as info log records on standard error, refusals as problems; update `tests/test_model_ruler.py`; `tests/test_practice_pack.py` inputs cover any new `publication/` file the archive build reads.

## 3. Declaration and notes

- [x] 3.1 Record the `[screen] modules` deferral in `design.md` and `proposal.md`: the pinned ETHOS
      0.2.0-beta.15 rejects the key as `extra_forbidden:screen` and an invalid profile blocks every prewrite;
      the rebind to ETHOS 0.2.0-beta.18 adds the two presentation modules.
- [x] 3.2 Update `publication/README.md` and `exercises/templates/eval/README.md` for the new module, `--json` and `LOG_FORMAT`; check the book prints no output literal that changed.
- [x] 3.3 Run the ETHOS scan on the lane and confirm no `screen-output` or `structured-logging` gap, and no `[screen] modules` entry naming nothing.

## 4. Closeout

- [ ] 4.1 Run the repository's checks (light tests, format check, `openspec validate --strict`), commit through `commit.sh`, archive the change, prove, land on `dev`, closeout, publish `dev` and retire the lane.
