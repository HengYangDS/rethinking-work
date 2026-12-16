## 1. Hold the rule

- [ ] 1.1 Add to `tests/test_front_door.py` the test that every Change `CHANGELOG.md` cites is tracked, or is the
      archive path of a Change active in the same tree, and that no citation is under `build/evidence/`. Complete when
      it fails on `dev` `caa4dd2` naming the 12 unarchived paths and the 7 evidence paths.
- [ ] 1.2 Add the rule to the step of `CONTRIBUTING.md` that governs a changelog entry's facts. Complete when the step
      says what an entry states and names the release notes, the review record and the Changes as where qualification
      is recorded.

## 2. Correct the changelog

- [ ] 2.1 Rewrite the entries from 0.2.9 to Unreleased, and the residue in earlier sections, to the product changes
      they made, and cite each Change at its archive path. Complete when the new test passes and a reading of every
      changed entry against the original finds no correction dropped and no fact added.

## 3. Verify

- [ ] 3.1 Have the whole change reviewed by a reader that has not seen it, and answer each finding in the change or in
      this design. Complete when every finding has its answer.
- [ ] 3.2 Run the full proof on the head through host admission. Complete when every gate passes.
