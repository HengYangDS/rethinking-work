## 1. The module

- [ ] 1.1 Create `publication/diagnostics/page-diagnostics.py` with the commands `ledger`, `slack`, `tails`, `check`
      and `all`, reading one evaluation of the book and one read of the PDF per invocation, and taking every layout
      number from the declaration named on the command line (default `publication/layout/style.typ`). Done when, on
      the 0.2.12 release PDF, `ledger`, `slack` and `tails` print the numbers the four driver scripts print for the
      same PDF and pages, `check` prints the same findings, and one invocation runs one evaluation where
      `layout-early.py` ran six.
- [ ] 1.2 Add the `diagnostics` task to `publication/justfile`. Done when `just --justfile publication/justfile
diagnostics` prints the candidate's ledger and the five rules in one invocation, and exits with a message that
      names `build` when no candidate exists.

## 2. The test

- [ ] 2.1 Add `tests/test_diagnostics.py` with a three-chapter fixture built clean and seeded. Done when the module
      reads the clean fixture's rows, baseline comparison, free lines and paragraph tail, the clean build reports no
      finding, each seeded violation is reported by its own rule, and a lowered declared length changes a report.

## 3. The page

- [ ] 3.1 Write `docs/how-the-repository-is-built.md`: the path from source to a delivered edition, each step with
      its owner and the reason the owner holds it, and the limits the repository states for itself. Done when every
      step names a file or task that exists at this head and every limit it states is one the repository records.
- [ ] 3.2 Name the task in `publication/README.md` and record the module and the page under `Unreleased` in
      `CHANGELOG.md`. Done when `format-check` and `prose-check` pass.

## 4. Retire the duplicates

- [ ] 4.1 Remove `page-ledger.py`, `page-slack.py`, `para-tails.py` and `layout-early.py` from the host's driver
      folder, point `scratch-build.sh` at the module, and correct the driver README's table. Done when a scratch
      build's ledger and the driver README name the module and none of the four scripts.

## 5. Verify

- [ ] 5.1 Run the formatting check, the prose check, `openspec validate --strict` and the new test on this head.
      Done when all pass and the run's figures are in the commit that closes this task.
- [ ] 5.2 Give the whole change to one independent review by a reviewer that has not seen it, and answer each finding
      in code or in this Change's design. Done when the review's findings are recorded and each is answered.
