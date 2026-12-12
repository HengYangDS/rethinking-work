## 1. The module

- [x] 1.1 Create `publication/diagnostics/page-diagnostics.py` with the commands `ledger`, `slack`, `tails`, `check`
      and `all`, reading one evaluation of the book and at most one read each of the PDF's boxes and text per
      invocation, and taking every layout
      number from the declaration named on the command line (default `publication/layout/style.typ`). Done when, on
      the 0.2.12 release PDF, `ledger`, `slack` and `tails` print the numbers the four driver scripts print for the
      same PDF and pages, `check` prints the same findings, and one invocation runs one evaluation where
      `layout-early.py` ran six. On `release-4b0ee13.pdf` the ledger (42 rows), the tails of pages 20-24 and `check`
      match the retired scripts line for line; `slack` matches on 41 of 42 rows and ch#39 reads `free 0.9` where
      `page-slack.py` read 1.0, because the retired script took a page's foot from the line that sorts last rather
      than from the lowest line, and the module takes it as `layout-early.py` and `test_layout.py` do
      (`build/evidence/diagnostics-compare-20261209/README.md` in the canonical checkout). An earlier note here said
      the three matched, on a 3-line `slack` output that was a failed run.
- [x] 1.2 Add the `diagnostics` task to `publication/justfile`. Done when `just --justfile publication/justfile
diagnostics` prints the candidate's ledger and the five rules in one invocation, and exits with a message that
      names `build` when no candidate exists.

## 2. The test

- [x] 2.1 Add `tests/test_diagnostics.py` with a three-chapter fixture built clean and seeded. Done when the module
      reads the clean fixture's rows, baseline comparison, free lines and paragraph tail, the clean build reports no
      finding, each seeded violation is reported by its own rule, and a lowered declared length changes a report.
      Six cases pass in 2.4 s; lowering `split-least` to 0 empties the split report.

## 3. The page

- [x] 3.1 Write `docs/how-the-repository-is-built.md`: the path from source to a delivered edition, each step with
      its owner and the reason the owner holds it, and the limits the repository states for itself. Done when every
      step names a file or task that exists at this head and every limit it states is one the repository records.
- [x] 3.2 Name the task in `publication/README.md` and record the module and the page under `Unreleased` in
      `CHANGELOG.md`. Done when `format-check` and `prose-check` pass. Both pass, and the README owners table
      links the page.

## 4. Retire the duplicates

- [x] 4.1 Remove `page-ledger.py`, `page-slack.py`, `para-tails.py` and `layout-early.py` from the host's driver
      folder, point `scratch-build.sh` at the module, and correct the driver README's table. Done when a scratch
      build's ledger and the driver README name the module and none of the four scripts. Removed, with the four kept
      as a preimage under `build/evidence/lane-20261209-page-diagnostics/retired/` until this lane is on `dev`; a
      scratch build at `a25056f` reads 200 pages and the driver README names the module alone.

## 5. Verify

- [x] 5.1 Run the formatting check, the prose check, `openspec validate --strict` and the new test on this head.
      Done when all pass and the run's figures are in the commit that closes this task. All pass on `a25056f`;
      the test ran 6 cases in 2.4 s and the readiness check reported every gate passing.
- [x] 5.2 Give the whole change to one independent review by a reviewer that has not seen it, and answer each finding
      in code or in this Change's design. Done when the review's findings are recorded and each is answered. Twelve
      findings on `a25056f`, each answered in the design's "Independent review"; seven cases pass.
- [x] 5.3 Make the declared ruff policy one this repository meets: every selected rule passes on every tracked
      Python file, and `target-version` states the interpreter `pyproject.toml` requires. Evidence: all 18 files pass
      `ruff check` and `ruff format --check` under the policy's own config; the first policy failed `ruff check`,
      and the record of what it got wrong is in `build/evidence/lane-20261209-page-diagnostics/ruff-policy-finding.md`.
- [x] 5.4 Give the Change after the policy fix to a second reviewer that has not seen it, and answer every finding.
      Done when each finding is recorded and answered. Eight findings on `4cd9b14`, each answered in the design's
      second review; every report now reads the page count twice, and eight cases pass.
