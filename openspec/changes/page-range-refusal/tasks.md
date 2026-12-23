# Tasks: refuse a page outside the built PDF

Scope: `publication/diagnostics/page_reports.py` and the diagnostics tests. Evidence under
`build/evidence/page-range-refusal/` in the main checkout. Light gates are light work; the full proof runs as
the child of one host ticket.

## 1. Fix and test

- [x] 1.1 Make `Book.text_lines` refuse a page number outside `page_total()` and add a regression test that
      `ledger_rows` reports the refusal for a chapter mark beyond the PDF. Done when the test fails on the
      old code and passes with the fix.
- [x] 1.2 Run the diagnostics tests and the light gates, then commit through the driver; done when the
      gates pass on the committed head.

## 2. Proof and landing

- [x] 2.1 Run one independent review of the whole change and answer its findings; done when each finding is
      answered or declined with its reason.
- [ ] 2.2 Archive the Change, run the full proof on the archived head under one host ticket, land, close
      out, publish `dev` and retire the lane; done when the proof reports pass, `dev` is published and the
      lane is retired.
