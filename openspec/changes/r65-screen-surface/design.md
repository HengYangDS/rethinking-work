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
- `presentation.Parser` is an `argparse.ArgumentParser` (`allow_abbrev=False`, so `--j` is not silently `--json`)
  whose `error` raises `Refused`, so a usage refusal is the same result as any other and `--json` gets its
  document. `_options(arguments)` keeps the arguments before any `--` terminator: `wants_json(arguments)` decides
  the output format for a refusal from them, and `refuse_help(arguments)` refuses `--help` together with `--json`
  as a problem (status 2) only when both are among them; a successful parse uses `options.json`. The parser's own
  help action (`-h`, `--help`, and a concatenated short cluster such as `-hh`) is a `_Help` action that raises the
  same refusal when `json_state` records that the document was asked for, and subcommand parsers share the
  parent's state, so no spelling of help prints plain text beside a JSON document.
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
On a terminal the display width is the stream's own terminal width (`os.get_terminal_size(stream.fileno())`, when
positive), then a positive `COLUMNS`, then 80; a value is split into logical lines at its newlines, each wraps at
that width with the continuation lines aligned under the value column, and a `Section`'s lines wrap under their
two-space indent; tabs in a wrapped value or section line expand to eight-cell tab stops measured from the line's
start column, as a terminal lays them out, and stay literal off a terminal, where nothing is wrapped. The state word is coloured (green `ok`, red `failed`
or `refused`) only when the stream is a terminal, `NO_COLOR` is unset and `TERM` is not `dumb`.

### The logger

`configure(program, debug=False, stream=None)` sets one handler on the logger named `program` — the program's
own name, `record.py` and so on — with level `DEBUG` when `debug` is set and `INFO` otherwise. The handler
writes to standard error (or `stream` for a test). At each record it chooses the format: `LOG_FORMAT` when it is
`human` or `json`, else a human record when the stream is a terminal and a JSON object on one line otherwise.
A JSON line is `{"level": "info", "logger": "model_ruler.py", "message": "...", ...attributes}` with levels
`error`, `warn`, `info`, `debug`; a human record is `info: message key=value ...`. Attributes go through the
`extra` mapping and `record.__dict__`; a value that is not a string, number, boolean or null — an object or a
non-finite number — is written as its `str`. An attribute named `level`, `logger` or `message` is written as
`extra_<name>` so it cannot replace the record's own level, logger or message; where that name is already an
attribute's own name or an earlier renamed one, `extra_` is prefixed again until the name is free, so every
attribute keeps a value and one output name. A result is never logged.

### Each script

- **`record.py`** (`review`, `release`; `--json`): `review` returns `ok` with `record` and `appended` (the number
  of entries added); `release` with `record`, `version`, `before` and `removed`. The `--check` step runs before
  the result is emitted: a check that exits non-zero restores the record and returns a failed result whose problem
  says the record is restored (status 1); a check that cannot start restores it and says so (status 1). The
  module's in-process `release_pdf()` catches a `Refused`, renders it as a refusal on standard error and exits 2,
  as the justfile's `_read-pdf` expects; a `[release]` table that is not a list holding one table is refused the
  same way. A fields file or record that cannot be read or decoded is a refusal naming that file. The `--check`
  child's standard output and error are captured, each nonempty stream on its own line: its output is logged as
  an info record on success and put in the problem's evidence on failure, so the JSON document stays the only
  text on standard output.
- **`manifests.py`** (`fonts`, `packages`; `--json`): `fonts` returns a `fonts` section of rows `{name, state}`
  (`present` or `installed`); `packages` returns `state` (`present` or `installed`) and a `packages` section of
  rows `{package, state}`. A refusal exits 1, as `fail` did. `fetch` has the command write a fresh file beside
  the target, removed on any failure, and replaces the target only once the download is whole and its checksum
  matches, so a file left by an earlier run is never taken for this download. A fetch command that cannot
  start (a missing program, a command that does not split, or an address with a NUL byte), that writes no file,
  or whose archive is missing is a problem saying so; its output is captured, its two streams on separate lines,
  logged as an info record, and its last lines go in the problem's evidence when it fails. Every fetch failure
  uses the default impact: nothing from the failed item was installed and earlier work remains; only the checksum
  mismatch says the failed download was removed.
