# Tasks

Scope: the committee's suggestions 1, 2 and 11 on edition 0.2.10 (the three copyable samples, the opening case, the
sentence-level corrections). New scope enters as a task here before it is worked.

## 1. Corrections

- [x] 1.1 Chapter 18's unattended task is rewritten after the tested script, with the places that restate its setting;
      done when the book's script is the tested text and no place still describes the old allowlist as the setting.
- [x] 1.2 Chapter 13's handling of the vault key and chapter 11's and appendix C's condition for `AGENTS.md` are
      corrected; done when each matches the design's decision.
- [x] 1.3 The opening case's conclusion and check are rewritten as conditionals; done when no sentence of the case
      rules out a use without naming it.
- [x] 1.4 The sentence-level items assigned to this Change are corrected or answered; done when the design accounts
      for each item.
- [x] 1.5 Appendix D and the changelog record the change; done when the light checks pass.

## 2. Verification

- [ ] 2.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages and
      `tests/test_layout.py` passes in a host ticket.
- [ ] 2.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.

The full proof runs once, on the archive head, as the landing procedure orders.
