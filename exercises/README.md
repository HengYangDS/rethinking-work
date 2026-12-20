# Companion exercises

**When to use:** You are adding or changing a companion exercise, or checking that the examples the book prints
still show their stated outcomes.

**Applies to:** the maintainer, and anyone working in this directory.

The route: [Layout](#layout) names what each folder holds, [Check every example](#check-every-example) runs them,
and [Add or change an example](#add-or-change-an-example) says what a change commits.

These are synthetic worked examples and working materials for the book 《重新理解工作》. They hold no business data
and need no credentials or model service, except `templates/eval/model_ruler.py --ask`, which calls a model
through a signed-in host. Readers start from the book's companion appendix, which lists each exercise with the
chapter that uses it.

**Terms**

- **Case** means one folder under `cases/`: its inputs, its query or code, and its `expected-*` results.
- **Ruler** means one runnable scoring script under `templates/eval/`.

## Layout

- `cases/<name>/`: one runnable example each.
- `cases/<name>/exercise.zh.md`: a case's question sheet, when it is too long for the book.
- `cases/historical-snapshot/session/`: the agent sessions that the book's chapter 「从头到尾做一遍」 reports; `control/` keeps
  their answer reports as returned and they are never edited; `control/model-light-query.sql` carries the
  correction listed in the session README.
- `templates/`: the brief and checkpoint templates the book cites (`*.zh.md`) and `eval/`, three runnable rulers.
- `assessment/transfer-cases.zh.md`: transfer cases.
- `assessment/<name>-cases.zh.md` that have a `<name>-views.zh.md`: questions without a single answer and their
  reference views, paired by their `###` headings.

## Check every example

From the repository root:

```sh
just --justfile publication/justfile exercises
```

From the practice pack's folder in an unpacked edition archive, which has no `publication/` directory, run the command
that the folder's reader note gives; it names the Python line the checks run on.

That command runs `tests/test_exercises.py` only. It runs the cases in `cases/` and holds the printed copies of the
`export-regression` agent files; of `assessment/` it checks only that each question sheet has its views. It passes
when each case shows its stated outcome, the deliberate failures included. The answers that the assessment sheets
print for a changed input are run by `tests/test_printed_answers.py` in the repository, not in the pack; the views of
`derivation-cases.zh.md` and `leading-cases.zh.md` are judgements that no run can check, and are read by hand. It does not run the rulers under `templates/eval/`: `tests/test_model_ruler.py` (run by the repository's
`test` task, not shipped in the pack) checks `model_ruler.py --check`, while the promptfoo and Inspect examples in
`book/parts/evaluate.typ` have no automated check. The check uses the installed tools that the reader note names
and installs nothing.

## Add or change an example

Commit an example's inputs, its query or code, and its `expected-*` files together. Where a case has a
`make_inputs.py`, that file writes the case's input CSV files: change the script, not the files, and run it again
from inside the case directory (`python3 -I make_inputs.py .`); a check compares a fresh run with the tracked files.
Two cases keep their stated results in `expected-*` files; the others keep them as literals in
`tests/test_exercises.py` (or the case's own test), and `expected-values.csv` is read by
`tests/test_model_ruler.py`. The tests read those; prose in the book and the assessment sheets also prints some
results, so when an example's output changes, search for the old value there too.
