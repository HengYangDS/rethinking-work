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
   exercise checks and deletes the scratch bank; the sentence before the commands says that `-n` gives a readable
   name, not the identifier. Checked against `hindsight bank create --help` (1.2.1): `<BANK_ID>` "Bank ID", `-n` "Bank name".
2. The ast-grep sentence keeps its point, that the pattern names one variable, and drops 恰好写作, which the sampler
   found false: the same pattern also matches the subscript written with spaces. Its subject is the pattern, not
   `row` (所以这个模式只匹配以下标……读取变量 `row` 的地方).
3. The brief in `tools.typ` gains 你 and 反馈, so that the agent is the one who reverts; the exercise, its steps and the
   recorded runs (appendix D, rows 钩子 and 钩子的报告) are unchanged in substance.
4. The figure's last node reads 记错时写入纠正; the caption and the text already carry the condition.
5. For 前四种, the wording is where a doubt starts (从字面就能看出可疑之处), as each item's own advice says (追问依据, 退回去请它写明); the
   verdict needs the source.
6. For the changed explanation, the claim is narrowed to what the report shows: two explanations may support one
   conclusion, so the reader cannot tell which one this conclusion rests on, and both are re-checked.
7. 谁 for a trigger, a caller, a callee and a writing process is replaced by 什么, 哪里 and 哪个进程; the heading
   「结构：哪里调用了它」 and the question in the paragraph under it stay alike, and the back matter's tool map follows. 谁
   stays where it names an acting party (agents in the tool map's Orca row) or in set phrases (谁也不必等待谁,
   谁影响谁、谁依赖谁).
8. For the catch-up check, a script run by Hermes receives no scheduled time (Hermes's
   `cron/scheduler_script.py` builds its environment without one), so the fix the sampler offered first, comparing
   with the run's own scheduled time, is not available. The claim is narrowed instead: the check stops any run too
   late, a catch-up included, except one that lands near some day's planned time; `--catch-up off` stops the catch-up;
   both are needed.
9. Two run-chapter sentences were tightened so that the chapter keeps its page count: its last page was full.
10. A free cold read of `3f6802e` (`sample-2039b35/coldread/cold-reader-3f6802e.md` in the evidence) found no counted
    error, one missed place of decision 7's kind (`context.typ` 调用了谁) and notes; the follow-up takes the missed
    place, `orchestrate.typ` 是谁写上的, and six wordings: the ast-grep subject, the trigger's agent (网关按表启动), the
    catch-up clause without 当天 three times, `-n` as not the identifier, 从字面, and 无法连通 for the colloquial 连不通.
11. The sampler's re-read of `3f6802e` (`reread-3f6802e/RESULT.md`) counted nothing; of its notes, the follow-up takes:
    工具 for the 它 that now follows `export_rows`; the memory chapter's bank as the plugin's library for each
    repository, apart from the scratch bank; 两版报告 in the verify example. The runs that `tools.typ` and appendix D
    report used the brief's earlier last sentence (看到之后把它改回去, 0.2.3): appendix D's 钩子 row now says so and the
    text says the four interactive runs followed 当时书中的步骤. Rerunning the `claude -p` trials with the new words would
    be a paid run, which needs the owner's word. The figure's box keeps 记错时: the section heading and the caption say
    记错了, and the text adds 已过时.
12. A second free cold read (`sample-2039b35/coldread/cold-reader-6fdef43.md` in the evidence) found two errors in the
    follow-ups, now corrected: the ast-grep sentence had narrowed the pattern to reads (it also matches assignment and
    `del`), so it returns to 变量名为 `row`、下标为 `"return_bps"`; the brief's old words are in its second step, not its
    last sentence. Both recorded groups used the same brief (the `claude -p` prompts in the agent-practice evidence and
    the 0.2.3 reader-run sessions both carry 看到之后把它改回去), so appendix D's second row says 同一份委托. Its notes
    taken: 按时刻表 for 按表, which could be read as the five-item table; the memory chapter's opening without 按仓库划分
    twice; 对照两版报告 in the verify example.
13. The sampler's readers of `11dc544` and `6fdef43` (recorded, not judged) raised points weighed before the head is
    called final. Taken: 标记 for 写上, as the orchestrate chapter calls the worker's step; 这样的运行 for 迟到过久的运行, so
    the stopped run is the one past the day's planned time by the set limit; the two `claude -p` runs 用的是当时的委托 and
    the four interactive runs drop 是……的; code-review-graph named where `jq` follows. Declined: the run chapter's
    「清单只列了读文件和以只读方式打开库的查询」 holds as a description of the two entries, and the same sentence sends
    what read-only protects to the next paragraph, which shows `copy … to` writing a file; 调用了什么 stays beside the
    structure section's 代码字面上写明的关系, which states the graph's limit.
