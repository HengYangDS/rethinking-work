# Rewrite the practice chapters and the closing for a human voice

## Why

The owner read 1.0.6 and found that the whole book still reads as AI-written (2026-12-25 05:59). The expert
committee traced it to predictable syntax and composition and recommended rewriting chapter by chapter in
batches by part (`build/evidence/deai-20261225/report.md`, 3.5). The rule source landed in Change `deai-prose`
(`f1446dfb`); the pilot chapters 3, 11 and 30 in `pilot-chapters` (`54e8ccb7`); chapters 10, 12, 13, 20 and 27
in `deai-chapters-1` (`5cbe5f5`), released in 1.0.7; chapters 9, 14 to 19 and 21 in `deai-chapters-2`
(`2e13274`), released in 1.0.8; chapters 22 to 26, 28, 29 and 31 in `deai-chapters-3` (`f2d8bd9`), released
in 1.0.9; and chapters 1, 2, 4 to 8 in `deai-chapters-4` (`5580228`), on `dev` after 1.0.9. On 2026-12-28 at
04:35 the owner said 「继续推进理想终态」: the next batch is what the earlier batches left out — the four
practice chapters and the closing, which carries the 结语 and the 后记.

## What Changes

- `book/parts/practice-thinking.typ` (「思考的练习」): the three opening paragraphs, the five
  exercises (把一个变化拆开; 复原当时知道什么; 核对谁是谁; 看清分母; 选一个来源), their checklists, the answers
  and the closing sentence are rewritten; the chapter lead, every table, figure, question, answer label, command and code block
  stays byte-identical.
- `book/parts/practice-agent.typ` (「智能体的练习」): the opening paragraph, the four exercises
  (对照记录读报告; 改写一份工具说明; 让程序计算; 为四件事选择档位), their checklists, the answers and the closing
  sentence are rewritten; the chapter lead, the record table, the report note, the two sample notes, every question and answer
  label, every command and code block stay byte-identical.
- `book/parts/practice-doing.typ` (「交与收的练习」): the opening paragraph, the three exercises
  (把一句话写成一份委托; 核验一处改动; 排查一次失败), their checklists, the answers and the closing sentence are
  rewritten; the chapter lead, the three code blocks, the two notes, every question and answer label stay byte-identical.
- `book/parts/practice-collaborating.typ` (「协作的练习」): the opening paragraph, the four exercises
  (这件事里谁负责什么; 改一段话; 写一条评审意见，分析一个分歧; 留一条理由), their checklists, the answers and the
  closing sentence are rewritten; the chapter lead, the two SQL blocks, the three notes, every question and answer label stay
  byte-identical.
- `book/parts/closing.typ` (「结语」 and 「后记」): the closing's paragraphs and its four numbered principles,
  and the afterword's five parts, are rewritten; every reference, index mark, table pointer and the author
  line stay byte-identical.
- `publication/acceptance/reviews.toml`: the commands review and the reading of the changed passages by
  readers who did not write them.
- `CHANGELOG.md`: one Unreleased entry.

Numbers, commands and their parameters, quoted words, limits, who answers for what, and chapter and table
references stay as they are. No chapter is merged or renamed, no term is renamed, no name or quotation is
invented. The chapters already rewritten and the back matter (appendices, 速查, 工具地图, 条件与依据, 索引)
are not in this Change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The rewrite stays inside the requirements of `chinese-prose`, `book-argument`, `manuscript-structure`
and `reader-exercises`; `.openspec.yaml` sets `skip_specs: true`.

## Impact

Five files of `book/`, `publication/acceptance/reviews.toml` and `CHANGELOG.md`. The edition's page count is
measured against the baseline of 212 pages and the ceiling of 256. No release, tag or publication of `main`
is authorized by this Change.
