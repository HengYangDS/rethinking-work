# Refuse a page outside the built PDF in the page reports

## Why

`publication/diagnostics/page_reports.py` reads page text by the page numbers the manuscript's facts
report. `ledger_rows` calls `Book.text_lines(first)` with the chapter marks evaluated from the
manuscript, and `Book.text_lines` indexes `self.text()[number - 1]` without checking that the page
exists in the PDF. When the PDF was built from another manuscript and holds fewer pages than the
facts report, `ledger --json` and `all --json` raise `IndexError` and print a traceback instead of
the JSON refusal every other problem is reported as.

## What Changes

- `Book.text_lines(number)` refuses a page number outside the PDF with one problem (title, evidence,
  impact, fix), which `page_diagnostics.py` renders as its existing JSON refusal.
- A regression test covers a chapter mark beyond the PDF reaching `ledger_rows`.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None: a valid ledger, slack or tails report is unchanged; `.openspec.yaml` sets `skip_specs: true`.

## Impact

`publication/diagnostics/page_reports.py` and the diagnostics tests. No change to valid reports or to
the book.
