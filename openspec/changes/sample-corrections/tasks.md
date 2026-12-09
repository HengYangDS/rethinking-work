# Tasks

Scope: the counted places of the 0.2.12 pre-release sample at `bb54480`
(`build/evidence/error-rate-sample/run-bb54480/`). New scope enters as a task here before it is worked.

## 1. Text

- [x] 1.1 Nineteen counted places are corrected as `errors.tsv` gives them; done when no source under `book/` or
      `diagrams/` prints the old wording.
- [x] 1.2 The two declined places are recorded in `design.md` with the reason; done when the design names both.
- [x] 1.3 `CHANGELOG.md` records the correction; done when the light checks pass.

## 2. Verification

- [x] 2.1 The lane head builds a 200-page-or-shorter PDF; done when `pdfinfo` and the compiler's stderr are read from
      that build.
- [x] 2.2 The corrected places are re-read on the built PDF; done when each old wording is gone and no new error is
      found at them.
- [x] 2.3 A fresh draw of the corrected text is read by the sample stage before the edition qualifies; done when its
      result is recorded, in this Change or a named successor (run-b24d648, 1.43 per 10,000, not qualifying).

## 3. Round 2

- [x] 3.1 The eleven counted places of the `b24d648` sample are corrected as the design lists them; done when every
      replacement applies exactly once (`run-b24d648/corrections-round2.py`).
- [x] 3.2 The lane head builds a 200-page-or-shorter PDF; done when `pdfinfo` and the compiler's stderr are read from
      that build (200 pages, no warning).
- [x] 3.3 A fresh draw of the corrected text is read by the sample stage; done when its result is recorded in this
      Change or a named successor (run-9c0070d5a8fc, 0.80 per 10,000, qualifying on the two families).

## 4. Round 3

- [x] 4.1 The four counted places of the `9c0070d` sample are corrected as the design lists them; done when every
      replacement applies exactly once (`run-9c0070d5a8fc`'s replacements, applied as `corrections-round3.py`).
- [ ] 4.2 The lane head builds a 200-page-or-shorter PDF; done when `pdfinfo` and the compiler's stderr are read from
      that build.
- [ ] 4.3 The corrected places are re-read on the built PDF; done when each old wording is gone and no new error is
      found at them.
