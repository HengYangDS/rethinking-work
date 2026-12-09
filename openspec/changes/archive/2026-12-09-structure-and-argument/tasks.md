# Tasks

Scope: the deductions of the twelve first-round opinions of the two panels of 2026-12-06, sorted in
`build/evidence/rework-20261206/ledger.md`, and the author's decision of 21:48 to rebuild the skeleton and the argument.
New scope enters as a task here before it is worked. Order is the dependency order: the skeleton sets the page budget,
the page budget constrains each later batch, and the sentences come last.

## 1. Evidence complete

- [x] 1.1 The twelve first-round opinions are in `build/evidence/panel-20261206/` and the ledger carries all of them;
      done when `panel-1/round1` and `round2` and `panel-2/round1` and `round2` each hold their six files, the ledger's
      totals read the twelve (mean 85.63), and no opinion's item is missing from its A, B or C rows.
- [x] 1.2 Every ledger row is a task below, or a line under the design's Non-Goals with its reason; done when all
      twenty-seven A rows, twenty-five B rows and eleven C rows are accounted for and none is unaccounted for.

## 2. Skeleton

- [x] 2.1 Each numbered part opens on a title page with its number, its name, the sentence that says what the part
      asks, its chapter span and a reading hint; done when the built PDF shows the page before each part's first
      chapter carrying those five and not the first chapter's title, and the contents give the part's page.
- [x] 2.2 Part three's title page carries the map from the six properties to the chapters, and catalogue material that
      Appendix C repeats leaves `book/parts/tools.typ`; done when the tools chapter holds no list that Appendix C
      states, and the title page maps the six properties to chapters. Measured at `12b459d` (review
      `REVIEW-a2-12b459d.md`): the part is 52 pages, the same as at `6ba63ad` — the tools chapter's body is one page
      shorter and the title page adds one — so the four pages this task estimated are not here; they sit in the
      per-chapter compression account (A9–A21).
- [x] 2.3 The closing numbers its four predecessors and sets the step the book takes beyond them in a paragraph of its
      own (`9974276`); done when the built PDF shows both on the closing's one page. The growth of part six to 6–8
      pages in two chapters and of the closing to 2–3 is left to the next edition by the author's decision of
      2026-12-09 (design, Decision 11).
- [x] 2.4 The preface ends by page 2, and the contents are followed by four reading paths — a starter, a member, a
      team lead and a reviewer — that name chapters; done when the preface's last line stands on page 2 and each path
      is one sentence a reader can follow.
- [x] 2.5 The afterword no longer denies that a part is arranged by tool layer where the book says it is; done when the
      afterword and part three agree, read against each other.
- [x] 2.6 The afterword keeps its one page: half a page saves none, since Appendix A opens on a new page, and its
      定下的做法 paragraph is the book's only statement of 先约化，再推演 (ledger A22, withdrawn on measurement,
      12-08); done when the afterword is one page and still carries that paragraph.

## 3. Page budget

- [x] 3.1 The cuts were to fund part six and the closing (2.3) and the evaluation tasks (6.7). Settled: the
      advancement-level restatement (A18, space within its page), the afterword (A22, withdrawn) and the sparse pages
      (A23, measured at none). The evaluation tasks landed at 200 pages (`015cff6`) and 2.3 adds no page after the
      author's decision of 2026-12-09, so the two cuts not taken, the Appendix D table (about 1.5 pages) and the
      practice-four answer space (about 1.2), stay in the ledger as the next edition's reserve; done when 2.3 and 6.7
      stand in a build of 200 pages or fewer.
- [x] 3.2 Each later batch returns the pages it adds; done when the build after each batch in groups 4–7 reads 200
      pages or fewer, and the final build does too.

## 4. Apparatus

- [x] 4.1 A colophon page at the end carries licence, edition, revision note, font rights and the release address;
      done when the contents page's footer holds none of them and the last page holds all.
- [x] 4.2 The index stays three columns on one page, since two columns would cost a page the ceiling does not have,
      and gains 带宽 and 核对清单, the two entries a reader looked for and could not find; the tool entries left after
      `dd265f6` stay, as the only page entry for the names that 表「各层和各类别的工具及其职能」 gives by chapter
      (ledger A7, 12-08), while the five that commit dropped (ast-grep, difftastic, jq, oasdiff, ripgrep) are reached
      through that table, since five more lines would take the index past its page; done when the index is one page,
      带宽 and 核对清单 point at their pages, and 五问 points at its definition and at the chapter that lists the five
      questions.
- [x] 4.3 Each 做法清单 card carries its number 1–16 in reading order, and the index's 做法清单 entry lists the sixteen
      by name, since the index sorts by pinyin and prints no number (ledger A8, 12-08); done when a check fails and
      names the card when a card carries no number, two cards carry one, or the numbers do not run in reading order.