14. A third free cold read (`sample-2039b35/coldread/cold-reader-8439385.md`) found no error in `6fdef43..8439385`.
    Of its notes, taken: 这条查询 for code-review-graph, whose `build` prints plain text; 即使 before 对照两版报告; appendix
    D's 委托中第二步的末尾 and the second row in the form of the table's other rows (同一个练习，同一份委托，会话……). Not
    taken: 网关按时刻表启动它, which reads more exactly but pushes the run chapter to a ninth page; the question 什么触发它
    and the chapter's earlier 由网关启动任务 fix the object. The book's four interactive runs are the 0.2.3 run's and the
    three reruns of 11-21 (`reader-run-0.2.3/rerun-20261121/README.md`); a fifth session that carries the brief is not
    one of them.
15. The sampler's re-read of `fd934cd` (`reread-fd934cd/RESULT.md`) counted two places. The trigger sentence's 启动
    had no object and could read as the gateway starting itself, as it does in the chapter's 网关作为后台服务启动; it
    reads 网关到时启动它, one character shorter. Appendix D's 条件与结果 column wrote counts in two forms; the first fix
    (Chinese numerals, `5ad4c63`, `96db469`) was counted the other way by the re-read of `96db469`
    (`reread-96db469/RESULT.md`), because the same table's 次数 column writes the same counts in Arabic numerals and a
    table is its own context (GB/T 15835—2011 4.3; the acceptance document's readings). The rule now, for the whole
    table (its 试验, 次数 and 条件与结果 columns): every count is in Arabic numerals, as the 次数 column writes them,
    including a count of one, which is the 一 that cannot be dropped without changing the sense (另 1 次, 各运行 1 次,
    只让它运行 1 条指定的命令, 派出 1 个通用类型的帮手); 一 that can be dropped is the indefinite article and stays (写出一
    条命令), as do 同一, 另一种, 每一, 任何一, 哪一, 一对 and 一半, ordinals (第一轮, 第二次), 几 and the 一个
    paired with it (一个汉字约合几个 token), and quoted words (“应该得到五只”). Trial names that carried a count were
    renamed after what the row asks (零收益行的修复, 各类帮手读到什么), and the `plan` row cites the first as 本表第一行
    那份委托. A cold read of the whole table at
    `0f424e0` (`sample-2039b35/coldread/cold-reader-0f424e0.md`) found the places the first statement of this rule had
    left (the trial names, 共两批, two counts of one) and an ambiguity in the `plan` row (只改 1 行的修复委托), all taken; a
    second, at `c83478c` (`coldread/cold-reader-c83478c.md`), found one more count of one (只有 1 句规则) and four notes on
    names and wording, taken; an errors-only read at `9476694` (`coldread/cold-reader-9476694.md`) showed that a
    distributive 各 with 一 is a count too (各 1 批 beside 共 2 批, 各 1 个 beside 3 种), so 各 1 份, 各 1 个 and 各 1 批 are
    Arabic throughout the table. The re-read of `9c76a79` (`reread-9c76a79/RESULT.md`) split on whether 一份 before
    a file is a count or an article and counted two places on one judge each; the numeral is dropped there and in its
    kind (放只有 1 句规则的 `AGENTS.md`, 只有写着标记词的 `AGENTS.md`, 每次都用新目录, 供应商说明中夹带着), which settles
    them without a ruling on 一. An errors-only read of `83de4e8` (`coldread/cold-reader-83de4e8.md`) found no error and
    named the two numerals left in cells with Arabic counts (为写入列的一条, 写着一个标记词); both are dropped the same way. The
    chapters write no count of runs in Arabic numerals (searched); the rule is the table's, not the book's.

## Risks / Trade-offs

- **Layout.** The run chapter's last page was full; the first draft pushed it to a ninth page (199 in all). Shorter
  wording of the five-items sentence and of the catch-up paragraph brought it back: 198 pages, the three layout rules
  that failed on `3448aab` pass on a scratch build. The cold read's follow-up first made it 199 again (the trigger sentence); 网关按表启动 keeps
  the chapter at eight pages, and every chapter's span and last-page line count equal `3f6802e`'s. A note on the brief
  in the tools chapter split the skill block 11 | 2 on p. 73; it went to appendix D's row instead, and the spans stay
  equal.
- **Recorded runs.** The brief's wording in `tools.typ` now differs by a few words (你, 反馈, 再) from the one the
  recorded runs used; the task it sets is the same.
