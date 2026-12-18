## 1. Diagnostics, records and recipes

- [x] 1.1 Probe each residual point of `publication/diagnostics/`, `publication/acceptance/record.py`,
      `publication/justfile` and their tests; fix each confirmed one with a test that fails on the old code
      and record each refuted one in the design. Complete when every point has a probe result.

## 2. Tests and fixtures

- [x] 2.1 Probe the residual points of `tests/README.md`, `tests/edition.py`, the diagnostics fixture and the
      order, record, standard-library, reference, front-door, practice-pack, exercise and publication
      tests; fix each confirmed one with a test or a corrected sentence, and record each refuted one.
      Complete when every point has a probe result.

## 3. Vale rules and configuration

- [x] 3.1 Probe the residual points of the Vale rules, `vale.ini`, `prettier`, `ruff`, `coverage`, `pytest`,
      Mise, CI and profile configuration; fix each confirmed one at its owner and record each refuted one.
      Complete when every point has a probe result.
- [x] 3.2 Turn the Vale rules' lookarounds into declared exceptions held to the prose, and each test that held
      an absence into the whole result it expects. Complete when the Vale cases, the prose check and
      `tests/test_prose_gate.py` pass and no word rule holds a lookaround.

## 4. Skills, docs, diagrams and notices

- [x] 4.1 Probe the residual points of `.agents/`, `docs/`, the root documents, `publication/README.md`, the
      rights notices and `diagrams/`; correct each confirmed one. Complete when every point has a probe
      result.

## 5. Specifications

- [x] 5.1 Restate the requirements whose text differs from the check or the manuscript in the deltas of
      `book-argument`, `chinese-prose`, `edition-delivery`, `edition-identity` and `source-verification`.
      Complete when `openspec validate audit-medium-low-fixes --strict` passes.

## 6. Verify

- [x] 6.1 Have the whole change reviewed by a reader that has not seen it, and answer each finding. Complete
      when every finding has its answer.
- [x] 6.2 After `layout-book-ruler-fixes` lands, rebase on `dev` and record one commands review of the merged
      head, and a reading of its changed `book/` comment, each by a reader who did not write it, through
      `record-review`. Complete when `tests/test_acceptance.py` passes.
- [ ] 6.3 Build the edition and run the full proof on the head through host admission. Complete when the
      build has no more pages than the ceiling and every gate passes.
