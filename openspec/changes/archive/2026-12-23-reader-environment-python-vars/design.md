## Context

`reader_environment()` in `tests/test_practice_pack.py` builds the environment for the reader's
commands run by the practice-pack tests. It removed `PYTHONPATH` and `PYTHONHOME` by name and set
`PYTHONNOUSERSITE=1`; the test `test_the_reader_environment_reads_no_inherited_python_path` requires
the `PYTHON*` variables to be exactly that one. A shell that exports `PYTHONDONTWRITEBYTECODE=1` (the
Claude Code tool shell does) fails the test and any full proof started from it.

## Goals / Non-Goals

**Goals:**

- The reader environment holds no inherited `PYTHON*` variable; `PYTHONNOUSERSITE=1` is the one it
  sets.

**Non-Goals:**

- Changing the reader commands or the PATH and VIRTUAL_ENV handling under a test-environment prefix.

## Decisions

- Filter out every name starting with `PYTHON` when copying the process environment, instead of
  listing variables to remove: a list would miss the next variable to arrive.
- Keep the existing test and extend its patched environment with `PYTHONDONTWRITEBYTECODE` and
  `PYTHONUTF8`, so the failure on the old code is the one met on this host.

## Risks / Trade-offs

- [A reader command needs an inherited `PYTHON*` variable] → none does; the test's assertion already
  forbids one, and the reader runs the repository's own Python.

## Review

An independent ocr review of the range `020e9c47..18602a23` reviewed 1 file and reported 0 comments
(`build/evidence/reader-environment/ocr-review.json`).

The extended test failed on the old code with `AssertionError` (`PYTHONDONTWRITEBYTECODE` left) and
passes with the fix; `test_practice_pack` passes.
