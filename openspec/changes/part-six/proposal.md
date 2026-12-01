## Why

The expert committee that read edition 0.2.10 found part 6 too thin for the book's last word on people (one chapter,
three pages), missed one basic of quantitative data work in chapter 5 (the research universe has a point in time,
like every value), found counts kept under members' names in chapter 27 without a rule for their use, and found
the book silent on where it comes from: three ideas with public sources are not cited, the tools of appendix C have
no publisher and no address, and the PDF does not say which edition it is, where editions are published, where
errors are reported or under which licence it stands. This Change answers suggestion 12 and the first two items of
suggestion 10.

## What Changes

- Chapter 5 gains a paragraph: the research universe has a point in time, and a list taken from today leaves out
  the securities that were delisted on the way (survivorship bias).
- Chapter 27 says what the counts under each member's name are for: they describe the environment and improve it;
  they do not appraise people.
- Chapter 31 gains four passages inside the half page its last page had free: a sentence that links the part to the
  one before; who gives the time that the step kept for oneself costs, where it is counted, and who decides whether
  newcomers are still taken on; a scenario in which the three things that stay with a person fall on one person;
  the senior member's path.
- Appendix D cites three more public sources: Goldratt and Cox for chapter 2's bottleneck, Naur for chapter 3's
  model in the mind, Willison for chapter 13's three conditions. Each of the three chapters points to its entry;
  chapter 13's paragraph gives up one clause so that the pointer costs no page.
- Appendix C gains a table of each tool's publisher or maintainer and its home page, with a sentence that says on
  which day and from which records the two were read.
- The last page of the contents carries an edition note: the edition, where editions are published, where their
  changes are recorded, where errors are reported, the licence, and where the third-party licences are listed.
- On the head of Change `tool-chapters` the edition goes from 191 to 192 pages; the page is appendix C's table.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None.

## Impact

Files under `book/` (`front-matter.typ`, `metadata.typ`, `back-matter.typ`, `parts/knowing.typ`, `parts/shared.typ`,
`parts/growth.typ`, `parts/invariants.typ`, `parts/boundaries.typ`,
`parts/change.typ`) and `CHANGELOG.md`. No layout, test, diagram or practice-pack file changes. Every changed
passage is read in a scratch copy by readers who did not write it before the first commit; the commands review and
the full proof run on the lane's final head. No release follows from this Change.
