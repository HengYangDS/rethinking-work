## Context

`build/evidence/full-audit-20261217/ocr-summary.md` merges the whole-repository review of 2026-12-17; the
23 findings left outside the manuscript form the residual points this Change takes. Each was probed in
the lane before this Change was written; a point that asked for a test to exercise a rule was probed by
breaking the rule or its declaration and watching whether a test failed.

## Goals / Non-Goals

The goal is that every check exercises what its declaration states, the specs state what the checks hold,
the configuration is run and its claims are true, and every residual finding has an answer at its owner.
Not in scope: the manuscript (`book/`, `exercises/`), `publication/layout/`, the specs
`layout-book-ruler-fixes` reserves (`layout`, `reader-exercises`, `manuscript-structure`,
`editorial-acceptance`), the `publication/notes/` reader notes, and any publication, release or tag
authority.

## Decisions

- Diagnostics fixture (fable#211, #212). A probe changed each declaration in `layout/style.typ` and read
  `check`. `open-most = 0.8em` empties `opened` where the baseline reports `(1, '甲甲乙乙')`;
  `body-size = 8pt` with the fixture rebuilt still reports `opened`, because the rule filters body words
  by the declared size, so a filter with a constant 10pt would drop them; emptying `opening-marks` drops
  the seeded `alone` entry `(2, '中。')`. The fixture therefore gives the reports a page that exercises
  the opening-mark filter and a layout in which both page queries decide a ledger row. `part-page` and a
  new `colophon(body)` each break the page and place `<part-opening>` or `<colophon>`; the fixture book
  puts a part page between chapter two and chapter three and ends with a colophon. The clean ledger has
  five pages (chapter one 1-1, chapter two 2-2, chapter three 4-4, page 3 outside every chapter); with
  `query(<colophon>)` removed chapter three ends on page 5, and with `query(<part-opening>)` removed
  chapter two ends on page 3, each failing the ledger tests. A seeded page after the last seeded page
  holds a paragraph that opens with `“` and breaks the line before `中。`, so the seeded build reports
  `alone` on pages 2 and 11 and emptying `opening-marks` drops page 11. The helper `compile_fixture` gains a root, and three new tests rebuild a
  copied fixture with `open-most = 0.8em`, `opening-marks = ""` or `body-size = 8pt` to show the report
  reads each from the layout; of them only the `opening-marks` case fails on the fixture as it was. The
  test strings follow the new pages: total pages 5, row 3 `4 4 1 2`, thin 5, split
  7, short 9, the baseline row that differs in pages and lines (`p. 4-4`), the slack range `within 1-5`
  with an out-of-range row `3\t第三章 丙\t4\t6\t3\t2`, and the missing-chapter line `ch#3\tp.4-4`.
- PDF tools (fable#137, astra#374). The test wrote a failing `pdfinfo` stub into the shadow PATH and
  never ran it. It now runs `just --justfile publication/justfile pdf-tool pdfinfo <pdf>` in the same
  environment and requires status 0 and a `Pages: 1` line; the docstring names both tools.
- Edition-delivery spec and front-door check (fable#112, #115, #111, #113, #114, astra#385, #386):
  - `Independent publication build` leaves under REMOVED Requirements and returns under ADDED
    Requirements as `Independent publication build from declared inputs` with its statement and two
    scenarios word for word: a MODIFIED block cannot drop a scenario, and the practice-archive scenario
    belongs to "One versioned edition archive", which gains it as "An edition archive is read outside
    the source checkout" with "every other file matches the folder's SHA-256 list", since the list
    cannot list itself.
  - `The front page repeats what the edition declares` says "print or link no release or issue page of
    another address" (the check reads the section's addresses and requires each to start with the
    declared home), and accepts the archive's file name "either as the build produces it or with the
    version written as `<版本号>`" (`names_archive` accepts both).
  - `Edition facts declared once`'s declared-name scenario now says what follows without another edit
    (printed commands, the book's prose, both reader notes, the archive's layout and its check) and that
    the front page's first section is changed with it and its check fails until it is.
  - The errata requirement is renamed `An error report carries the edition's version, page and text`;
    it requires all four fields the form already requires (`version`, `page`, `printed`, `correction`)
    and states that the form is the issue page's only route. `.github/ISSUE_TEMPLATE/config.yml` sets
    `blank_issues_enabled: false`; the errata test loops over the four fields and a new test requires
    the configuration and its false value and the template folder to hold no template beside the form,
    naming the configuration or the folder. `tests/README.md` and the test's docstring say so.
  - `The changelog states product changes and cites what a clone holds` keeps its statement, and its
    scenarios name the forms the check reads: an inline code span or an inline link target, a path
    anywhere in it with an optional leading `./` and, in a link, an optional forge address read from its
    `/blob/<ref>/` or `/tree/<ref>/` onward. `unresolved_citations` finds an optional `./` and a path
    from `openspec/changes/` or `build/evidence/` up to a space, backtick, `)` or `]` anywhere inside each
    inline code span and each inline link target, so a forge address is read from the path itself and no
    prefix is stripped; it then drops a `#` fragment or `?` query and sentence punctuation, ASCII or
    Chinese, from its end. A probe over `CHANGELOG.md` with this reader found 29 paths in code spans, all
    archive paths, none in a link and none mid-span; `build/evidence/` without a file inside a code span
    is not a path. New cases cover a path after text in a code span, a link target, a forge address with
    a fragment, and sentence punctuation.
- Supply (fable#154). `ci-supply` downloads each face archive to `build/runtime/tool-cache/<name>/`,
  which nothing reads as a cache and nothing deletes. The three `ci-*.sha256` manifests now name
  `build/runtime/work/ci-supply/<name>/<file>.zip`; the task creates the download's folder before
  fetching and removes the work folder at its end as it already did. Nothing else names those cache
  paths.
- Prettier (fable#156). `.config/checks/prettier/prettier.toml` gains an override mapping `*.cff` to the
  `yaml` parser; a probe with the override formatted both `CITATION.cff` files and refused a broken one.
- Ruff (fable#261, #161, #262). Nothing ran Ruff and `target-version` was a third copy of the Python
  line. The lane declares `ruff` at 0.17.7 (the newest release Mise admits under its
  24-hour age, locked from its aqua backend), locks it with `mise lock`, and adds a `lint` recipe running `ruff check` and
  `ruff format --check` with `.config/checks/ruff/ruff.toml`; `check` runs it after `prose-check`.
  `[lint.isort]` declares `publication` first-party and `edition` third-party, so the policy passes from
  the repository root and from `tests/` alike (a probe showed `I001` on `tests/test_layout.py` from
  `tests/` and none with the section). `tests/test_standard_library.py` holds `target-version` to the
  Python line in `.config/mise/config.toml` and `requires-python` in `pyproject.toml`, and
  `docs/how-the-repository-is-built.md` names it beside `requires-python`. The comments in `ruff.toml`
  say where the policy runs. If locking Ruff fails or changes another pin, the tool is left out and the
  comments state that no task runs Ruff.
- Vale (fable#229, #297, #230). The practice-reference token adds 教 to the lookbehind, lets `一下` and
  `一点` begin another word (`下方`, `下面`, `点明`, `点出`), and excludes counts before number and
  measure words (multi-character numbers, `分`, `小`, `整`, `题`, `组`, `种`, `项`, `步`, `条`, `样`,
  `呢`, `页`, `本`, `节`, `趟`, `篇`, `句`, `支`, `首` and the existing list) while allowing the word
  forms (`遍历`, `手动`, `轮流`, `套用`). Its cases add the inputs for each exclusion and the lookbehind
  words (`训练一遍`, `演练一次`, `像教练一样`), a lookbehind-only case (`教练一般先示范`, `再练一上午`),
  a counts-only case that holds a bare count for every measure word and digit (`练一个动作`,
  `练一遍就熟`, `练一页字`, …), and the forms a word can begin beside a reference (`练一下文`,
  `练一下表`, `练一下图`, `练一下一步`, `练一点出的说明`). A probe deleting each character of the
  token in a copy fails `vale test` for every character this Change added; the 回 word-start list it
  inherited is unchanged. `vale test` output fixes the column numbers; `prose-check` confirms the book
  has no new finding. Where `练一下` is the verb and the next word begins 方面文表图一, the token reads a
  reference; a regex cannot tell the two apart, and the sentence is reworded.
- Diagrams (fable#199, #280, #203, #204). `collaboration.typ`'s comment says three paragraphs (the
  chapter states them across three). `context.typ` draws the middle source with `e(<t>, <c>)`, so the
  route has one vertex at `(1, 2)` and the default arrow instead of a repeated vertex and a zero-length
  segment. `helpers.typ` gives the main session, report and verification boxes one named length
  `m = 40mm`, starts the hand-off edge at the node `<m>`, and comments that the three helper boxes share
  `w = 28mm` on purpose because they are one kind of box in one row.
- `CHANGELOG.md` records the change under Unreleased, in the same entry shape as the archived Changes.

## Risks / Trade-offs

The diagnostics fixture's pages change, so every test that reads a page number or a count changes with
it; the probes above fixed the numbers. Requiring `blank_issues_enabled: false` makes the errata form the
only route for an issue, which is the requirement's intent. Adding Ruff to the locked tools makes every
`check` run depend on its installation in CI; the lock makes that reproducible, and the fallback leaves
the policy documented rather than run.

## Review

A reader that had not seen the Change reviewed head 58bdcb43 in an isolated worktree (its report is kept
at `build/evidence/audit-residual-fixes/review-58bdcb43.md`). Each finding is answered here or in the
commit that follows it.

1. Practice-reference lookaheads. The inner exceptions are the original finding's treatment (fable#297)
   of words that begin 下方, 下面, 点明 and 点出: they let `练一下方的表` and `练一点明了对象和目的` be
   found again. A sentence where `练一下` is the verb and the next word begins 方面文表图一
   (`先练一下面试的应答`) is therefore read as a reference; a regex cannot tell the two apart, and the
   sentence is reworded like any other flagged one. The measure-word class is a list and cannot be
   complete: the units the review named (页, 本, 节, 趟, 篇, 句) and 支, 首 are added with a case each.
   The cases now also hold `再练一上午` for 再 (`再练一支曲子` no longer needs the lookbehind once 支 is
   excluded), a bare count for every measure word and digit in the class, positive `练六` to `练九`
   references, and the 下文, 下表, 下图, 下一步 and 点出 forms. A probe deleting each character of the
   token from a copy fails `vale test` for every character this Change added.
2. Spec scenario. `Edition facts declared once`'s scenario no longer says the front page changes with
   every declared value: the front page's first section is written by hand and repeats only the names it
   prints, so the front-door check fails when one of those changes until the section is edited.
3. Design sentences. The three layout declarations are read by three new tests, not by
   `test_every_length_is_read_from_the_layout`; the citation reader matches a path anywhere in a scope
   and strips nothing from the front; the path probe was rerun with the final reader (29 paths).
4. Template folder. The test requires the issue-template folder to hold only `config.yml` and
   `errata.yml`; another template fails it, naming the folder, and the spec states it.
5. Vale cases. Covered by 1: the bare counts and positive references make every added character fail
   `vale test` when it is removed.
6. Task 1.2 condition. Reworded: only the `opening-marks` case fails on the old fixture; the `open-most`
   and `body-size` cases confirm their declarations are read from a copied layout, which the old fixture
   already allowed.
7. READMEs. `tests/README.md` names the five copied-fixture and changed-declaration cases and the
   template folder; `publication/README.md` names the lint step in `check`.
8. Spec wording. The unpacking scenario says "every other file matches the folder's SHA-256 list".
9. Changelog and proposal. They say the seeded paragraph's second line, `中。`, stands alone under a line
   that opens with `“`, which is the form that exercises `opening-marks`.
10. `unresolved_citations` drops a `#` fragment or `?` query and Chinese sentence punctuation as well as
    ASCII before it reports a path.

## Migration

None.

## Authority

The owner's goal of 2026-12-16 to fix every confirmed point (O318) and of 2026-12-17 to start the next
item of the retrospective's plan. This Change grants no publication, release or tag authority.