- **`page_diagnostics.py`** (`ledger`, `slack`, `tails`, `check`, `all`; `--json`): the reports return values
  instead of printing. `ledger` returns `total_pages` and either a `rows` section (six cells each, tab separated
  in the frame) or, against a baseline, a `changed` section of `row`, `title`, `pages`, `last_page_lines` and
  `span`. `slack` returns `body_line`, `text_bottom` and a `chapters` section (each chapter's row, with the
  per-page rows under `--each`). `tails` returns a `pages` section. `check` returns a `rules` section of rows
  `{rule, findings, declared}`, where `declared` maps each name the rule declares to its value; the `short pages
(free lines)` finding for a page is `{pt, free_lines}` so both formats report the same measure. `all` returns
  the ledger's fields followed by the `rules` section, from one evaluation and one read as before. `read_rows`
  accepts the frame this command now prints and the earlier bare ledger (`total pages N` and rows), so a ledger
  saved from an earlier build still serves as a baseline; it matches rows by their integer number (so `01` names
  row 1), refuses a file that cannot be read as UTF-8, a comparison frame (one holding `changed:`, whose impact
  says the omitted rows have no measurements and whose fix says to save the full ledger without `--baseline`), a
  repeated row number and a ledger with no data rows, and validates a row's numbers when it reads them, naming a
  bad row. `slack` measures only the pages of the chapters it reports, and `slack` and `tails` refuse a page
  with no body line as a problem (status 2) and name the pages. A `SystemExit` raised by a layout rule (a page
  with no body line, a missing mark or declaration) becomes the refusal `a rule cannot be measured on this PDF`
  (status 2). The reports live in `page_reports.py` beside it and `page_diagnostics.py` is their command line,
  so each file stays under the 500-line code ceiling.
- **`model_ruler.py`** (`--check`, `--score`, `--ask`; `--json`): `--check` returns a `checks` section (one row
  per task and known query: `{task, name, verdict, reason, should}`) and `ok` when every verdict is as expected
  (else status 1). `--score` returns `verdict`, `reason` and `ok` (status 1 on `fail`). `--ask` logs one info
  record per call (brief, run, verdict, reason, cost) through the logger on standard error and returns a `briefs`
  section of one summary row per brief (`passes`, `repeats`, `cost_usd`, `unknown_cost`, `silent`), `ok` when at
  least one answer came back (else status 1). A host cost that is not a finite number counts as unknown (null in
  the document); the total stays unrounded in the result and is rounded only in the human line, which prints two
  decimals; a total that overflows a float is unknown too — null in the document, and the human line says the
  host's estimates overflow the total. The refuses — missing program, a ruler that cannot score, missing briefs, an unreadable query file, a
  `runs` path that is a symbolic link or not a directory — are problems with status 2.

## Risks / Trade-offs

- **Two copies of the presentation module.** The template ships alone and the repository publishes no runtime
  package to it; the copy is deliberate. Both are short and covered by `tests/test_presentation.py`, which runs
  its cases against both modules.
- **Output text changes for people.** The frame adds a `command: state` line and labelled lines; tests and
  READMEs that held the old lines follow. A ledger saved before this change still reads as a baseline.
- **`model_ruler.py --ask` progress lines move from standard output to standard error** as log records; the
  reader's `runs/results.tsv` and final summary stay where they were.
- **Wrapping and colour are tested through a fake terminal stream**, not a real terminal.
- **`--help` and `--json` together are refused** rather than answered with a JSON-encoded help text: the help
  text is argparse's, and a JSON refusal is the one document shape a caller has to parse.

## What was not done

- No shared runtime renderer imported across the two trees: the templates ship alone.
- The `SystemExit` messages of `layout_rules.validate` and the layout rules stay in the rule layer, where
  `test_layout` reads them as a fixture or build error; at the report boundary `rules_section` turns them into
  a refusal so `check` and `all` answer in the same contract as every other refusal.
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

## Independent review

One independent review of the whole change (`3260c505..751c1584`, seven files) ran through the `ocr` CLI on
2026-12-20 with provider `ucloud-gpt`, model `gpt-6.3-astra`, status `complete`: 25 comments, 5 high, 15 medium
and 5 low. Each was checked against the code, agreed with, fixed there, and covered by a regression test. The
reviewer's raw result is in the lane's local evidence; the answers are:

1. `model_ruler.py` `--j` accepted by argparse but the raw scan left `json_output` false — `Parser` sets
   `allow_abbrev=False` and the parsed `options.json` decides (`test_an_abbreviated_long_option_is_refused`).
2. `model_ruler.py` built the three notes twice on a timeout — the duplicate construction is removed.
3. `presentation.py` (eval) measured `shutil.get_terminal_size()`, which reads `sys.__stdout__` — `_columns`
   reads `os.get_terminal_size(stream.fileno())`, then `COLUMNS`, then 80
   (`test_columns_come_from_the_stream_itself`).
