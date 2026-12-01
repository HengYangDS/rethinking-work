# Tasks

Scope: the committee's suggestion 7 on edition 0.2.10 (tool chapters: exchange, not addition), suggestion 9 for
chapter 17 and the part of suggestion 12 on chapter 19. New scope enters as a task here before it is worked.

## 1. Tool chapters

- [ ] 1.1 The host's own means stands before the team's in chapters 12, 18, 20 and 21; done when each moved section
      precedes the product's section in the chapter's source.
- [ ] 1.2 The host's memory, the deny rules, the three cost sentences and chapter 13's two sentences are in; done
      when each statement names its probe or its vendor page in the edit spec that introduced it and appendix D has
      the row for the deny probes.
- [ ] 1.3 Appendix C has the five rows; done when each row's clause is found on the vendor page its spec names.
- [ ] 1.4 Third-party trials are told once and chapters 11, 12, 14 and 18 are compressed; done when every detail
      cut from a chapter either stands in appendix D or is listed as dropped in `compress/README.md`.
- [ ] 1.5 Chapter 17 opens its evidence with conclusions and codes its groups of runs; done when every code used in
      the text is defined in the chapter and in appendix D.
- [ ] 1.6 Chapter 19's hands-on is the data scenario; done when its commands, run as printed, give the outputs the
      text states and appendix A's row names DuckDB.
- [ ] 1.7 Chapters 11, 12, 14 and 17 to 21 close with what holds when the tools change; done when each clause
      restates a sentence of its chapter.
- [ ] 1.8 The changelog records the change; done when the light checks pass.

## 2. Verification

- [ ] 2.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages and
      `tests/test_layout.py` passes in a host ticket.
- [ ] 2.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.

The full proof runs once, on the archive head, as the landing procedure orders.