- [x] 4.4 Figure 2 stands as two columns with its three criteria named in the caption (the publisher's alternative to a
      split, which the page budget could not fund), figure 7 is redrawn as a comparison of when each way applies and
      what it watches, figure 9 is cut with its source, and the figure type is set one step up; done when every label
      reads at print size and none of the three repeats the text beside it. Set in `publication/layout/style.typ`
      (`figure` 9.5 pt for box titles, `figure-detail` 8.5 pt for detail and arrow labels, against `body-size`
      10.5 pt).
- [x] 4.5 The closing's restatement of the four predecessors reads as a list, and the six identical 「会换」 closers
      are gone; the 带领 passage in chapter 30 stays prose, since it carries the turn from the three points of
      responsibility to leading, which a list would flatten (ledger A21, 12-08); done when the four predecessors stand
      as a list and no chapter closes with 「会换」.

## 5. Argument

- [x] 5.1 The organisation the title promises is bounded where the book first names it: page 7 separates the team
      from the organisation and states that the design above the team does not rest on this book; the account owed
      upwards is withdrawn, since it argues that layer (ledger A13, 12-09); done when page 7 carries the boundary and
      no later chapter argues the layer it declines.
- [x] 5.2 An attribution check (put another person in the same arrangement: does the same fault recur?) and
      appraisal set apart from reward as two successive steps; the statement against the classic principle goes with
      A13's boundary (ledger A14); done when a reader can point at the step that checks attribution and at the step
      that sets appraisal apart from reward.
- [x] 5.3 A goal form a team can write (five lines) and an attainment scale read as a whole judgement; done when a
      reader can copy the form from the page.
- [x] 5.4 Paying by attainment is set against the view that reward crowds out interest, stated in general terms since
      the book holds no source entry for that research (A16, `5b98b0e`), with the book's answer and its cost: what
      cannot be priced is counted too, or nobody does it; done when the tension, the answer and the cost stand in one
      paragraph.
- [x] 5.5 A table of team measures names what each measure can and cannot see; done when the chapter 怎样知道变好了
      (`improve.typ`) carries the table. The passages it repeats from the role chapter were to be cut; the section
      already held only one sentence pointing back, so there was none to cut (ledger, A-group review).
- [x] 5.6 The redundancy of the second statement of advancement levels on pages 164–166 is removed and replaced by a
      plain statement of the load question; the grade names and the meaning of each level go with it, keeping only
      that growth widens what one can be relied on for and that appraisal reads direction, not items; done when the
      book states it once and names no grade.
- [x] 5.7 The six questions are recalled once each in the chapters that answer one of them (24, 26, 28), and 表「书中的用语」
      and the index each carry an entry; done when a reader meets the frame three times after chapter 22. In the
      200-page build of 2026-12-08: pages 143, 151 and 159; 表「书中的用语」 carries 六问 after 位置; the index reads
      「六问 138，143，151，159」.
- [x] 5.8 The three criteria (reversible, checkable, survives restatement) stand as a three-row table naming the
      trigger and the check for each; done when the table fits on one page and the chapters that state a criterion
      point at it. In the 200-page build of 2026-12-08: 表 3 三条判据 stands in chapter 3 with 判据 / 对应 /
      什么时候用 / 查什么; the prose that the table repeats is gone from the section, so the chapter keeps its length.
      The chapters that state a criterion now name its row: 4 (question), 8 (choice), 13 (boundaries, twice),
      15 (delegate), 16 (verify) and 20 (orchestrate); the reference prints as 第三章表 3 with the row's name.

## 6. Readers and practice

- [x] 6.1 The team lead's path is named in the preface and carried by part five and the fourth practice group; done
      when the path names its chapters and part five serves it without a detour.
- [x] 6.2 Each of the four practice groups states its goal, its time and its completion mark (all four since
      `9418a44`); done when the time and the completion mark are declared with `practice-plan(time:, done:)` and
      printed from there before the group's first question, the goal stands as the chapter's lead, and a check reads
      the declaration and fails, naming the group, when the plan is missing or follows a question. The goal itself is
      not checked.
- [x] 6.3 Appendix A closes with one exercise that joins delegation, checking and handoff on a task from the reader's
      own week; done when the exercise names its artefacts and its successor can follow it alone.
- [x] 6.4 The practice pack's two reader defects are settled: practice one's fourth answer matches the output (B9,
      run on 12-08), and Appendix A states that the pack's checks exit non-zero when an optional tool is missing, which
      is expected, while the checks keep failing on a missing executor as `tests/README.md` states (B10, `5b98b0e`);
      practice two's memory exercise is ledger item C9 and stays under the Non-Goals; done when Appendix A carries the
      sentence and `tests/test_practice_pack.py` passes.
- [x] 6.5 A starting path a team can follow in its first five weeks (A25 set the span; the draft read "first month"):
      where to begin and what the five weeks hold, told apart from the members', leads' and reviewers' reading paths;
      done when the path names the chapters it uses and a lead can plan the five weeks from the page alone.
