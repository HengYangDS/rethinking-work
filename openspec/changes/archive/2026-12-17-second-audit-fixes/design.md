## Context

The audit's report is local evidence (`build/evidence/full-audit-20261217/audit-d2fbc9a.md`). Each point was checked
before this Change: the Vale split with a probe file under the current and the corrected configuration; the week
range in the 1.0.1 release PDF's text; the lead-in with a probe that counts `<lead-in>` marks (1 of 2 before, 2 of 2
after); the word rules with Vale 3.30.0 on correct and wrong sentences; the figure widths by measuring each
`diagrams/*.typ` body against `text-width`.

## Goals / Non-Goals

The goal is that the checks hold what the layout and the style declare, and that the one figure past the margins fits.
Not in scope: the book's text, the exercises, the five lines with a `<label>` that Vale still reads as HTML (the audit
could not say why, and none holds a decided word today), and the ruler's memory use on a query that prints millions of
rows, which a reader's own query would have to be written to do.

## Decisions

- The comma is written `\x2C`, as Vale's split leaves no other way to keep it inside one pattern; the case that
  proves it reads a 样本 box with two paragraphs, which fails under the old configuration and passes under the new.
- `第\s*[0-9]+(～[0-9]+)?( [年月日周])?` boxes the unit with the number. 周 is added only here, where 第 precedes it:
  a bare "3 周" is not a date and the date rule above keeps its units.
- The week rule alone made the book 201 pages against its ceiling of 200 (builds of each change alone on 2026-12-17:
  the lead-in rule and the figure changed no page). In the reading-paths table's narrow third column, 第 2～3 周 no
  longer split, so the 团队共读 cell took a fourth line holding one character, and the next table's continuation moved
  to a new page. Fifteen column widths were built on 2026-12-17. With 周次 at 0.4 or 0.45 the cell 四周（共读）
  breaks before 读; with 周次 at 0.5 and the width taken from the third column, that cell holds 四 alone and the
  book has 201 pages; with the first column under 0.74, 一个人自读 breaks before 读; with the fourth column at 1.5 or
  less, its cells take a line more and the book has 201 pages. 0.74 / 0.5 / 2.2 / 1.56 keeps 200 pages, holds each of
  those words on one line, and leaves no line of one character and none that begins with a closing mark.
- The reader of b9aa0b4 found the 周次 cell 「四周（共读）」 set as 四周 / （共 / 读）, as in 1.0.1, which the
  single-character check missed: the line （共 begins with an opening mark, whose blank half hangs 4.75 pt past the
  column's edge, while the check asked the line above to start within 1 pt. The check now allows a line that begins
  with an opening mark to start up to half the body size further out; the marks are read from the layout's
  `opening-marks`.
- `introduces` removes `sym.wj` before `trim`: the word joiner belongs to the quote run's layout, not to its text.
- The word rules exclude the compounds by lookbehind (Vale reads each `swap` key as a pattern): `(?<!可)能碰`,
  `(?<!承)担着`, `(?<![开里前外])头一`. The practice rule counts to 九 and passes 练一下, the verb, by a lookahead
  on 一 alone, so that 练二下方 is still a reference; the appendix rule takes any capital, with or without the space.
- The figure's column gap goes from 10 mm to 6 mm rather than narrowing a box: the third box holds the longest detail
  line, and the gap carries only a two-headed arrow.
- The width test measures each diagram alone in a probe file evaluated without the book, so it adds no layout; the
  existing `figures` fact is evaluated in the laid-out book, where `measure` is not available outside a context.
- The release hash case joins the edition archive test, whose fixture already has a tagged scratch repository and a
  stand-in PDF; with the comparison inverted, the case fails (checked on 2026-12-17).
- `pdf_tools()` is called once before the thread pool, rather than adding a lock: the cache then holds the answer for
  every thread. A failure there is set aside, so that it is raised again by each read, in the checks that read the
  PDF, as before; the checks that read only Typst's facts still run.
- The review's point on the changelog's archive path is declined: ETHOS names an archive by its commit's UTC date,
  which is 2026-12-16 until 08:00 in Beijing; the date is read again before the archive.

## Risks / Trade-offs

Narrower prose rules could miss a replaced word set inside one of the excluded compounds on purpose; the excluded
compounds are ordinary words, and the rules still catch each word alone (cases in each rule).

## Migration

None.

## Authority

The owner's words of 2026-12-16 to fix every point the reviews and audits confirm until a fresh audit finds none
(O318); this Change grants no publication, release or tag authority.
