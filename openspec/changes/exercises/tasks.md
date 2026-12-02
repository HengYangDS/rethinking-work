# Tasks

Scope: the committee's suggestions 8 and 10 on edition 0.2.10 and the data that suggestion 12 asks for. New scope
enters as a task here before it is worked.

## 1. Practice pack

- [x] 1.1 The case `two-source-differences` is in the pack with its sheet, queries, expected files and the
      generator of its inputs; done when its three checks pass and the sheet states no count.
- [x] 1.2 The two sets of questions and their views are under `assessment/`; done when the pairing check passes
      and the pack's `README.md` and `AGENTS.md` name them.
- [x] 1.3 The ruler, its briefs and its known queries are under `templates/eval/`; done when `--check` exits 0 and
      both of its checks pass.

## 2. Book

- [x] 2.1 Chapter 21 presents the ruler with the measured run; done when every figure it prints is in
      `eval-run/README.md` and appendix D has the row.
- [x] 2.2 The exercise chapters and appendix A point to the new case and questions; done when each path printed
      exists in the pack.
- [x] 2.3 The changelog records the change; done when the light checks pass.

## 3. Verification

- [x] 3.1 One independent review of the whole change is answered in code or in the design; done before the archive.
- [x] 3.2 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages and
      `tests/test_layout.py` passes in a host ticket.
- [x] 3.3 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.

The full proof runs once, on the archive head, as the landing procedure orders.
