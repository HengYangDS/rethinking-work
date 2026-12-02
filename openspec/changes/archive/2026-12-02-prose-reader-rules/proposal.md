## Why

The readers of Change `tool-chapters` settled three points whose reasons reach beyond the passages they were
reading: how a chapter points to a row of an appendix's table, how a tool chapter's closing names what changes and
what stays, and how a printed block says that it shows part of an output. The acceptance procedure asks that a
reason which holds beyond its passage becomes a rule. Until it does, the next editor meets the same three questions
without their answers, and the readers settle them again.

## What Changes

- The repository Skill `book-chinese-prose` gains the three rules in `references/composition.md`, each in the
  readers' agreed form, and its package digest is renewed.
- The first rule is decidable in one of its forms, so the book's Vale style gains `appendix-row-pointers`, with its source, date and cases: a reference call followed by a quoted row name and a count of rows (一行 to 五行, or 几行) without 「表中」 fails the `book-prose` gate; the forms the style cannot see stay the Skill's editing rule.
- The first two rules find no fault in the landed text: all 10 row pointers carry 「表中」 and the gate raises no alert; the closings that have the agreed shape have it. The third, as its readers answered it, changes eight notes in six chapters (`run.typ`, `diagnose.typ`, `context.typ`, `shared.typ`, `evaluate.typ`, `orchestrate.typ`), and `evaluate.typ`'s sentence on `--repeat 2` becomes an option the printed command does not use.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `chinese-prose`: one requirement is added, on a pointer to a row of an appendix's table.

## Impact

`.agents/skills/book-chinese-prose/references/composition.md` and `package.toml` (the digest),
`.config/checks/vale/styles/book/appendix-row-pointers.yml`, `openspec/specs/chinese-prose/spec.md` at the archive,
`CHANGELOG.md`, and six chapter files under `book/parts/` (eight notes). The book edit is measured with the layout
test and reviewed and recorded in `publication/acceptance/reviews.toml`; the scratch build keeps 195 pages. The Change adds a check, so one independent review of its whole change precedes its
archive.
