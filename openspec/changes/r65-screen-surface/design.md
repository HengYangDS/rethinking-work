## Context

ETHOS's repository paradigm reports seven Screen Surface gaps in this repository (2026-12-21):

| file                                          | screen-output       | structured-logging  |
| --------------------------------------------- | ------------------- | ------------------- |
| `publication/acceptance/record.py`            | direct stdout write | direct stderr write |
| `publication/supply/manifests.py`             | direct stdout write | direct stderr write |
| `publication/diagnostics/page_diagnostics.py` | direct stdout write | —                   |
| `exercises/templates/eval/model_ruler.py`     | direct stdout write | direct stderr write |

The standard is the `Screen Surface` section of ETHOS's `docs/governance/product-design-contract.md` (2026-12-20):

- a result is one value rendered twice by the program's presentation module: a human frame for a person and a
  JSON document for a program;
- the JSON document is one object on standard output per invocation, a refusal included: two spaces of indent,
  declared key order, one trailing newline, `schema_version` first (an integer), then the outcome `ok` (a
  boolean), then the declared keys; a refusal carries a `problem` object of title, evidence, impact and fix;
- the human frame names the command and its state first, then each reason, then the next command or the fix;
  labelled fields align in one label column and wrap to the display width (terminal width, then `COLUMNS`, then
  80, East Asian wide characters counted as two cells); no ANSI escape and no line cut when the stream is not a
  terminal; colour only on a terminal with `NO_COLOR` unset and `TERM` not `dumb`; a refusal states one problem
  as title, evidence, impact and fix;
- diagnostics that are not a result go to standard error through `logging`, configured once in the presentation
  module: a human record on a terminal, one JSON object per line otherwise, `LOG_FORMAT` (`human` or `json`)
  overriding; levels error, warn, info and debug, info the default and debug enabled by the caller; structured
  attributes, never a secret, never a result.

## Goals / Non-Goals

**Goals:**

- The four scripts write standard output and standard error only through a presentation module; the ETHOS scan
  reports no gap. The `[screen].modules` declaration lands with the ETHOS 0.2.0-beta.18 rebind.
- Each script renders a result as a human frame or, with `--json`, a JSON document; refusals carry one problem.
- Diagnostics go through the Python `logging` module configured in the presentation module, with `LOG_FORMAT`.

**Non-Goals:**

- No shared renderer library shipped across `publication/` and the exercises template: the template ships in the
  edition archive without `publication/`.
- No change to what each script decides, writes to disk or exits with beyond the result rendering.
- No spec requirement text changes; `skip_specs` records it.

## Decisions

### One presentation module per program; two files

