# Tasks

Scope: the six defects the audit found, and the fifteen book items named in 5.1. The release, its tag and its pages
belong to the release Change; this Change ends with `dev` carrying the repairs and the gates green.

## 1. Acceptance tags

- [x] 1.1 `tests/test_acceptance.py` fails, naming the tag, when a `v<major>.<minor>.<patch>` tag carries no signature
      or no tag date; the baseline still comes from the signed tags. Done when a test makes an unsigned tag and the check
      names it.

## 2. Page reports

- [x] 2.1 The page report takes chapter numbers from the book's own marks and refuses a baseline row that is not one;
      done when a test passes a ledger with a missing chapter and the report numbers by the book, and a malformed row is
      refused by name.
- [x] 2.2 The page report caches the feet it computes, and one invocation reads the PDF once for its page boxes and once
      for its text; done when a logged `pdftotext` in an `all` invocation shows one read of each.
- [x] 2.3 The page report declares its options once; done when every option works before and after the subcommand and
      the duplicated declaration is gone.

## 3. Exercise tooling

- [x] 3.1 `model_ruler --ask` clears the previous run's kept queries before writing the new ones; done when a second run
      leaves only its own `runs/*.sql`.

## 4. Edition archive

- [x] 4.1 `edition-archive` removes only the archive of the version being built; done when an earlier version's archive
      survives a later build.

## 5. The book

- [ ] 5.1 The fifteen items the evidence names are each handled, repaired or kept with its reason in the change's
      design: the four the release sample counted (its `sample/errors.tsv`, AW1, AW2, AW3, CW1), the seven the exercise
      run of 2026-12-14 found (its `findings.md`, the table 「书要改（7）」), and the four premises or version statements
      (items 8-11 of the same file). Two of the last four are environment or version differences rather than errors, so
      their handling is a sentence or a recorded reason, not an edit.
- [x] 5.2 The typography the gates do not hold is corrected where it is wrong. The space after a reference call is not
      wrong: read against the built 1.0.1 PDF, `附录 D 有` and `Ollama 就是` print one space, which is the separation the
      layout sets between Chinese and Latin. The repeated blank lines were collapsed in `book/parts/growth.typ` and
      `book/parts/model.typ` (33d107a).
- [ ] 5.3 The book stays within its page ceiling and every chapter's first page keeps its place; done when the page
      report and the layout tests pass on the head.
