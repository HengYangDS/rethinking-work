# Tasks

Scope: the six defects the audit found. The fifteen book items went to the release Change `release-1-0-1`, which
owns the 1.0.1 book and its pages; this Change ends with `dev` carrying the repairs and the gates green.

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

- [x] 5.2 The typography the gates do not hold is corrected where it is wrong. Nothing is wrong: read against the
      built 1.0.1 PDF, `附录 D 有` and `Ollama 就是` print one space, which is the separation the layout sets between
      Chinese and Latin, and the repeated blank lines in `book/parts/growth.typ` and `book/parts/model.typ` are runs
      of empty lines that Typst folds, so they change no output and stay as they are.
