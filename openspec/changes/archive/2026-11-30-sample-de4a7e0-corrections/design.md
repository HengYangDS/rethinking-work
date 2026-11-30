## Context

See the [proposal](proposal.md). The counted places, their judges, reasons and proposed fixes are in the sampler's
`run-de4a7e0/errors-final.tsv`, `errors-detail.md` and `RESULT.md`, with its search of the book for each counted kind.
The corrections were read by a free cold reader (a Claude subagent), whole paragraphs at the judges' bar; its points
and how each was taken are in the local evidence `sample-de4a7e0-corrections/coldread/`.

## Goals / Non-Goals

Goals: every counted place corrected, with every place of the same kinds or facts in the book, in the book's voice and
in the fewest words, keeping each passage's facts and every chapter on its pages.

Non-Goals:

- Places of other kinds that no reading counted.
- The release, which follows a clean re-read under the owner's agreement.

## Decisions

1. **RTK is named for what it does.** Its first mention in reading order is the context chapter's record of the
   instruction files; it now reads 「由压缩命令输出的工具 RTK 写入（见#chapref(<tools>)）」, the tools chapter's own
   description of it.
2. **What is strict is the rule.** The structured tool's row says it carries a parameter format and a returned format;
   the fitting cell and the sentence after the table now say these are strictly set (「参数和返回格式须严格规定」,
   「需要严格规定参数和返回格式时」), not that the parameters are strict.
3. **A hook's three cases do not overlap.** A failed run presupposes a trigger; the cases are 「触发后成功、触发后失败、
   停用」.
4. **The allowlist guards.** Operations that a permission can hold back are 「由放行清单、钩子或沙箱把关」, not handed to
   them to run.
5. **The figure checks against the present.** 「对照现状核实」 gives 对照 its object; the chapter's prose keeps
   「对照眼前的情况」.
6. **The fix kept the dropped null rows.** `export_bug.py` kept rows by truth value, dropping nulls and zeros;
   `export_fixed.py` keeps rows that are not null, so nulls are still dropped. The memory chapter now says that after
   the fix null rows were still dropped (「修复之后，空值所在的行仍被删去」), which the record left out; the sentence no
   longer repeats 「那次修复」 from the one before.
7. **The first exercise's search.** No file of the case folder contains 导出, so a literal search could not return
   `export_bug.py`. The record's first step is a search by file name (「按文件名查找 `export_bug`」), which returns that
   one file; the answer says so, and its point stands: it found the function's file, not its callers.
8. **The removed path and the allowlist.** oasdiff reports the path `/research-snapshot` removed with its `GET`
   operation; the sentence now names the path and the operation apart. The unattended row's allowlist lists the query
   commands and a write permission for one directory, nouns that 列出 can take. In the same row, Codex's
   `workspace-write` also refuses network (the boundaries chapter's sandbox section), so the clause that sets these
   two settings against the cost now names it: 「管的是可写的范围、能否联网和是否询问」.
9. **The standard names the acceptable reasons.** A reason that can be stated does not make a difference acceptable;
   the standard now asks that each difference's reason be found and be one of three kinds (old wrong and new right,
   different recording, upstream revision). The report's second half holds when every difference meets it; its first
   half, that the new data is better, needs some differences where the old was wrong and the new is right; with none,
   the new data is only different (「一处也没有，新数据就只是与旧数据不同，说不上更优」). The next paragraph, that
   reasons themselves need checking, follows unchanged. The improve chapter restates this standard for its parallel
   run; it now follows it (「每一处差异都查明了原因，原因属于那一章列出的几种，也经过核验」), found by the cold read, which
   the sampler's search by the counted words could not find.
10. **Five instruction files.** Appendix D says the two helpers loaded five instruction files; the walkthrough now says
    「这些文件不在练习包中」.

## Risks / Trade-offs

- **Layout.** Two pages take one more line (pp. 64 and 101 on a scratch build), within their pages; every chapter keeps
  its pages and its last page's lines, the edition stays at 196 pages, and the four layout rules checked early pass.
  `tests/test_layout.py` decides in a host ticket.
- **Counts the earlier reads did not make.** Six of the twelve places sit on text that the sample of `2039b35` or the
  read-through of `391163c` read, where every judge said no to the same point. They are corrected all the same: the
  acceptance rule counts any judge's yes, and two of them (the search for 导出 and the null rows) are wrong on the
  exercise pack's facts.
- **Wording the cold reader offered and not taken.** 「其中的 `RTK.md` 由 RTK 写入；RTK 是……工具」 for RTK's first
  mention: the kept wording is the tools chapter's own and shorter. 「触发后执行成功……」 in the hook row: 成功 and 失败
  read plainly in the cell. 「三个圈表中」 for 「表中」 in the boundaries chapter: the sentence before names the three
  rings, and no judge counted it.