4. `presentation.py` (publication) counted embedded newlines in evidence as display cells — each logical line
   wraps and continues at the value column
   (`test_each_logical_line_of_a_value_wraps_and_continues_at_the_value_column`).
5. `record.py` (and `manifests.py`, `page_diagnostics.py`) scanned raw tokens for `--json`, disagreeing with
   argparse on `--` and abbreviations — `wants_json` stops at `--` and the parsed flag decides
   (`test_wants_json_stops_at_the_terminator`, `test_a_double_dash_ends_the_options_so_json_names_no_flag`).
6. `model_ruler.py` serialized a non-finite host cost as bare `NaN` — a non-finite cost is unknown, null in the
   document (`test_a_non_finite_host_cost_is_unknown_in_both_streams`).
7. `model_ruler.py` rounded the cost before formatting — the total is unrounded and rounds only when the human
   line prints it (`test_the_estimate_is_rounded_only_when_the_frame_shows_it`).
8. `presentation.py` (eval) did not wrap Section lines on a terminal — they wrap under the two-space indent
   (`test_section_lines_wrap_under_their_indent_on_a_terminal_and_not_off_it`).
9. `model_ruler.py --json --help` printed argparse help and exited 0 — `refuse_help` refuses the pair as a
   problem in both orders (`test_help_with_json_is_refused_and_help_alone_is_not`,
   `test_json_with_help_is_refused_in_both_orders`).
10. `presentation.py` (eval) crashed on a non-scalar logging attribute — `_attribute` writes a non-scalar or
    non-finite value as text (`test_non_scalar_and_non_finite_attributes_are_written_as_text`).
11. `manifests.py` let a fetch that cannot start or does not tokenize escape — both become problems
    (`test_a_fetch_command_that_cannot_start_is_a_json_refusal`,
    `test_a_fetch_command_that_does_not_parse_is_a_json_refusal`).
12. `manifests.py` default impact promised nothing changed after partial installation — it now says nothing from
    the failed item was installed and earlier work remains.
13. `record.py` let a non-UTF-8 fields file or a missing record escape — `text_of` refuses either, naming the
    file (`test_an_unreadable_fields_file_is_a_json_refusal`, `test_a_missing_record_is_a_json_refusal`).
14. `page_diagnostics.py` accepted a comparison frame as a baseline and silently found no changes — `read_rows`
    refuses a frame holding `changed:` and a ledger with no rows
    (`test_a_comparison_saved_as_a_baseline_is_refused`, `test_a_ledger_with_no_rows_is_refused`).
15. Same as 10 in `publication/presentation.py`.
16. `presentation.py` let logging attributes `level` or `logger` overwrite the record's own metadata — those keys
    are written as `extra_level` and `extra_logger` (`test_output_names_keep_their_meaning_over_attributes`).
17. `page_diagnostics.py` accepted a superscript digit then crashed in `int()` — row numbers are parsed when the
    row is validated (`test_a_superscript_digit_in_a_row_is_refused_by_name`).
18. `record.py` crashed on a `[release]` table that is a dict — the shape is checked before `rows[0]`
    (`test_a_record_without_a_release_pdf_digest_is_refused`).
19. `manifests.py` hashed a download that wrote no file — the file is checked before hashing
    (`test_a_fetch_that_writes_no_file_is_a_json_refusal`).
20. Same as 3 in `publication/presentation.py`.
21. `model_ruler.py --json --score` on an unreadable query file raised a traceback — it is a refusal
    (`test_an_unreadable_query_file_is_a_json_refusal`).
22. `record.py --json --check` let the check's output mix into the JSON document — the child's streams are
    captured, logged on success and put in the evidence on failure
    (`test_a_noisy_check_keeps_standard_output_for_the_document`,
    `test_a_noisy_failed_check_puts_its_output_in_the_problem`).
23. `manifests.py` inherited the fetch child's streams — they are captured and logged, and its last lines go in
    the problem's evidence on failure (`test_a_noisy_fetch_keeps_standard_output_for_the_document`,
    `test_a_failed_fetch_puts_its_output_in_the_problem`).
24. `page_diagnostics.py` reported short pages in points under a free-lines label and omitted declared values in
    JSON — `short_pages` gives `{pt, free_lines}` and each rule row carries `declared`
    (`test_check_json_states_thresholds_and_both_short_page_measures`).
25. `page_diagnostics.py` `tails` and `slack` raised `SystemExit` on a page with no body line — `measured_feet`
    refuses it as a problem naming the pages (`test_tails_on_a_blank_page_is_a_json_refusal`).

### Re-check after the answers

