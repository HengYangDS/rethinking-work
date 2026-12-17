## 1. Diagnostics: the split-code check

- [x] 1.1 Skip a whole multi-line block on its first page, so a later page repeating one of its lines reports
      nothing, and the cursor it leaves does not move past the next block. Complete when the new cases fail on
      the old function and pass on the new one.
- [x] 1.2 Match a block line only where the printed lines read it whole, track the end of a wrapped line in the
      scan and in the page cursor, and skip a block with no non-blank line. Complete when the cases for a prose
      prefix, a wrapped continuation masquerading as an anchor, and a whitespace-only block followed by a split
      block pass, and each fails on the old function.
- [x] 1.3 Follow a block that spans three pages and report each boundary whose smaller part is thin, and drop
      the second parted-command scan. Complete when a 1/10/1 block gives both thin boundaries and the existing
      parted cases pass.
- [x] 1.4 Add the page-2 block after a split block's continuation as a case for the cursor. Complete when it
      passes with the cursor and fails without it.

## 2. Diagnostics: arguments and ledger rows

- [x] 2.1 Merge `--input` values given before and after the subcommand in argument order. Complete when a
      command with one on each side passes both to Typst.
- [x] 2.2 Refuse a ledger row whose first field is not a digit, and a `slack` ledger whose chapter pages lie
      outside the PDF. Complete when both are refused by name and the clean cases pass.

## 3. Acceptance records and their tests

- [x] 3.1 Read indented `[[` blocks, refuse a malformed TOML document or a table of the wrong shape with exit
      2, and write the record through a temporary file renamed over it. Complete when the cases for the
      indented `reading`, `release = [1]`, and bad TOML pass.
- [x] 3.2 Require 64 hex digits for a release PDF, refuse a comment in a record, count an equal `read`
      timestamp, include `tests/test_exercises.py` in the commands-review identity, and count a release tag
      only on `main`. Complete when each new case fails on the old check and passes on the new one.

## 4. Vale rules and prose spec

- [x] 4.1 Stop flagging `主题::键`, map `有权的人` to the term the style holds, and add the cases the delta
      review found missing. Complete when `vale test` passes and the new cases fail on the old rules.
- [x] 4.2 State in the prose spec the exemption the rule holds. Complete when `openspec validate --strict`
      passes.
- [x] 4.3 Correct the activation paths and run the prose check on every governed path. Complete when the
      activation check passes and a probe shows the notes are matched.

## 5. Tests, recipes and configuration

- [x] 5.1 Close the test gaps of `test_front_door.py`, `test_references.py`, `test_practice_pack.py`,
      `test_layout.py`, `test_exercises.py` and the `release-assets` recipe. Complete when each new case fails
      on the old code and passes on the new.
- [x] 5.2 Probe each configuration point named in section B of `next-change-scope.md` (coverage, pytest, Vale,
      `vale.ini`, justfile, mise, CI, issue template, profile, ignore files) and fix each confirmed one at its
      owner, recording each refuted one in the design. Complete when every point has a probe result.

## 6. Rights, docs and code quality

- [x] 6.1 Correct the rights notices against their sources. Complete when each notice states only what its
      source grants.
- [x] 6.2 Correct the contributor docs and `.agents` guidance named in the scope. Complete when each sentence
      names the repository as it is.
- [x] 6.3 Answer the standing code-quality points: `tables()` refuses `#`, a failed compile removes its
      temporary directory, an unknown chapter in `slack` is refused, the running head is stripped at the line
      start, the folio strips share one helper, and `record.py` writes atomically. Complete when each has its
      test or probe.

## 7. Verify

- [ ] 7.1 Have the whole change reviewed by a reader that has not seen it, and answer each finding. Complete
      when every finding has its answer.
- [ ] 7.2 Build the edition and run the full proof on the head through host admission. Complete when the build
      has no more pages than the ceiling and every gate passes.
