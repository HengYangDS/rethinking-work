## Context

The error-rate sample of the frozen candidate (`9485f03`, PDF sha256 `96be1dc5…92e0`, 200 pages) drew 100,878 layout
characters for ten readers in two families, put their 136 points before twelve judges and a third family, and
counted three places, each an error of two points (`build/evidence/freeze-candidate-20261205/sample/`). The
whole-book command re-run on the same head found one printed count that no longer matched the pack
(`build/evidence/freeze-candidate-20261205/commands/rerun-20261205.md`).

## Goals / Non-Goals

**Goals**

- The three counted errors are corrected as the clauses their judges cited require.
- The code-review-graph line prints what the block produces at this head.
- The edition keeps its 200 pages and its layout rules.

**Non-Goals**

- No other point of the sample changes text: the uncounted yes and the judges' negative answers stay as they are.
- No re-run of the 73 command blocks shared with v0.2.3, and no login for the command-line Claude; both are
  recorded as limits of the candidate.
- No new caveat is added to the printed count.

## Decisions

### 1. The three counted errors

Each of the three places was raised by readers of one family and confirmed by judges of another. The first two
were raised independently by both readers and count once (`C1/X2` at p.120, `C2/X6` at p.129); the third is `X21`
at p.164.

- **p.120, `diagnose.typ:101`.** 「问的是“打开的是哪一个库”。」 The quoted sentence is a question, so its question
  mark belongs inside the quotes (GB/T 15834—2011, B.2.1); the parallel sentence in `leading.typ:60` already has it
  there. Fixed to 「问的是“打开的是哪一个库？”」.
- **p.129, `evaluate.typ:17`.** 「差距在两个标准差、即约 32 个百分点以内时」. 「即约 32 个百分点」 is an appositive
  of 「两个标准差」, and an appositive takes a comma or brackets (4.4.3.3 a); the 顿号 joins coordinate words only
  (4.5.3.1). Fixed to 「差距在两个标准差（即约 32 个百分点）以内时」.
- **p.164, `talent.typ:8`.** 「……别人能不能接着用、他带过的人能不能自己判断」. This joins two subject-predicate
  clauses, which take a comma, not a 顿号. Fixed to 「……别人能不能接着用，他带过的人能不能自己判断」.

### 2. The uncounted outside-family yes

The third family said yes at p.151: 「谁都读得到，智能体也读得到，前提是找得到，而且内容尚未过时。」 Both judges of
its reader's family said no. It is not counted because the sentence states the condition itself (「前提是」), and
the acceptance document's own reading is that a sentence stating the condition a reader might think it lacks is not
a wrong fact. The mechanical alternative — counting it at the two-point row — adds 2.3 points (0.23 per 10,000),
and the sample still passes; both figures are in `sample/RESULT.md`. No text changes.

### 3. The code-review-graph count

`context.typ:122` printed `Full build: 16 files, 111 nodes, 165 edges (postprocess=full)`. The re-run of the book's
commands on this head produced `23 files, 118 nodes, 361 edges`: the pack under `exercises/` changed after the
numbers were written. I re-ran the block under a temporary `HOME` from this head's `exercises/` and got the same
`23 files, 118 nodes, 361 edges (postprocess=full)`. The three numbers are replaced in place, each keeping its
width, so the line's setting does not change.

## Risks / Trade-offs

- The count names one run: if the pack changes again, the line goes stale again. The chapter presents the tool as
  optional and the line as what the run prints, and this head's pack is pinned with the edition.
- The sample's tally depends on the two-point row and on counting a place once when two readers raise it; the rules
  and the alternative figure are recorded, so a different reading can be recomputed.
- The three fixes are small enough to shift a line, and `evaluate.typ` gains one full-width character; the scratch
  build keeps the 200 pages and the chapter ledger, and the layout test runs in a ticket on the committed head.
- The changed passages have not yet been read by someone who did not write them; a reader does that on the commit,
  and its points are settled before the proof.
