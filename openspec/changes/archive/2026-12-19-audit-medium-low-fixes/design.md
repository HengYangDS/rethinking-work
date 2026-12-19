## Context

`build/evidence/full-audit-20261217/ocr-summary.md` merges the whole-repository review of 2026-12-17; the
points that `manuscript-spec-fixes`, `check-fixes-2` and `audit-residual-fixes` did not answer and that lie
outside the paths `layout-book-ruler-fixes` reserves are the residual points this Change takes. Each is
probed in the lane on the current head before it is answered; a point that asks for a rule to be exercised
is probed by breaking the rule or its declaration and watching whether a test fails.

## Goals / Non-Goals

The goal is that every remaining live point of the review has an answer at its owner: the check, test or
document says what it does, or is corrected, and every confirmed defect is fixed with a test that fails on
the old code. Not in scope: the manuscript (`book/`, `exercises/`) but the one comment of `book/metadata.typ` that
review point 13 names, `publication/layout/`,
`publication/notes/`, `tests/test_layout.py`, `tests/test_model_ruler.py`, the reviews in
`publication/acceptance/reviews.toml` other than this head's commands review and reading, and the specs `layout-book-ruler-fixes` reserves (`layout`,
`reader-exercises`, `manuscript-structure`, `editorial-acceptance`), which that lane owns; and any
publication, release or tag authority.

## Decisions

- The findings are listed by location in `build/evidence/audit-medium-low-fixes/residual-candidates.json`
  (205 locations, 317 findings) and, with each finding's full text, in the four `slice-*.md` files beside it.
  Every finding was read again on the lane's head by a verifier that had not written the fix, which named it
  fixed here, answered by an earlier Change, refuted, open or out of scope; the ledger below follows from
  those readings.
