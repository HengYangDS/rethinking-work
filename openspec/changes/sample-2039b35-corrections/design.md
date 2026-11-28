## Context

See the [proposal](proposal.md). The counted places, their judges, reasons and proposed fixes are in the sampler's
`run-2039b35/errors.tsv`; the search for their kinds across the book is in `kinds-two.txt` and
`kinds-twelve/RESULT.txt`; Neon's reasons in full are in `neon/NS*-neon.md`.

## Goals / Non-Goals

Goals: every counted place corrected, with every place of the same kind in the book, in the book's voice and in the
fewest words, keeping each passage's facts.

Non-Goals:

- Places the judges did not count.
- The second sample and its cap, which are the owner's, put to him by the sampler.

## Decisions

1. The bank's identifier is introduced once as 标识 (bank ID) where the plugin generates it, and called so where the
   exercise checks and deletes the scratch bank; the sentence before the commands says that `-n` gives another,
   readable name. Checked against `hindsight bank create --help` (1.2.1): `<BANK_ID>` "Bank ID", `-n` "Bank name".
2. The ast-grep sentence keeps its point, that the pattern names one variable, and drops 恰好写作, which the sampler
   found false: the same pattern also matches the subscript written with spaces.
3. The brief in `tools.typ` gains 你 and 反馈, so that the agent is the one who reverts; the exercise, its steps and the
   recorded runs (appendix D, rows 钩子 and 钩子的报告) are unchanged in substance.
4. The figure's last node reads 记错时写入纠正; the caption and the text already carry the condition.
5. For 前四种, the wording is where a doubt starts, as each item's own advice says (追问依据, 退回去请它写明); the
   verdict needs the source.
6. For the changed explanation, the claim is narrowed to what the report shows: two explanations may support one
   conclusion, so the reader cannot tell which one this conclusion rests on, and both are re-checked.
7. 谁 for a trigger and for a caller is replaced by 什么 and 哪里; the heading 「结构：哪里调用了它」 and the question in the
   paragraph under it stay alike, and the back matter's tool map follows.
8. For the catch-up check, a script run by Hermes receives no scheduled time (Hermes's
   `cron/scheduler_script.py` builds its environment without one), so the fix the sampler offered first, comparing
   with the run's own scheduled time, is not available. The claim is narrowed instead: the check stops a run late on
   its day, `--catch-up off` stops the catch-up, and both are needed.
9. Two run-chapter sentences were tightened so that the chapter keeps its page count: its last page was full.

## Risks / Trade-offs

- **Layout.** The run chapter's last page was full; the first draft pushed it to a ninth page (199 in all). Shorter
  wording of the five-items sentence and of the catch-up paragraph brought it back: 198 pages, the three layout rules
  that failed on `3448aab` pass on a scratch build.
- **Recorded runs.** The brief's wording in `tools.typ` now differs by a few words (你, 反馈, 再) from the one the
  recorded runs used; the task it sets is the same.
