# Tasks

## 1. Manuscript

- [x] 1.1 Page 2's first paragraph keeps the sentence that names the core contradiction with all three components
      and drops the past-era account and the repeated pointer to chapter 3's four problems; done when the built page
      reads one sentence of change and one sentence of contradiction, and 意3's 点明处 still supplies 做出来变得又快又便宜、弄明白依旧费时、不再顺带完成 across the two adjacent paragraphs.
- [x] 1.2 Page 2's fourth paragraph writes the two bases page 14 names for 「责任交不出去」 in the same paragraph as
      the conclusion, in the form the pre-edit reader chose; done when no premise that the book itself names for a
      conclusion appears after it in another paragraph.
- [x] 1.3 Pages 73, 22, 53 and 99 cite the place that argues their point instead of arguing it again; done when each
      pair reads once as argument and once as citation, and each page keeps what only it adds.
- [x] 1.4 The edition keeps its pages; done when a build with no compiler warning has 200 pages and the page ledger,
      compared with `24b16f8`'s, shows no chapter with more pages.

## 2. Verification

- [ ] 2.1 The commands review of this head is recorded in `publication/acceptance/reviews.toml`; done when
      `tests/test_acceptance.py` passes.
- [ ] 2.2 The reading of every changed passage, by readers who did not write it, is recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.
- [ ] 2.3 The readiness gates pass on the reviewed head; done when every gate of the readiness tier passes, one at a
      time.

The layout rules (`tests/test_layout.py`) and the whole check are held by the full proof, which runs once, on the
archive head, as the landing procedure orders. The retest of the criteria is dispatched by the measuring session after
this Change lands on dev.