- [x] 6.6 Appendix A opens with a three-path table — a member reading alone, a lead, a team reading together —
      giving the weeks, the chapters and the acceptance for each; done when a lead can plan a cycle from the table
      alone and the preface's two readings point at it. In the 200-page build of 2026-12-08: 表「三条用书路径」 in Appendix A,
      three rows — 一个人自读 五周, 带着人读 五周, 团队共读 四周（合计九周） — with the parts, chapters and practice
      groups each path uses; all three paths carry 交出去以后 and its 练三, so no part of the book is left out of every
      path. The preface's 起步, 成员 and 带领团队 readings agree with the table, and 起步 names 第九章 before 第十章.
- [x] 6.7 The evaluation chapter carries three to five tasks with their standards written before the run, built on
      the practice pack's `cases/historical-snapshot` data; done when a reader can run one and see it fail before it
      passes. The three are scored by the pack's own ruler; the pack's promptfoo configuration stays the general
      example the chapter introduces, since promptfoo scores a model's output and these tasks score a query's rows.
- [x] 6.8 The evaluation chapter assigns `CASE` before any printed command reads it: the ruler's two commands stand
      after the hands-on block that sets `PACK` and `CASE`; done when every command in the chapter reads only names
      the chapter has already set, in the order the page prints them.

## 7. Sentences and accuracy

- [x] 7.1 The layout-shaped passages: the file-priority rule as a table (表 16, `context.typ`), the table of an
      instruction file's four sections (表 18, `context.typ`) without the exercise pack's own paths and conventions,
      the scheduled run's six failure conditions split (`run.typ`), the evaluation chapter's three statistical
      judgements in separate sentences (`evaluate.typ`), the five groups 甲 to 戊 lightened (`walkthrough.typ`), the
      closing's four maxims as a list (`closing.typ`); done when each reads as its form allows and no row of that
      table names a directory or a convention a reader's own machine does not have.
- [x] 7.2 Facts and names: the afterword's date; the three terms settled once, each a row of 表 48: 归结 (whose
      row says 约化 means the same), 弄明白 for building a model of a thing (the term review B7 settled where this task
      first named 理解, which stays an everyday word) and 原件; the Laozi quotation removed; and the sixteen-point
      standard deviation restated as a ceiling with a paired comparison; done when a reader finds one form of each
      term in the book and the quotation is gone.
- [x] 7.3 Version-sensitive assertions carry 「在本版实测，换版本先试」 once per family, and the cache price cites the
      billing page; done when no assertion about a product's behaviour stands without that bound.
- [x] 7.4 The practice pack's answer and check defects are corrected with 6.4; done when `tests/test_practice_pack.py`
      passes and the fourth answer names the output the exercise prints.
- [x] 7.5 Every table and figure the text points at is named by its number: the forty-eight tables and eleven figures
      once through, and then a reading of every 「下表」「表中」 left in the text; done when a reader can find each
      table and figure from the sentence that discusses it and no positional reference points past a page break.
- [x] 7.6 The five argument sentences the late opinions name: chapter 22 gains the step that makes the six questions
      the landing condition in a data department; the handoff checklist says which layer it has checked (behaviour,
      reasoning or delivery); chapter 9 limits what a passing test prevents; chapter 7 states when the evidence is
      enough to assert; chapter 31 states what is lost when the lowest rungs are skipped; done when each reads as a
      step a reader can follow and none is left to the reader to supply.
- [x] 7.7 The rules teams need where two people or a short week meet: how two people writing one memory entry are
      resolved (one owner, or through review); the chapter of 表「一群人的工作，先看这四项」 names the fallback when review time runs short, the
      review time set before the option is chosen; the six-layer search says where it stops; done when a team can act
      on each without asking the book a further question.
- [x] 7.8 Appendix A maps the practice pack's three team-lead questions to their chapters, and page 44 tells apart the
      two outcomes of a run that returns nothing (it says so, or it invents one) by the record: every number in a
      report needs a tool call and its output behind it (B23, B24, `b3495e7`; prose, since a table would cost a page
      the ceiling does not have); done when Appendix A carries the mapping and the page carries the test.
- [x] 7.9 The style rule the two editors asked for is stated in the design and followed in the text: quotations and
      command output are evidence and do not obey the third-person rule; done when the rule is written once and no
      printed transcript has been rewritten into reported speech.

## 8. Verification

- [x] 8.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages, no compiler
      warning, and `tests/test_layout.py` passes in a host ticket on this head.
- [x] 8.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.
- [x] 8.3 The new checks for part title pages, checklist numbering and practice fields pass, and each fails on a
      source that lacks its subject; done when both directions are seen in the test output.
- [x] 8.4 `just check` passes on the final head; done when format, prose and tests are green in one run.
- [x] 8.5 One reviewer who has not seen this Change reviews the whole change before the archive; done when its
      findings are answered in code or in the design. Twelve defects and ten notes on 20128ca; each is answered in
      the commit that follows it, and N4, N6 and N10 as its message says.

The full proof runs once, on the archive head, as the landing procedure orders. The two panels of the re-measurement
are dispatched and read by sessions that have not seen this Change; this Change stops at the frozen candidate.
