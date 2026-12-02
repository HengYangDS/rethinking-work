# Tasks

Scope: the three rules the readers of Change `tool-chapters` agreed reach beyond its passages. New scope enters as a
task here before it is worked.

## 1. Rules

- [ ] 1.1 `references/composition.md` holds the three rules; done when each reads as the findings record it, and
      design decision 5's two questions are answered by the readers of this Change before either is written into the rule.
- [ ] 1.2 The book's Vale style holds `appendix-row-pointers` with its cases; done when
      `just --justfile publication/justfile prose-check` passes and reports no uncovered rule.
- [ ] 1.3 The Skill's `expected_digest` equals the `skills` gate's reading; done when that gate passes.
- [ ] 1.4 The changelog records the change; done when `just --justfile publication/justfile format-check` and
      `openspec validate prose-reader-rules --strict` pass.
- [ ] 1.5 The book's shortened-output notes follow the rule the readers answered (`review/readers-answers-d5.md`):
      context.typ:102, run.typ:163, :189, diagnose.typ:12, :29, shared.typ:127, and evaluate.typ:70 and
      orchestrate.typ:149 as their readers settled (`a3/readers-exchange.md`); evaluate.typ:70's last sentence, on
      `--repeat 2`, is settled with them (round 3 of `exercises`, T1: the switch is not in the printed command, and doubling the runs would not give the six that the paragraph
      counts); done when each note's 「what was kept」 is read from its block's run record, the edition builds
      without a warning, `tests/test_layout.py` passes in a ticket and the review is recorded.

## 2. Verification

- [ ] 2.1 One independent review of the whole change is answered in the rule or in the design; done before the
      archive.

The full proof runs once, on the archive head, as the landing procedure orders.
