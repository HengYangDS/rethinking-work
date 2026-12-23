## Context

`publication/diagnostics/page_reports.py` holds `Book`, one edition as a report reads it. `page_total()`
already refuses a PDF whose page boxes and text disagree. `text_lines(number)` then slices
`self.text()[number - 1]` with a page number from the manuscript facts (`chapter pages`, `own pages`)
in `ledger_rows`, so a PDF built from a different manuscript raises `IndexError` instead of the
refusal `page_diagnostics.py` renders for every other problem.

## Goals / Non-Goals

**Goals:**

- A page number outside the PDF in `Book.text_lines` becomes one refusal problem, with the same JSON
  shape and exit status 2 as the existing refusals.

**Non-Goals:**

- Changing how valid reports are computed, or validating manuscript facts beyond what reports index.
- Changing other reports that already validate their page ranges (`report_slack`, `report_tails`).

## Decisions

- Check the page number in `text_lines` against `page_total()`, the one owner of the PDF's page count,
  rather than at each caller; `ledger_rows` and any future reader of page text inherit the refusal.
- The problem names the PDF, its page count and the requested page; its fix tells the reader to
  rebuild the PDF from the same manuscript.

## Risks / Trade-offs

- [A caller passes a page before calling `page_total()`] → `page_total()` only reads cached text and
  pages and has no side effect; each report already calls it before reporting.

## Review

An independent ocr review of the range `0b611613..815436d9` reviewed 2 files and reported 0 comments
(`build/evidence/page-range-refusal/ocr-review.json`).

The new regression test `test_a_chapter_mark_beyond_the_pdf_is_a_refusal` failed on the old code with
`IndexError` and passes with the fix.
