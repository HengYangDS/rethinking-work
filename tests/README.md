# Publication-input checks

[test_publication.py](test_publication.py) checks the edition's identity, inputs
and navigation, [test_printed_code.py](test_printed_code.py) the code it prints, and
[test_layout.py](test_layout.py) how it is set: lines, paragraphs, tables, sample
boxes and code. All three use the installed
Typst reader on the actual document through [edition.py](edition.py), which
builds it once per test process. [conftest.py](conftest.py) starts that build when a run that holds
one of these checks begins, so the tests before them run meanwhile; a run of other files builds
nothing. [test_edition.py](test_edition.py) holds that start to its limit, its cleanup and its CPU reading. Five layout rules are written once in
[layout_rules.py](../publication/diagnostics/layout_rules.py), with the document
facts and declarations they read in `publication/diagnostics/page_reports.py`,
the page read in `pdf_pages.py` and the command line in `page_diagnostics.py`; the
tests import them by that package path from the repository root, as pytest's
`pythonpath` declares it; the page report applies the same functions to a PDF
already built. Run them with `just --justfile publication/justfile test` from the
repository root. The figures are drawn in that same build, so a checkout
containing only source needs no earlier build.
The proof runs them through the gate that
[the proof profile](../.ethos/profile.toml) declares; see also
[standard library only](#standard-library-only).

The checks read every document fact from one evaluation of the book, run beside
the one compile of the PDF, and each view of the PDF once. That evaluation is
one layout of the book, and each check of an `edition.Edition` subclass must
spend less than half of its CPU time: such a check that lays out the book again
fails the run. The layout specimens of [test_layout_helpers.py](test_layout_helpers.py) compile with system
fonts ignored: the supply holds every face the layout declares, and a family that Typst
still cannot find is a compiler warning, which fails the specimen. Every tool they run
has the deadline that `QUIET` in `edition.py` declares. A fact that fails to
evaluate fails every check, with Typst's message pointing at it.

The checks compare visible attribution, PDF Info and XMP to contextual edition
metadata, including title, subject, author, keywords, language and date.
They require native manuscript content
and every diagram in `diagrams/` drawn once, by a figure with an alternative
text, and reject private host paths in portable inputs (a home directory on
macOS, Linux or Windows, or `/private/tmp/`). Navigation checks require the
contents to list every chapter in reading order, the chapters to follow the parts that `book/manuscript.typ` declares
(numbered chapters without a gap, each part's chapters together, a practice closing its part, appendices from A),
each numbered part to open on its title page just before its first chapter, the 做法清单 cards to be numbered in reading
order, each practice chapter to declare its time and completion mark before its first question, the
practice chapters together to mention every exercise case directory that
exists, and the back matter to state the book's sources and limits. A layout check requires that the page before a table
or a sample box is short by no more than a whole block allows. A specimen check
requires that a practice question and its answer compile only as a pair. Table checks require every repeated column head on a later page
to stand under 表 N（续）, the index to print its entries in the declared
sort-key order with subentries under their parents, and the contents to link
to the preface and the chapters in reading order. They
require no new test environment or model service, and import only what
[standard library only](#standard-library-only) allows.

[test_printed_code.py](test_printed_code.py) holds the code the book prints, from the
same build. A printed command needs what a reader's pasting needs: no word
beginning with `#` outside quotes and here-documents in any line, a wait after a
background start within the block, and a removal command in the same chapter
after each registered scheduled job; no printed block leaves a pack token
unfilled. The hook settings and skill printed in the tools chapter equal the
exercise files, and the printed hook script passes on the fixed export and fails
on the old one.

[test_front_door.py](test_front_door.py) holds README.md's first section, the reader's, to
`book/metadata.typ`: the release and issue pages of the declared address, linked or printed, the declared
title, subtitle, author, companion appendix title and the names of the archive's note and practice pack,
the archive's name as `publication/justfile` builds it, inline links only, and every repository path the
section links to, tracked under its exact name. It also holds the errata form that route names to the four fields
its requirement pins, a required edition version, page, printed text and correction, the issue-template
configuration to disabling blank issues and the template folder to holding no template beside the form,
`CITATION.cff` to what the `citation` task of `publication/justfile` writes,
and `CHANGELOG.md` to citing only archived Change paths the tree holds and
nothing under `build/evidence/`.

[test_references.py](test_references.py) holds the relative chapter references,
上一章 and 下一章, to the manuscript's order, and every relative part reference, 上一部
or 下一部, to a `#partrel` call, which the layout checks; references by number are
derived in the layout and need no check.
[test_prose_gate.py](test_prose_gate.py) holds the prose gate's allowances to the prose it
reads: each word a rule of the Vale style lists under `exceptions` is spanned by one of that
rule's patterns and used in the files the `prose-check` task reads, and each fence line of the
Typst sources has a shape that the block skip in `vale.ini` covers.
[test_acceptance.py](test_acceptance.py) fails a head whose book text,
exercises or reader notes no recorded review covers; the records and their format are in
[reviews.toml](../publication/acceptance/reviews.toml).
[test_record.py](test_record.py) holds that record's writer
(`publication/acceptance/record.py`) on a scratch Git repository: a review is appended
as written, a release replaces the last and keeps the reviews read from the earliest
review of its `book/` tree on, compared as times, and each refusal leaves the record
unchanged.
[test_profile.py](test_profile.py) holds [the proof profile](../.ethos/profile.toml) to
its own declarations: the gates a proof runs are exactly the gates it declares, each
once, and the code-correctness map names declared gates.
[test_skills.py](test_skills.py) holds [the Skills' activation record](../.agents/skills/activation.toml)
to the files it names: each declared path, package manifest and pre-read exists, and each
path glob matches a file.
[test_rights.py](test_rights.py) holds [the rights notices](../publication/rights) to their
sources: the quoted Neat Book notice is the pinned original byte for byte, and the notices
name every face the layout declares and every package the manifest pins.

[test_diagnostics.py](test_diagnostics.py) holds the page report
(`publication/diagnostics/page_diagnostics.py`) to a three-chapter fixture built
twice: a clean build prints one row per chapter, the free lines and a paragraph
tail, and reports no rule; a seeded build is named by the rules it breaks, and
five cases change the declared lengths, closing marks, split least, open-most, opening marks and body size, the
last three on a copied fixture, to show that the report reads each from the layout rather than holding it. The fixture is set in the supply's
body face with system fonts ignored, so it needs `TYPST_FONT_PATHS` as the
`test` task sets it; each build runs on one thread and takes about a second.

[test_diagnostics_rules.py](test_diagnostics_rules.py) calls the rules directly on hand-built
packages: the figures each rule measures, the ways a code block is found and counted across pages,
the pages each refuses by name, and the inputs each refuses when the package lacks them or gives
them another shape.

Three sibling files hold the edge cases of these and the screen surface, so each file stays
within the code-size limit: [test_diagnostics_ledger.py](test_diagnostics_ledger.py) reads ledger
files poorly written or saved as comparisons, `slack` on selected chapters, and `--help` after the
terminator; [test_record.py](test_record.py) and its sibling [test_record_edges.py](test_record_edges.py)
hold check output on two streams and `--help` as a value; and
[test_presentation_edges.py](test_presentation_edges.py) holds the width and tab rules of the
human frame and `--help` in its short spellings.

This is not a full editorial or visual acceptance suite. Migration comparison,
PDF text and metadata checks, every-page inspection and reader review have
different scopes; follow [edition acceptance](../docs/publication-acceptance.md).
The [exercise regression](../exercises/cases/export-regression/) deliberately
includes a failing old-function control and is not silently changed to pass.

## Companion contracts

[test_exercises.py](test_exercises.py) runs the documented synthetic exercises
through existing DuckDB, Python, ast-grep and oasdiff installations. Run
`just --justfile publication/justfile exercises` for this subset without a PDF
build. The normal `test` and `check` tasks discover these checks too.
Missing executors fail the checks; the task does not install or skip them.

The checks compare complete CSV headers, rows, NULL fields and ordering for the
cases that export rows, and the selected values of the others; require
the accepted cutoff values and 4/6 coverage; retain the old export's specific
failure alongside the corrected and empty-input controls; and verify structural
search and both changed and unchanged API comparisons. An arbitrary nonzero
exit is not accepted as the intended failure. Commands use only synthetic local
inputs, disable OpenAPI external references, start no service and create no
database file. Each subprocess has a one-minute deadline, which the file names
itself because it ships alone in the practice pack.

Passing these known cases demonstrates repeatability of the teaching examples,
not independent reader learning, production root cause or investment validity.

[test_model_ruler.py](test_model_ruler.py) holds the one template that calls a
model: its three tasks' known queries, the query inside an answer, the tables a
returned query may see, and a stand-in host on PATH wherever a call is needed,
so no case reaches a real model or spends money. It is a module of its own
because its stand-in host is a concern separate from the companion exercises.

[test_exercise_edges.py](test_exercise_edges.py) runs each exercise query on a
copy of its case that holds one edge row: a mapping without an owner, a duplicate
key, an empty value, another event date. Each failed on the query before the
2026-12-20 corrections. It is not in the practice pack.

[test_printed_answers.py](test_printed_answers.py) runs again the answers that the
book and the assessment sheets print for an input changed on a copy of a case (a
duplicate row made to differ, a revision on the cutoff, a key on one side only, an
earlier delisting) and for a saved query (the review chapter's `wrong.sql`, the light
model's query). It is not in the practice pack, since one case reads its query from
`book/`.

[test_practice_pack.py](test_practice_pack.py) builds the edition archive from a
minimal copy, reads it back, and runs the extracted exercises the way a reader
does, with the locked test environment removed from `PATH`.

[test_pdf_tools.py](test_pdf_tools.py) checks the PDF-tool prerequisite: where
Homebrew owns the tools, the declared ones are found even when `PATH` puts a
failing `pdfinfo` and `pdftotext` first; where it does not, the tools on `PATH`
are used and a missing one is refused with `poppler-utils` named; and a PDF
whose name has spaces is read whole.

## Standard library only

[test_standard_library.py](test_standard_library.py) reads the imports of every
Python file under `tests/`, `exercises/cases/` and `publication/`. Each must name
a module of Python's standard library or a module in the importing file's own
directory; a test, and a file under `publication/`, may also import the repository's
own Python by its `publication` package path, which this test holds the same way.
The proof runs the tests in the locked test environment, where pytest and its
plugins can be imported, while readers run the exercise contracts with a plain
Python. A module named at run time is not read here. [The archive
test](test_practice_pack.py) covers it on the paths the reader's command runs: it
runs that command in the extracted edition with the locked environment removed
from `PATH` and no Python path inherited, so the contracts run under the host's
Python, with its own site-packages, as they do for a reader; the whole check has two
minutes, and each tool in it keeps the exercises' one-minute limit. Readers run
`exercises/templates/` with tools they install for the purpose, so the archive test
does not run it; this test reads only the model ruler there, which a test runs.
