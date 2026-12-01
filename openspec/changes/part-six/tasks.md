# Tasks

Scope: the committee's suggestion 12 on edition 0.2.10 (the basics of quantitative data work in chapter 5, part 6,
the rule for chapter 27's counts) and the first two items of suggestion 10 (public sources, publishers of the tools,
the edition note). New scope enters as a task here before it is worked.

## 1. Text

- [ ] 1.1 Chapter 5 says that the research universe has a point in time; done when the paragraph stands before the
      pointer to the exercise in the section on what was known at the time.
- [ ] 1.2 Chapter 27 says what the counts under each member's name are for; done when the sentence follows the
      list of counts.
- [ ] 1.3 Chapter 31 has the link to the part before, the passage on who gives the time, the scenario and the
      senior member's path; done when the chapter still ends on its third page.
- [ ] 1.4 Appendix D cites the three sources, and chapters 2, 3 and 13 point to their entries; done when each entry's
      facts were read at the source by a fact-checker who did not write them and each chapter's pointer resolves.
- [ ] 1.5 Appendix C lists each tool's publisher or maintainer and its home page; done when every product named in
      the tool map has a row and each row follows design decision 6, checked row by row by a fact-checker who did
      not write the rule.
- [ ] 1.6 The contents' last page carries the edition note; done when it prints the edition of the cover, the
      address declared in `book/metadata.typ`, and a path for the third-party licences that exists in the repository.
- [ ] 1.7 The changelog records the change; done when the light checks pass.

## 2. Verification

- [ ] 2.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages and
      `tests/test_layout.py` passes in a host ticket.
- [ ] 2.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.

The full proof runs once, on the archive head, as the landing procedure orders.
