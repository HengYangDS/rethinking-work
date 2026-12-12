# Tasks

## 1. Manuscript

- [x] 1.1 The five part endings and the openings of parts two to six each take a sentence form of their own; done when
      no two endings and no two openings share a frame, each ending asks the next part's question in its words, and
      each opening states the previous part's conclusion without 「这一部讲」.
- [x] 1.2 Page 43 derives part three's two points from the facts chapter 3 adds for 分寸 and 显性; done when each
      point names the fact and the step from it.
- [x] 1.3 The conclusions on pages 45 and 113 follow their grounds; done when page 45 states its ground before the
      remedy and calls chapter 17's run an example, and page 113 grounds acceptance in chapter 3's 着落.
- [x] 1.4 The closing states the six answers as one picture of the reshaped work; done when each part's answer appears
      in the paragraph that named the six questions.
- [x] 1.5 Pages 15, 16, 93 and 178 read once; done when each flagged phrase is replaced as the design states.
- [x] 1.6 The edition keeps its pages; done when a build with no compiler warning has 200 pages and the page ledger,
      compared with `c8c5a5f`'s, shows no chapter with more pages.

## 2. Verification

- [ ] 2.1 The commands review of this head is recorded in `publication/acceptance/reviews.toml`; done when
      `tests/test_acceptance.py` passes.
- [ ] 2.2 The reading of every changed passage, by a reader who did not write it, is recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.
- [x] 2.3 The readiness gates pass on the reviewed head; done when every gate of the readiness tier passes, one at a
      time.

The layout rules (`tests/test_layout.py`) and the whole check are held by the full proof, which runs once, on the
archive head, as the landing procedure orders. The retest of the criteria is dispatched by the measuring session after
this Change lands on dev.
