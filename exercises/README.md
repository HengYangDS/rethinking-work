# Companion exercises

**When to use:** You are adding or changing a companion exercise, or checking that the examples the book prints
still show their stated outcomes.

**Applies to:** the maintainer's reference; readers start from the book's companion appendix, which lists each
exercise with the chapter that uses it.

The route: [Layout](#layout) names what each folder holds, [Check every example](#check-every-example) runs them,
and [Add or change an example](#add-or-change-an-example) says what a change commits.

These are synthetic worked examples and working materials for the book 《重新理解工作》. They hold no business data
and need no credentials or model service, except `templates/eval/model_ruler.py --ask`, which calls a model
through a signed-in host.

**Terms**

- **Case** means one folder under `cases/`: its inputs, its query or code, and its `expected-*` results.
- **Ruler** means one runnable scoring script under `templates/eval/`; one of the three can call a model.

## Layout

- `cases/<name>/`: one runnable example each, with its inputs, its queries or code, and its `expected-*` results.
- `cases/<name>/exercise.zh.md`: a case's question sheet, when it is too long for the book.
- `cases/historical-snapshot/session/`: the agent sessions that the book's chapter 「从头到尾做一遍」 reports; `control/` keeps their answers as
  returned and is never edited.
- `templates/`: the brief and checkpoint templates the book cites (`*.zh.md`) and `eval/`, three runnable rulers, one
  of which can call a model.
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

The check uses the installed tools that the reader note names and installs nothing. It passes only when each
example shows its stated outcome, the deliberate failures included.

## Add or change an example

Commit an example's inputs, its query or code and its `expected-*` files together. Where a case has a
`make_inputs.py`, that file writes the case's input CSV files: change the script, not the files, and run it again
(`python3 -I make_inputs.py <case directory>`); a check compares a fresh run with the tracked files. The tests read
`expected-*`; no prose, here or in the book, copies a result.
