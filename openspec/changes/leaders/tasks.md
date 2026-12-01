# Tasks

Scope: the committee's suggestion 4 on edition 0.2.10 (chapters 29 and 30) and the part of suggestion 6 that needs
no measurement (a reading path, part 5's signpost, the map in appendices A, B and D). New scope enters as a task here
before it is worked.

## 1. Text

- [x] 1.1 Chapter 30 has the passages of the proposal; done when each stands in `book/parts/leading.typ` and
      chapter 29's closing line is unchanged.
- [x] 1.2 Chapter 29 names the three things its grades look at and writes 高一级; done when 下一级 no longer
      stands for the grade above.
- [x] 1.3 The preface gives the reading path and chapter 22 its signpost; done when the preface still fills one
      page.
- [x] 1.4 Appendix B has the eight checklists, the glossary and the index of cards; done when every row's chapter
      holds the passage the row restates and every card named is in the practice chapters.
- [x] 1.5 Appendix A names the smallest set of tools and chapter 19's hands-on as the DuckDB exercise; done when the
      chapters it names need no other tool by the same appendix's table.
- [x] 1.6 线索 is used only in the glossary's sense, and appendix D's row names the two conclusions from experience;
      done when the preface and chapter 25 use other words for the everyday sense and the row's two conclusions are
      the two chapter 30 marks.
- [x] 1.7 The changelog records the change; done when the light checks pass.

## 2. Verification

- [x] 2.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages and
      `tests/test_layout.py` passes in a host ticket.
- [x] 2.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.

The full proof runs once, on the archive head, as the landing procedure orders.
