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
- [x] 4.2 The lane head builds a 200-page-or-shorter PDF; done when `pdfinfo` and the compiler's stderr are read from
      that build (200 pages, no warning).
- [x] 4.3 The corrected places are re-read on the built PDF; done when each old wording is gone and no new error is
      found at them (pp. 74, 75, 81, 106, 111 read).

## 5. Round 4

- [x] 5.1 The ten counted places of the `35b06ab` sample are corrected as the design lists them, and the kind of each is
      searched across the book; done when every replacement applies exactly once
      (`build/evidence/release-0-2-12/corrections-final*.py`, `run-35b06ab7624a/errors.tsv`).
- [x] 5.2 The lane head builds a 200-page-or-shorter PDF; done when `pdfinfo` and the compiler's stderr are read from
      that build (200 pages, no warning).
- [x] 5.3 The corrected places are re-read on the built PDF; done when each old wording is gone and no new error is
      found at them (pp. 100, 128, 136, 141, 159, 162, 165 read; the two ruler boxes inspected at 300 dpi).
- [x] 5.4 The 50 body pages no sample has read (6-47, 121-123, 175-179) are read at the sample's standard; done when
      their result is recorded in this Change (`read-unread-a2815c1`: 62 notes from two families; nine counted places,
      three at two points and six at 0.1, 6.6 in all; every two-point candidate read by a second blind judge and
      counted when either found an error; all nine corrected in commit 8e1508b. The reading is not itself a
      qualifying sample: 50 pages, 98,900 layout characters, not consecutive).
- [x] 5.5 A fresh draw of the corrected text is read by the sample stage; done when its result is recorded in this
      Change or a named successor (`run-ea121de`: 51 pages 47-97, 100,878 layout characters, two counted places at
      0.2 points, 0.02 per 10,000 against the bar of 1.0 — qualifying; cover and contents read besides).