- Page report (fable#140, #255). `run` let an `OSError` from a missing tool escape as a traceback; it now
  stops with `page_diagnostics: cannot run <tool>`. `least_lines` computed `round(x + 0.5)`, which rounds a
  whole number of lines up by one under banker's rounding (60 pt over 20 pt gave 4); it is now
  `math.ceil`, and a test holds 48/20 → 3, 60/20 → 3 and 45/26 → 2.
- Acceptance record (astra#332, fable#254, astra#370, fable#136). The writer read a fields file through `tomllib` alone, so an inline
  `reading = [{…}]` passed as a table entry; it now reads the file as entries that each start on a `[[`
  line and refuses any other table, as it refuses a record whose header holds one. A release refused a
  review without `read` but took a `read` without an offset or of another type; it now requires a
  datetime with a UTC offset, and both refusals have a case.
- Test helper (fable#147, astra#377, #413, #414, fable#148). `pdf_tools` asks `command -v` one name at a
  time, since POSIX defines one operand and dash prints the first only; `tracked` reads `git ls-files -z`
  as bytes, so a carriage return in a name survives; `build` keeps a failure, so a second test class in
  the process raises the same error instead of compiling again; the compile waits only for what is left
  of the minute the evaluation started, and is reaped after a kill; `pages` parses the layout XML once per
  build. The diagnostics fixture sets the text's top and bottom edges and a paragraph spacing so that a
  line advances by `body-line` (fable#283), and the slack and tails tests read the exact figures; its
  header says which rule the seeded branch leaves unseeded (fable#218).
- Tests that hold less than their names (astra#382, fable#130, #129, astra#415, #416, #378, fable#249,
  #131, #250, #132). The portability test rejects Linux and Windows home directories; the pasted-commands
  test reads a block's last line and counts each `hermes cron create` with its removal in the same chapter;
  a here-document opens only outside quotes, with its own case; the references test reads every Typst
  file under `book/`, only `chapter` openings are numbered, and a word past either end of the order names
  nothing; the cases the practice chapters name are the case directories; part pages print their number and name, no part opens
  twice and every card has a number; the contents links run in reading order; a repeated column head
  stands under 表 N（续）; the index prints its entries in sort order with subentries under their parents;
  the edition archive's gzip header carries no time and every entry is dated to the edition; the record
  tests run Git without the host's configuration (fable#146); the six `split_code` cases share one
  `code_page` helper (fable#145); an active Change's archive path is held file by file (fable#141); the exercise tests read a cutoff in Shanghai, a
  security once per row, a generator's files against what its queries read, and each named view file;
  printed addresses without a scheme are held like links. `tests/README.md` says what each module holds,
  including the modules it did not name, and drops a module-size ceiling no file declares.
- Module size. The new checks put `tests/test_publication.py` at 508 effective lines against ETHOS's
  ceiling of 500 (`repository_paradigm_code_size`). The printed-code checks, a concern of their own (what a
  reader pastes and the hook the tools chapter prints), move whole to `tests/test_printed_code.py`, which
  reads the same build; `test_publication.py` keeps 394.
- Vale rules (fable#116, #117, #219, #224, #227, #240, #120, and the rule findings in `slice-C.md`). The
  rules had grown lookarounds that each set aside the words holding a replaced form (可能碰到, 开头一段,
  训练一遍, 第一部分 and a hundred more), with a case of passing words for each. Over the 63 files the prose
  gate reads, those lookarounds set aside three words: 更强的模型 (six times), 大半年 (once) and 评审的人
  (twice); the rest guarded words the prose does not use. A rule now names only the decided form, and a word
  of the prose that holds one is listed under the rule's `exceptions`, with the token spanning it
  (`更?强的模型`, `大半年?`, `评?审的人`) because Vale passes a match only when it equals a listed word, as
  a probe of Vale 3.30.0 showed. Any other word that holds a decided form, such as 可能碰到, is found until
  it is listed. `tests/test_prose_gate.py` holds the list closed: each listed word must be spanned by its
  rule and used in the prose, and a probe that listed an unused 大半天 or an unspanned 交付 failed it. The
  substitution rule reports the longest key, so 拍板的人 and 拍板 stand as plain keys. The rules keep the
  Arabic chapter and part numbers, 到, 和, 与 and 及 in a written range, 两部, and the row-pointer forms
  after a space, joined by 与 and with 那 before the count, each with a case of its own (fable#227). The
  half-width rule's comment says what each token flags (carbon#23). The prose after a raw block other than
  a pack command was hidden from the gate (fable#98); the test now holds every fence line of the Typst
  sources to the three shapes the block skip covers, and a probe that added `#figure(```sh` failed it. The
  `chinese-prose` delta states the exceptions and the pointer token as the rules hold them, and the quoted
  question as the reader's check (fable#118).
- Positive contracts (the owner's rule of 2026-12-19, relayed by the openai-responses-proxy session). A
  check states the accepted set by equality, and a refusal is a contract of its own over what it refuses.
  The Vale exceptions above are the first case. The tests that held an absence now hold the whole result:
  the chapters a slack report lists, the Python settings of the reader's environment, a draft's edition
  inputs under an unsigned or lightweight tag, a released note as its draft with the release named, the
  parts with a title page as the numbered parts, the record's folder after a rename, the cutoff case's
  differences with S03 added (whose comment said the revision stays out though it is accepted, astra#394),
  and a relative part word only inside `#partrel`; an assertion that a foreign address is not the
  repository's, which held nothing, goes. Kept as they are, each a boundary with its reason: the refusal
  tests of the page report, the archive task, the record and the matchers (`*_is_refused`, a name that is
  not the archive); `test_removed_api_path_is_a_breaking_change`, which already names the one finding by
  its id, method and path beside an unchanged control, and is what the practice teaches; the private-path
  check, a privacy boundary over every portable input, now with a case for each host root; the single
  guard against an unfilled `@TOKEN@`; the README's inline-link rule; the half-width rule's lookarounds,
  which define a form the spec declares rather than set a word aside (`:(?!:)` and `(?<!:):` a colon pair,
  "A colon pair is not punctuation"; `(?<![\w#])` a pair after a Latin word or a Typst call, "A
  parenthesis pair the gate leaves to the reader"); and the specs' `SHALL NOT`
  statements, each a scope or authority boundary (a release is not acceptance, no internal disclosure, the
  supply writes no account fonts).
- Configuration (`slice-C.md`). The coverage comment keeps its account of `patch` (a verifier's probe
  showed a child started with `-I` is still measured, carbon#16), the report includes the folders
  without `__init__.py` (astra#137), and `show_missing` goes, since it shapes only a terminal report and
  the proof writes XML; `pytest.toml` keeps `pythonpath = ["../../.."]`, which pytest reads
  against the configuration file's folder (neon#19), and says so; Prettier skips the Mise lock files at
  `**/mise/locks/**` (fable#231), `CITATION.cff` but not `publication/citation.cff` (fable#156), and the
  workflow. `activation.toml` routes `.ethos/`, `VERSION`, `CHANGELOG.md` and `CITATION.cff` to
  `book-delivery` and runs `ethos status --json` as its package declares (carbon#4); `tests/test_skills.py`
  holds every declared path and glob to a file (fable#67).
- The verifiers' second reading. On 70f1b70 they found what the fix itself had broken or left: the edition
  archive's expected date read a field a draft lacks (fable#152), the part pages read the running head
  (astra#411), the index and the repeated table heads were held more tightly than the book prints them
  (astra#410, #403), two jobs in one block failed the cron check (astra#415), the closing, afterword and
  index counted as chapters (fable#150), the Windows home pattern matched only doubled backslashes
  (astra#382, fable#130), a relative path with `releases` in it was taken for a forge page (fable#142), a
  reference definition was not read as a citation (fable#257), and the runs that must succeed lost their
  stderr (fable#258). Each is fixed, and the archive task now refuses a PDF built with inputs other than
  this checkout's (astra#368). `tests/README.md` says that the changelog cites nothing under
  `build/evidence/`, how the archive test covers a module named at run time and its two minutes, and which
  template the import check reads (fable#131, #250, #153, astra#380); the split-code cases share one
  declaration (fable#145); the composition guide's two-row pointer drops a 两行 that the reference already
  prints (carbon#14).
- Diagrams. `ruler.typ` drew the task's arrow across the standard's (fable#209) and gave 比较 three muted
  lines (fable#210). The three parts stay on top in the text's order; 新做法 comes down from 真实任务 on the
  left, the baseline down the right, the standard straight down the middle, and the held-out questions
  come up into 比较 from below with their label, so no arrow crosses another and no two share a segment;
  比较 keeps two lines, and the held-out box's second line, which the label repeats, goes. The outer columns
  widen to 40 mm and the middle to 44 mm: 391 pt wide against the text block's 451.5 pt. `reconcile.typ`
  labels its two set-aside arrows 范围外、当时还没有 and 值为空, and its comment says that S04 passes both
  steps and is set aside for its empty value (fable#202); the column gap widens to 14 mm so that each
  label stands clear of the box. `work-loop.typ`'s comment says that the loop runs between the middle and
  the right column (fable#214). Each was rendered alone and read on the image.
- Specifications. The deltas restate the requirements whose text differed from the check or the manuscript,
  keeping every scenario name: `book-argument` (six layers in the Agent part; the editorial-acceptance
  stages for a changed text; run-based and reasoned claims; a grade's range and a tier read at the
  member's grade; the two grounds that responsibility stays with people), `chinese-prose` (the marks the
  style covers and the decided form where the book has one; the declared exceptions; a sense-dependent
  decision has no style rule; scope stated once and details in the back matter; the skill points to the
  writing chapter for the standard; the row-pointer token), `edition-identity` (no language claim in
  visible front matter; a draft's cover has no edition date and its metadata the commit's date; a draft
  names the version it leads to or follows; a compile with no inputs names no commit, fable#105, #106;
  the release reading's dated build; the tag carries a signature), `edition-delivery` (the procedure, not
  a check, puts the release tag on `main`, fable#236), and `source-verification` (verification job and
  publication job separately; the age admits an exact version; the Mise toolchain verbs).
- The commands review. 70f1b70 changes `tests/test_exercises.py`, the exercise check file whose test count
  the pack's reader note prints (`book-checks`), so `tests/test_acceptance.py` needs a commands review of a
  head with that file. After `layout-book-ruler-fixes` landed and this Change rebased on it, a reader who
  did not write the change reviewed the printed commands of 80193e7 and read its changed `book/` comment,
  both with no finding (the check prints `Ran 24 tests` and `OK` against 23 at the landed head); the two
  entries are recorded. Before the rebase, a reader read 79e1790: the printed check command is
  unchanged, the note's count goes from 23 to 24, and the reader's check, run in a copy of the pack with the
  host's Python, prints `Ran 24 tests` and `OK`; no finding. The entries go in through `record-review`, as
  agreed with `layout-book-ruler-fixes`, whose own entries stay as they are.

## Risks / Trade-offs

- A declared exception ties a rule to the prose: an edit that drops 大半年 fails `test_prose_gate.py` until
  the exception goes, and a new word that holds a decided form fails the gate until it is listed. Both
  failures name the word, and each is the decision the list exists to record. `layout-book-ruler-fixes`,
  which edits `book/`, is told of the three listed words.
- A word the rules once set aside by context now fails the gate if the prose takes it up; listing it is
  one line, and the list stays the words actually used.
- The fence-shape check holds the Typst sources to three shapes; a new call that wraps a raw block must
  either take one of them or widen the block skip in `vale.ini` with the test.

## Review

An unseen reader reviewed 79e1790 (`build/evidence/audit-medium-low-fixes/review-79e17903.md`, local).

1. High: the archive task's new inputs check stopped the archive test's newline case, which stages a file
   and so changes the inputs. The ticketed run of `test_practice_pack` failed the same way. The test now
   rewrites the build record with the inputs the staged tree gives before that case, restores it after, and
   holds the new refusal with a case of its own (a record naming other inputs is refused, naming "not as
   this checkout's edition").
2. Medium: the fence check read each line alone, so `#figure(` with a block closed by ` ```) ` passed
   while Vale skipped the prose after it. The test now pairs the fences in turn and holds each block to
   the two forms the skip covers; a probe of that case and of an unclosed fence fails it.
3. Low: a listed word was checked as a substring, so listing 大半 or 强的模型 passed. Each listed word must
   now be a whole match of its rule in the prose; a probe listing both fails. A word found only inside a
   skipped quotation still counts as used, which the test marks as a shortcut.
4. Low: the test ran every pattern through Python's `re`, which cannot read `\p{Han}`. It reads only the
   rules that list exceptions, and says so.
5. Low: the half-width comment named regexp2's ECMAScript mode; it now states the behaviour the cases
   show in Vale 3.30.0.
6. Low: the half-width lookarounds remained while task 3.2 said none did. They define forms the spec
   declares; the design's kept list names them, and the task speaks of word rules.
7. Low: `tests/README.md` named the printed commands under `test_publication.py`; it names
   `test_printed_code.py` and says all three modules use the one build.
8. Low: the diagnostics fixture's header is rewritten to say that the split-code rule is seeded as a thin
   split and not as a parted command.
9. Low: `record.py`'s `tables` held a refusal no input could reach, which goes; the module docstring names
   the `[[`-line rule and the UTC offset.
10. Low: the practice-chapter test now holds the cases the practice chapters name equal to the case
    directories, and the design says so; the `practice page` and `closing page` facts, which no check read,
    go from `tests/edition.py`.
11. Low: `show_missing` is now recorded above.
12. Low: a bare address after a Chinese character is now read (the lookbehind is ASCII), with a case; the
    module docstring names reference definitions; the active-Change case runs on a stand-in tree, so it no
    longer skips once the Change is archived; the title-page check holds the chapters opening on that page
    to none by equality.
13. Low: the `edition-identity` delta said a draft follows its version once tagged elsewhere, while the
    build names the version it follows whenever `v<VERSION>` exists, a lightweight tag at the head
    included; the delta now says so, and so do `book/metadata.typ`'s comment, which said "on another
    commit", and the comment above `edition_inputs` in `publication/justfile`, which said "tagged elsewhere".
    `layout-book-ruler-fixes`, which owned `book/`, had landed and left the comment to this Change.

## Migration

None.

## Authority

The owner's goal of 2026-12-16 to fix every confirmed point (O318), the instruction to continue with the
next item, and the owner's rule of 2026-12-19, relayed by the openai-responses-proxy session, that checks
state the accepted set positively and that each repository's own agent applies it there. This Change grants no publication, release or tag authority.
