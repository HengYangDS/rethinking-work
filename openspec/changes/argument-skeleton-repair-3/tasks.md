# Tasks

## 1. Manuscript

- [ ] 1.1 Page 98's probe paragraph cites the practice chapter's time-point checklist for what a probe is and how
      the two query errors show, and keeps only the point this section makes; done when the paragraph no longer
      enumerates the two steps or says why rows vanish, and still tells the reader why a probe is cheap and what it
      catches.
- [ ] 1.2 Page 146 names the zero-fill run as the earlier chapter's, without its counts or the report's wording;
      done when the sentence states both branches in separate clauses and the scope of 「没有一次」 covers them.
- [ ] 1.3 Page 151 is not edited; done when the record specimen's 「排除的做法」 still carries its one-line
      consequence and the design records why it stays.
- [ ] 1.4 The edition keeps its pages; done when a build with no compiler warning has 200 pages and the page ledger,
      compared with `eb42824`'s, shows no chapter with more pages.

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
