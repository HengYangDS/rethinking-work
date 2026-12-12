# Tasks

## 1. Manuscript

- [x] 1.1 Each of the six part hints in `book/manuscript.typ` states what the reader should know first and what the
      part lets the reader do, and the hints of parts three and six name the part they follow; done when every part
      title page of the build carries both statements and no hint names a skill its part does not teach.
- [x] 1.2 Chapter 3 and the four practice chapters each end with a sentence that leads to the next part's question in
      that question's own words; done when the last sentence of each of parts one to five names the next part and asks
      its question.
- [x] 1.3 The openings of parts two, three and four each state both sides of the central tension in one paragraph;
      done when each opening paragraph carries a making side and an understanding side.
- [x] 1.4 Part three's two summary points name the chapter 3 facts they rest on (分寸, 显性), and its arrangement rule
      names the four conditions; done when the chain from chapter 3 to the rule can be written step by step from the
      text alone.
- [x] 1.5 In chapter 3 the convention 「谁决定，谁负责」 precedes the conclusion 「工作可以交给它，责任却交不出去」;
      done when the conclusion opens the paragraph that names its two grounds and the convention stands earlier.
- [x] 1.6 The closing tells the reader the next step; done when one sentence addressed to the reader names it and the
      closing's last sentence is unchanged.
- [x] 1.7 The edition keeps its pages; done when a build with no compiler warning has at most 200 pages and the page
      ledger, compared with 0.2.12's, shows no chapter with more pages.

## 2. Verification

- [x] 2.1 The commands review of this head is recorded in `publication/acceptance/reviews.toml`; done when
      `tests/test_acceptance.py` passes.
- [x] 2.2 The reading of every changed passage, by a reader who did not write it, is recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.
- [x] 2.3 The readiness gates pass on the reviewed head; done when every gate of the readiness tier passes on
      `cb1693c`, one at a time (formatting, prose, book prose, markdown, schemas, links, configuration, skills and
      static analysis; `commit.sh`'s run at 18:02).

The layout rules (`tests/test_layout.py`) and the whole check are held by the full proof, which runs once, on the
archive head, as the landing procedure orders; the Change lands only on that proof. The retest of the criteria is
dispatched by the measuring session after this Change lands on dev.
