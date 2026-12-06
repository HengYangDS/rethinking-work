# Tasks

Scope: the deductions of the ten first-round opinions of the two panels of 2026-12-06, sorted in
`build/evidence/rework-20261206/ledger.md`, and the author's decision of 21:48 to rebuild the skeleton and the argument.
New scope enters as a task here before it is worked. Order is the dependency order: the skeleton sets the page budget,
the page budget constrains each later batch, and the sentences come last.

## 1. Evidence complete

- [ ] 1.1 The three opinions still owed are in `build/evidence/panel-20261206/` and the ledger is refreshed from
      twelve; done when `panel-1/round1` and `round2` and `panel-2/round1` and `round2` each hold their six files and
      the ledger's totals and page deltas read the final ten... twelve.
- [ ] 1.2 Every ledger item is either a task below, a task of this Change, or a line under the design's Non-Goals with
      its reason; done when no item is unaccounted for.

## 2. Skeleton

- [ ] 2.1 Each numbered part opens on a title page with its number, its name, one sentence saying what the part asks
      and a reading hint; done when the built PDF shows the page before each part's first chapter carrying
      number and name alone, and the contents give the part's page.
- [ ] 2.2 Part three's title page carries the map from the six properties to the chapters, and catalogue material that
      Appendix C repeats leaves `book/parts/tools.typ`; done when the tools chapter holds no list that Appendix C
      states, and the part runs four pages shorter than at `6ba63ad`.
- [ ] 2.3 Part six runs 6–8 pages and the closing 2–3, with the four predecessors numbered and the extra step in a
      paragraph of its own; done when the built PDF's part six spans six pages or more and the closing two or more.
- [ ] 2.4 The preface ends by page 3, and the contents are followed by three reading paths that name chapters; done
      when the preface's last line stands on page 3 and each path is one sentence a reader can follow.
- [ ] 2.5 The afterword no longer denies that a part is arranged by tool layer where the book says it is; done when the
      afterword and part three agree, read against each other.

## 3. Page budget

- [ ] 3.1 The named cuts land before any addition: merged repeated examples, condensed product runs, the tighter
      Appendix D table, the practice-four answer space, the two interface transcripts, the Appendix A installation
      passage; done when the build of this batch reads at least seven pages shorter than `6ba63ad`.
- [ ] 3.2 Each later batch returns the pages it adds; done when the build after each batch in groups 4–7 reads 200
      pages or fewer, and the final build does too.

## 4. Apparatus

- [ ] 4.1 A colophon page at the end carries licence, edition, revision note, font rights and the release address;
      done when the contents page's footer holds none of them and the last page holds all.
- [ ] 4.2 The index runs two pages with twenty to thirty subject entries drawn from 表 43 and the checklists, the
      checklists' entries and no low-value tool entries; done when 表 43 and the index name the same entries and the
      index's page count reads two.
- [ ] 4.3 Each 做法清单 card carries its number 1–16 and 表 42 lists the sixteen by number and name; done when a check
      reads the sixteen from the text and fails on a card without a number or two cards with one.
- [ ] 4.4 Figure 2 is split, figures 7 and 9 are cut or redrawn, and the two core figures are reset so their labels read
      at print size; done when a reader can read every label on the page at 100% and no figure repeats the text beside
      it.
- [ ] 4.5 The long restatements on pages 170 and 179 become a table or a list, and the six identical chapter closers
      become at most three; done when no closing repeats its neighbours' form and the two passages read as lists.

## 5. Argument

- [ ] 5.1 The organisation the title promises is answered where the book turns from one person to a group and again
      where it turns back to the reader; done when each turn carries its answer in one to three paragraphs.
- [ ] 5.2 Responsibility's split against the classic principle is stated as the conditions a criterion must satisfy;
      done when the section names the principle, states the split and gives the conditions.
- [ ] 5.3 A goal form a team can write (five lines) and an attainment scale read as a whole judgement; done when a
      reader can copy the form from the page.
- [ ] 5.4 Paying by attainment is set against the evidence on motivation the book already cites; done when the tension
      is stated and the resolution is left to the team with its cost.
- [ ] 5.5 A table of team measures names what each measure can and cannot see; done when the team chapter carries the
      table and cuts the passages the role chapter already states.
- [ ] 5.6 The redundancy of the second statement of advancement levels on pages 164–166 is removed and replaced by a
      plain statement of the load question; done when the book states it once.

## 6. Readers and practice

- [ ] 6.1 The team lead's path is named in the preface and carried by part five and the fourth practice group; done
      when the path names its chapters and part five serves it without a detour.
- [ ] 6.2 Each of the four practice groups states its goal, its time and its completion mark; done when a check reads
      the three from each group's opening and fails on the one that lacks them.
- [ ] 6.3 Appendix A closes with one exercise that joins delegation, checking and handoff on a task from the reader's
      own week; done when the exercise names its artefacts and its successor can follow it alone.
- [ ] 6.4 The gaps the readers named in the practice pack are closed: practice two names the memory chapter, practice
      one's fourth answer matches the output, and the pack's check skips a missing optional tool instead of failing;
      done when the pack's checks pass on a machine without that tool and the two wording defects are gone.

## 7. Sentences and accuracy

- [ ] 7.1 The layout-shaped passages: page 58's file-priority rule as a table, page 111's six conditions split, page
      129's three statistical judgements in separate sentences, the fifth chapter's five labels lightened, page 179's
      four maxims as a list; done when each reads as its form allows.
- [ ] 7.2 Facts and names: the afterword's date, the three terms settled once (约化, 理解, 原件), the Laozi quotation
      removed, and the sixteen-point standard deviation restated as a ceiling with a paired comparison; done when a
      reader finds one form of each term in the book and the quotation is gone.
- [ ] 7.3 Version-sensitive assertions carry 「在本版实测，换版本先试」 once per family, and the cache price cites the
      billing page; done when no assertion about a product's behaviour stands without that bound.
- [ ] 7.4 The practice pack's answer and check defects are corrected with 6.4; done when `tests/test_practice_pack.py`
      passes and the fourth answer names the output the exercise prints.

## 8. Verification

- [ ] 8.1 The edition builds within its ceiling and its layout rules; done when it has at most 200 pages, no compiler
      warning, and `tests/test_layout.py` passes in a host ticket on this head.
- [ ] 8.2 The commands review and the reading of the changed passages are recorded in
      `publication/acceptance/reviews.toml`; done when `tests/test_acceptance.py` passes.
- [ ] 8.3 The new checks for part title pages, checklist numbering and practice fields pass, and each fails on a
      source that lacks its subject; done when both directions are seen in the test output.
- [ ] 8.4 `just check` passes on the final head; done when format, prose and tests are green in one run.
- [ ] 8.5 One reviewer who has not seen this Change reviews the whole change before the archive; done when its
      findings are answered in code or in the design.

The full proof runs once, on the archive head, as the landing procedure orders. The two panels of the re-measurement
are dispatched and read by sessions that have not seen this Change; this Change stops at the frozen candidate.
