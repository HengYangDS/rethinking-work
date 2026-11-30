## Context

See the [proposal](proposal.md). The counted places, their judges, reasons and proposed fixes are in the sampler's
`run-e3982fd/errors-final.tsv`, `errors-detail.md` and `RESULT.md`, with its search of the book for each counted kind.
The corrections were read by a free cold reader (a Claude subagent), whole paragraphs at the judges' bar, and three
more readers went over every sentence in which a comma or semicolon follows a colon; their results and how each was
taken are in the local evidence `sample-e3982fd-corrections/coldread/`.

## Goals / Non-Goals

Goals: every counted place corrected, with every place of the same kinds in the book, in the book's voice and in the
fewest words, keeping each passage's facts and every chapter on its pages.

Non-Goals:

- Places of other kinds that no reading counted.
- The release, which follows a clean re-read under the owner's agreement.

## Decisions

1. **A colon's explanation ends at its full stop.** GB/T 15834—2011 A.6.2 lets a colon's scope run to the full stop,
   so a clause that answers something other than the colon's lead begins its own sentence. In the walkthrough's
   conclusion box, 「是否完整」 now ends with a full stop; in its last paragraph, 「一件事」 does, and the next sentence
   names its subject (「这十二次也不能与……相比」), since 它 after a sentence whose subject is 范围 read back to the wrong
   noun; 这十二次 answers the paragraph's opening and stands against 「那三次运行」.
2. **打钩.** The tick of a checklist is written 打钩 (`run.typ:28`), the only place of 打勾 in the book.
3. **认证失败或权限不足.** 权限 does not 失败; the row's left cell now names the two cases its right column already
   tells apart.
4. **What the error points to.** 报错指向的是 set a cause against a whether-question. The sentence now says what the
   error points to (「报错指向的是检查的条件」, in the book's words, as at `diagnose.typ:50`, `:52` and `:57` and
   `practice-doing.typ:124`) and what it cannot support (「不能据此断定数据与程序不兼容」); that the conditions caused
   the failure stays where the retry proves it, later in the paragraph. 「报错指出的是检查的条件有缺陷」, drafted
   first, said more than the error does before the retry.
5. **The same kind across the book.** A script listed the 888 sentences in which a comma or semicolon follows a colon
   (206 semicolons, 682 commas), and three readers judged them in three parts. They found six places of the kind and
   left seven undecided. All six are corrected (`choice.typ:16`, `orchestrate.typ:49`, `evaluate.typ:17`,
   `boundaries.typ:25`, `diagnose.typ:27`, `growth.typ:14`). Five of the seven are corrected by the same test, because
   the clause after the punctuation answers something other than the colon's lead: how each host picks a model
   (`agent.typ:68`), the consequence of an unstable answer (`evaluate.typ:8`, as `choice.typ:16`), the `-n` of the
   next command (`memory.typ:77`), where ability grows (`growth.typ:43`) and the inference drawn from the experience
   (`leading.typ:23`). Two stay. In `agent.typ:133` the lead asks which file the tool will 改写, and the clause on
   `project` says that this file is written, so it answers the lead. In the scheduled task's "什么算失败" item
   (`run.typ:115`), the success line is part of how a failure is detected, since it tells a task that never ran from
   one that went well. `leading.typ:21` also stays, as its reader judged: 「只靠招聘……」 argues for the lead's own pair
   of means.

## Risks / Trade-offs

- **Layout.** Every correction keeps its line count; on a scratch build every chapter keeps its pages and its last
  page's lines, the edition stays at 196 pages, and the four layout rules checked early pass. `tests/test_layout.py`
  decides in a host ticket.
- **Counts the earlier reads did not make.** All five places were counted by Neon alone; `walkthrough.typ:83` is
  unchanged since `2039b35`, where every judge said no to a note on the same sentence. They are corrected all the
  same: the acceptance rule counts any judge's yes.
- **打钩** rests on the readers' and Neon's knowledge of the dictionary form; no dictionary was opened.
- **Sentences that now begin with 所以 or 因此** (`evaluate.typ:8`, `choice.typ:16`) keep the connective that carried
  the consequence before; the cold read of the corrections judged them.
- **Wording the cold readers offered and not taken.** 「本章“上手”还会再派一次」 (`orchestrate.typ:49`): the book
  writes 「本章“上手”」 with a verb directly, as at `tools.typ:93`. 「所以，一两次出色的回答证明不了……」
  (`evaluate.typ:8`): the kept comma marks the subject as before.
- **The search's reach.** The 888 sentences are those in which a comma or semicolon follows a colon; an explanation
  that runs past its lead without either mark is outside this kind and was not searched.
