## Context

The page report exists so that an editor can learn, from a PDF already built and without a layout run, whether five
of the layout test's rules hold: a character alone on a line, a justified line opened past its bound, a code block
split below the least part, a marked block split below it, and a page left short before a block that opens the next.
Each rule was written in the test and again in the report, with its Typst queries and its declarations, and the copies
had drifted in two places.

## Goals / Non-Goals

The goal is one written copy of each shared rule and of what it reads, used by both consumers. Not in scope: moving
the test's other rules into the report, changing any rule or threshold, and the report's output, which
`tests/test_diagnostics.py` pins and which stays as it was.

## Decisions

- The rules live in the report's module, not in the tests: the report is product tooling that the tests check, and a
  tool does not import from its tests. Each rule is a function of plain data (the PDF's page boxes or text, the
  document facts, the declarations) that returns what breaks it; the test asserts the result is empty, the report
  prints it.
- The module is renamed to `page_diagnostics.py` so that it can be imported, and the tests import it by its package
  path, `publication.diagnostics.page_diagnostics`. pytest's `pythonpath` declares the repository root; a type checker
  resolves the same path from the root with no setting of its own. A folder on the import path instead would need a
  setting in ty as well, and ETHOS refuses a `[tool.ty]` table in `pyproject.toml` (a tool's policy has its own
  carrier), while this repository runs no ty gate. The reader's exercise command imports no test helper, so its plain
  Python is unaffected.
- `FACTS` and `DECLARED` in the module name the queries and declarations the rules read, under the names the test
  already used; `tests/edition.py` takes them into its one evaluation and adds its own.
- A page's body is the report's: its lines after the running head, with a final all-digit line, the page number,
  dropped. The test found the foot as the lowest line above the commonest page-number height; on the 200-page
  edition both give the same foot on every page (read on 2026-12-16 from the build of 2026-12-14). The test of a
  lead-in at a page's end reads the same body, so one definition remains; it reads every line level with the page's
  last body line, where the old test read whichever of two level lines came first in the PDF, so a table's last row
  is read whole. On the same build five pages end in level lines and none ends in a lead-in.
- A page that the rules measure but that has no body line is refused by name in the shared functions (`foot`,
  `lowest`), as the report refused it before, so the test and the report get the same message.
- The report's filter of pages ended by a `<page-turn>` label goes: no source in the book, the layout or the fixtures
  sets that label, so it never filtered a page.
- `tests/test_standard_library.py` holds the files under `publication/` as it holds the tests; only a test may import
  from `publication`, since a reader runs the exercise cases without the root on the path.
- `test_portable_publication_inputs` reads the tracked files under `book/`, `publication/`, `diagrams/` and
  `exercises/`, not every file on disk. Importing the module makes Python write its bytecode beside it, and that
  ignored file holds the host's absolute path; the first proof of this Change failed on it. A clone and a build read
  only tracked files, so they are the inputs. `tracked()` moves from `tests/test_front_door.py` into
  `tests/edition.py`, which both modules use.

## Risks / Trade-offs

The tests now import product code, so an error in the module fails the layout test's collection as well as the
report; that is the coupling this Change wants. A future rule shared by both belongs in the module; a rule only the
test holds stays in the test.

## Migration

The justfile tasks and the README links name the new file; a contributor who ran the old file name by hand runs the
new one.

## Authority

The owner's approval of the repository audit's fix of 2026-12-16; this Change grants no publication, release or tag
authority.
