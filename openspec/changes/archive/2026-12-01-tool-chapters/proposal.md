## Why

The expert committee that read edition 0.2.10 found the two parts on tools, about half the book, heavier than their
subject needs: third-party products are told in detail while what the hosts themselves provide (their own memory,
deny rules, price structure) is missing; chapter 17 gives conditions before conclusions; chapter 19 demonstrates its
method on a network port, not on data. Its suggestion 7 asks for exchange, not addition: the host's own first, the
missing pieces in, the trials and version details compressed. This Change does that for parts 3 and 4, together
with suggestion 9 for chapter 17 and the part of suggestion 12 that concerns chapter 19.

## What Changes

- In each layer the host's own means comes before what the team adds: chapter 12 (MCP services before mcporter, the
  host's skill directories before skills-manager, the chapter's own hook before RTK's), chapter 18 (the script that
  calls the host before Hermes), chapter 20 (the host's helpers before the board), chapter 21 (the comparison made
  with the host alone opens the section on the smallest ruler).
- New, each a short passage: the host's own memory (chapter 14), deny rules with seven probes behind them
  (chapter 13), three sentences on cost (price multiples with their date and the cache's lifetime in chapter 11, a
  local model's context against what a host needs in chapter 9), and two sentences in chapter 13 on who settles
  whether a dataset may go to a model on someone else's servers and on listing every party the content passes.
- Appendix C gains five rows for what the hosts offer and the chapters do not teach (reasoning effort, organization
  policy, plugins, cloud runs, image and PDF input).
- Third-party trials are told once, with one decisive line of output for each step; the details go to appendix D's
  rows. The skill-scanner demonstration keeps its two scans. Chapters 11, 12, 14 and 18 are written more concisely.
- Chapter 17 opens each passage on evidence with what the runs show; the groups of runs carry codes (甲 to 戊) and
  the conditions that appendix D holds leave the chapter.
- Chapter 19's hands-on is a data scenario that runs with DuckDB and no model: a query run from another directory
  opens a database that DuckDB has just created. Appendix A's row for the chapter names DuckDB.
- Chapters 11, 12, 14 and 17 to 21 each end with two or three lines on what holds when the tools change, as
  chapters 9 and 13 already did.
- The edition goes from 192 to 191 pages: chapters 12 and 19 give up a page each, appendix D takes one.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None.

## Impact

Files under `book/` (`back-matter.typ` and twelve chapter files of parts 3 and 4) and `CHANGELOG.md`. No layout,
test, diagram or practice-pack file changes. Every changed passage is read in a scratch copy by readers who did not
write it before the first commit; the commands review and the full proof run on the lane's final head. No release
follows from this Change.