A second independent pass over the answer commit and the review record (`751c1584..842322f`, eleven files) ran
through the `ocr` CLI on 2026-12-21 with the same provider and model, status `complete`: 19 comments, 15 medium
and 4 low. Each was checked against the code, agreed with, fixed there, and covered by a regression test:

1. An attribute named like an output key collided with an attribute already named `extra_<key>` and one dropped
   the other — `_attributes` reserves the original names first and prefixes `extra_` again until the name is
   free, in both copies (`test_an_attribute_that_already_uses_the_output_prefix_keeps_both_values`).
2. A stream reporting zero columns disabled wrapping even with `COLUMNS` set, and `shutil.get_terminal_size`
   could read `sys.__stdout__` — `_columns` accepts only a positive stream width, then a positive `COLUMNS`,
   then 80 (`test_columns_fall_back_to_the_declared_width_then_eighty`).
3. Joining a child's two streams without a line boundary could read `errors: 12 warnings` — `_printed` puts
   each nonempty stream on its own line in `record.py` and `manifests.py`
   (`test_two_streams_of_a_failed_check_keep_a_line_between_them`,
   `test_two_streams_of_a_failed_fetch_keep_a_line_between_them`).
4. A comparison frame's refusal described the opposite failure — its impact now says the omitted rows have no
   measurements and its fix says to save the full ledger without `--baseline`
   (`test_a_comparison_frame_refusal_explains_the_missing_measurements`).
5. `report_slack`'s docstring called a comparison a usable baseline — it now explains numbering with a manually
   filtered six-column ledger.
6. The help scan ran past `--` in both copies — `_options` cuts at the terminator for `wants_json` and
   `refuse_help`, in every script's `main`, and a parser takes `--help` after `--` as a positional filename
   (`test_help_after_the_terminator_is_a_positional_value`,
   `test_help_after_the_terminator_names_a_fields_file`,
   `test_help_after_the_terminator_names_the_pdf`).
7. `-hh` still printed plain help and exited 0 — the parser's `_Help` action refuses when the JSON document was
   asked for, before and after `--json`
   (`test_help_spelled_by_short_options_refuses_when_json_is_asked_for`,
   `test_json_with_help_is_refused_in_both_orders`).
8. Two costs near the float maximum summed to infinity and wrote bare `Infinity` — an overflowed total is null
   in the document and named as such in the human line
   (`test_an_overflowing_cost_total_is_unknown_in_both_streams`).
9. `fetch` took a file left at the target by an earlier run for this download in both the fonts and packages
   paths — the command writes a fresh `.fetch` file beside the target, removed on any failure, and replaces
   the target only once the download is whole (`test_a_file_left_by_an_earlier_download_is_not_taken_for_this_one`,
   `test_a_package_archive_left_by_an_earlier_download_is_not_taken_for_this_one`).
10. Explicit fetch impacts bypassed the partial-installation message — failures use the default impact; only
    the checksum mismatch names the removed download
    (`test_a_later_font_failure_keeps_the_earlier_font_and_says_so`).
11. Same as 6 in `record.py` (`test_help_after_the_terminator_names_a_fields_file`).
12. `report_slack` measured every ledger chapter's pages before filtering — only the selected chapters' pages
    are measured (`test_slack_selects_chapters_without_measuring_the_others`).
13. `read_rows` accepted `01` and a full-width digit as row 1 and let a repeated number replace a row — rows
    are matched by their integer number and a repeated number is refused
    (`test_zero_padded_and_fullwidth_row_numbers_match_by_value`,
    `test_a_ledger_file_that_repeats_a_row_number_is_refused`).
14. A ledger file that is not UTF-8 raised a traceback — it is refused naming the file
    (`test_a_ledger_file_that_is_not_utf8_is_a_json_refusal`).
15. Same as 6 in `page_diagnostics.py` (`test_help_after_the_terminator_names_the_pdf`).
16. A tab in a value or section line was counted as one cell and overflowed the terminal — tabs expand to
    eight-cell stops on a terminal and stay literal off it
    (`test_a_tab_expands_to_columns_on_a_terminal_and_stays_literal_off_it`).
17. Same as 7 in the scripts' parsers and subcommand parsers
    (`test_help_spelled_by_short_options_with_json_is_a_json_refusal`,
    `test_help_refusal_reaches_subcommand_parsers`).
18. An address with an embedded NUL byte raised `ValueError` outside the launch handler — the handler catches
    it as a fetch that cannot start (`test_an_address_with_a_nul_byte_is_a_json_refusal`).
19. A `SystemExit` from a layout rule escaped `check --json` and `all --json` — `rules_section` turns it into
    the refusal `a rule cannot be measured on this PDF`
    (`test_rules_section_turns_a_rule_system_exit_into_a_refusal`).