`publication/presentation.py` serves `record.py`, `manifests.py` and `page_diagnostics.py`, the three scripts of
the `publication` package that write to the screen. `exercises/templates/eval/presentation.py` serves
`model_ruler.py`: the exercises template is copied into a reader's folder and shipped in the edition archive
where there is no `publication/` directory, so it carries its own copy of the same contract. ETHOS publishes no
shared renderer library for products to import (R-65 design §7: "the shared part is the contract and the check,
not code"); the two files are the price of the pack standing alone. Both import only the standard library, and
`tests/test_standard_library.py` holds the template's imports to what sits beside it.

### The `[screen]` declaration waits for ETHOS 0.2.0-beta.18

The product design contract has a repository name the modules that write its screen streams under
`[screen] modules` in `.ethos/profile.toml`. The repository is pinned to ETHOS 0.2.0-beta.15, whose profile model
refuses the key (`extra_forbidden:screen`), and a profile that is invalid blocks every prewrite decision
(`repository_profile_invalid`). The ETHOS source checkout at `2dca279f2` reports no `screen-output` or
`structured-logging` gap for the lane without the declaration, because the presentation modules write through a
stream variable and match none of the paradigm's screen patterns. The declaration therefore belongs to the
Change that rebinds this repository to a release carrying Screen Surface, and this Change records it as a
follow-up instead of leaving the profile invalid under the pinned tool.

### The value: `Result`, `Section`, `Problem`

```python
Result(command: str, ok: bool, fields: tuple[tuple[str, object], ...] = (), next: str | None = None,
       problem: Problem | None = None)
Section(label: str, rows: tuple[object, ...], lines: tuple[str, ...])
Problem(title: str, evidence: str, impact: str, fix: str)
Refused(Exception)        # a Problem and the exit status; the command's main catches it
```

- `Result` is the one value. A field value is a scalar (string, number, boolean) shown as `label: value` or a
  `Section`: its rows are the JSON array and its lines the human block, indented two spaces under `label:`.
- `Problem` is one refusal. `Refused` carries it out of the middle of a command to `main`, which renders it as a
  refused result: `ok: false` and `problem` in the document; the title, evidence, impact and fix as labelled
  fields of the frame.
- `presentation.Parser` is an `argparse.ArgumentParser` whose `error` raises `Refused`, so a usage refusal is
  the same result as any other and `--json` gets its document.
- `emit(result, json_output, stream=None)` writes the document to standard output when `json_output` is set, a
  refused result to standard error, or any other result to standard output; it returns the exit status: 0 for
  `ok`, else the status the result carries (1 for a failed check or verdict, 2 for a refusal).

### The document

```json
{
  "schema_version": 1,
  "ok": true,
  "command": "record.py review",
  "record": "publication/acceptance/reviews.toml",
  "appended": 2
}
```

Keys in declared order: `schema_version`, `ok`, `command`, the fields in the order given, `next` when present,
`problem` for a refusal (`title`, `evidence`, `impact`, `fix`). `json.dumps(..., indent=2, ensure_ascii=False)`
plus one newline; the only JSON emitted by a script is the presentation module's.

### The frame

```
record.py review: ok
record: publication/acceptance/reviews.toml
appended: 2
```

First line `command: state` (`ok`, `failed`, `refused`); then each labelled field with its label and colon
padded to one column; a `Section` prints its label and colon, then its lines indented two spaces; then `next:`.
On a terminal the value of a field wraps at `shutil.get_terminal_size()` with the continuation lines aligned
under the value column; off a terminal no line is wrapped. The state word is coloured (green `ok`, red `failed`
or `refused`) only when the stream is a terminal, `NO_COLOR` is unset and `TERM` is not `dumb`.

### The logger

`configure(program, debug=False, stream=None)` sets one handler on the logger named `program` — the program's
own name, `record.py` and so on — with level `DEBUG` when `debug` is set and `INFO` otherwise. The handler
writes to standard error (or `stream` for a test). At each record it chooses the format: `LOG_FORMAT` when it is
`human` or `json`, else a human record when the stream is a terminal and a JSON object on one line otherwise.
A JSON line is `{"level": "info", "logger": "model_ruler.py", "message": "...", ...attributes}` with levels
`error`, `warn`, `info`, `debug`; a human record is `info: message key=value ...`. Attributes go through the
`extra` mapping and `record.__dict__`; a value that is not a string, number, boolean or null is written as its
`str`. A result is never logged.

### Each script

- **`record.py`** (`review`, `release`; `--json`): `review` returns `ok` with `record` and `appended` (the number
  of entries added); `release` with `record`, `version`, `before` and `removed`. The `--check` step runs before
  the result is emitted: a check that exits non-zero restores the record and returns a failed result whose problem
  says the record is restored (status 1); a check that cannot start restores it and says so (status 1). The
  module's in-process `release_pdf()` catches a `Refused`, renders it as a refusal on standard error and exits 2,
  as the justfile's `_read-pdf` expects.
- **`manifests.py`** (`fonts`, `packages`; `--json`): `fonts` returns a `fonts` section of rows `{name, state}`
  (`present` or `installed`); `packages` returns `state` (`present` or `installed`) and a `packages` section of
  rows `{package, state}`. A refusal exits 1, as `fail` did.
- **`page_diagnostics.py`** (`ledger`, `slack`, `tails`, `check`, `all`; `--json`): the reports return values
  instead of printing. `ledger` returns `total_pages` and either a `rows` section (six cells each, tab separated
  in the frame) or, against a baseline, a `changed` section of `row`, `title`, `pages`, `last_page_lines` and
  `span`. `slack` returns `body_line`, `text_bottom` and a `chapters` section (each chapter's row, with the
  per-page rows under `--each`). `tails` returns a `pages` section. `check` returns a `rules` section of
  `{rule, findings}`; `all` returns the ledger's fields followed by the `rules` section, from one evaluation and
  one read as before. `read_rows` accepts both the frame this command now prints and the earlier bare ledger
  (`total pages N` and rows), so a ledger saved from an earlier build still serves as a baseline.
- **`model_ruler.py`** (`--check`, `--score`, `--ask`; `--json`): `--check` returns a `checks` section (one row
  per task and known query: `{task, name, verdict, reason, should}`) and `ok` when every verdict is as expected
  (else status 1). `--score` returns `verdict`, `reason` and `ok` (status 1 on `fail`). `--ask` logs one info
  record per call (brief, run, verdict, reason, cost) through the logger on standard error and returns a `briefs`
  section of one summary row per brief (`passes`, `repeats`, `cost_usd`, `unknown_cost`, `silent`), `ok` when at
  least one answer came back (else status 1). The refuses — missing program, a ruler that cannot score, missing
  briefs, a `runs` path that is a symbolic link or not a directory — are problems with status 2.

## Risks / Trade-offs

- **Two copies of the presentation module.** The template ships alone and the repository publishes no runtime
  package to it; the copy is deliberate. Both are short and covered by `tests/test_presentation.py`, which runs
  its cases against both modules.
- **Output text changes for people.** The frame adds a `command: state` line and labelled lines; tests and
  READMEs that held the old lines follow. A ledger saved before this change still reads as a baseline.
- **`model_ruler.py --ask` progress lines move from standard output to standard error** as log records; the
  reader's `runs/results.tsv` and final summary stay where they were.
- **Wrapping and colour are tested through a fake terminal stream**, not a real terminal.

## What was not done

- No shared runtime renderer imported across the two trees: the templates ship alone.
- The `SystemExit` messages of `layout_rules.validate` stay: they report a programming or fixture error to
  `test_layout` and the report alike, not a command's refusal of its input; the check does not report them.
- No colour or wrapping test through a real terminal: the presentation tests use a stream whose `isatty()` is
  true, so the terminal branch is covered without a pseudo-terminal.

## Verification

- The ETHOS fleet scanner (`build/runtime/work/ux-conformance/scan_screen_gaps.py`, run with the Python of the
  ETHOS source checkout at `2dca279f2`) reports no `screen-output` or `structured-logging` gap for the lane
  (total 0 at commit `05e6786`), with no `[screen] modules` entry to name nothing.
- `tests/test_presentation.py` holds the frame, document and logger contract.
- The existing script tests hold the behaviour each script's docstring promises; the changed output text is
  updated in them, and `--json` and refusal tests are added beside them.
- `openspec validate --strict`, the format check and the repository's tests pass on the lane.
