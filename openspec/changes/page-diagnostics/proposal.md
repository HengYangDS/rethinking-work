## Why

Four scripts report the pages of a built edition — `page-ledger.py`, `page-slack.py`, `para-tails.py` and
`layout-early.py` — and every page saved in the last two months was chosen by their numbers. They live in
`build/evidence/driver/`, which Git ignores: a clone cannot report the pages of the edition it just built, and no
test holds them. `publication/diagnostics/` was their owner until the Change `2026-11-25-one-supply-path` retired the
folder and its line in `AGENTS.md`; the scripts stayed on the host.

Two of them cost more than they report. `layout-early.py` runs its five rules through six separate evaluations of
the book, each a layout of it, before one ticket has run. The ledger separates `row N` from the printed chapter
number in its comments and README only, and three commit messages of 2026-11-28 to 12-09 still read it as the
chapter number.

The repository also has no page on how it is built and why: a reader who wants the pattern rather than the book has
the owners table in `README.md` and nothing more (benchmark of 2026-12-01, gap 6).

## What Changes

- One module, `publication/diagnostics/page-diagnostics.py`, holds all four reports and the checks: the chapter
  ledger and its comparison with a baseline, the free lines on a page, a page range's paragraph tails, and the five
  early layout rules. Each invocation evaluates the book at most once and reads the PDF at most once for its page
  boxes and once for its text, whatever it reports; a failing tool stops it with the tool's own message.
- `publication/justfile` gains one task, `diagnostics`, which prints the ledger and the early rules of the built
  candidate in one invocation.
- `tests/test_diagnostics.py` holds the module to a small built fixture: a row per chapter, a baseline comparison,
  the free lines and the paragraph tails, and one seeded violation for four of the five rules; the fifth, an opened
  justified line, has no seed that holds across Typst releases (design, decision 4).
- `docs/how-the-repository-is-built.md` states the path from source to a delivered edition, each step with the
  owner that holds it and the reason it is held there; `docs/README.md` indexes the two guides, as the repository's
  own registry check asks of a `docs/` folder that holds more than one.
- `.config/checks/ruff/ruff.toml` declares the Python format and lint policy at the first path the format check reads,
  so the module and the tests are formatted to this repository's policy rather than to a default written for a
  library; the lint selection is what a person running ruff directly meets, because the proof's static-analysis gate
  selects its own rules.
- `publication/README.md` gains a section that names the task; `CHANGELOG.md` records all of the above under
  `Unreleased`.
- The four driver scripts are retired from the host's driver folder; `scratch-build.sh` calls the module.
- `AGENTS.md` names `publication/diagnostics/` as the owner of the page diagnostics again.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

`layout`: the edition's layout facts are reported from the built PDF by one module that holds no copy of a layout
number and is held by a test.

## Impact

Contributors and the host's driver glue. No file under `book/`, `exercises/` or `publication/acceptance/` changes;
no printed text, page count or layout rule changes. The module's printed formats stay the ones the evidence files and
the host scripts already read: the ledger's six TSV columns, `row N`, and one line per finding.
