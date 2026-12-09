## Context

See [proposal.md](proposal.md). ETHOS reads an entry's opening as what follows a leading level-one title and ends it
at the first section heading; a file with no other heading ends it at the first block's bound, which for a paragraph
is the paragraph's end (`ethos/repository/paradigm/gap.py`, `document_opening` and `_opening_end`). It reports
`agents-entry` unless that opening contains the paradigm's declared paragraph as the same sequence of words
(`documents.py`, `_agents_entry_gaps`). `AGENTS.md` holds one level-one title and no other heading, so its opening is
its first paragraph, and the declared paragraph has to be that paragraph.

## Goals / Non-Goals

**Goals:**

- Clear the one required gap of the 0.2.0-beta.14 paradigm audit without changing what the file tells a reader.

**Non-Goals:**

- Rewriting the repository's own paragraphs or its heading.
- Touching `README.md`, `CONTRIBUTING.md` or any other entry document; the audit requires the paragraph in
  `AGENTS.md` only.
- Answering the paradigm's other reporting-only obligations; they report nothing on this repository.

## Decisions

- Copy the declared paragraph verbatim, wrapped to this repository's line width, and let it replace the paragraph
  that opens the file. Its sentences cover what that paragraph said: the installed product, `ethos status`, the
  guidance it reports, and who owns accepted intent. The declared wording names the invocation `ethos status --json`
  without `--root .` and the guidance under `governance_context.agent_guidance.path`; its last sentence carries the
  write-admission rule and the statement that this file grants no mutation authority.
- Keep the three paragraphs below it as they are: where to start reading, where each kind of content belongs, and how
  the publication is checked. They are the repository's own and the paradigm leaves them to it.

## Risks / Trade-offs

- [A heading inserted above the paragraph] → The paragraph stops being the first block, so the opening no longer
  holds it and the audit reports the gap again; the paragraph stays the file's first paragraph, and a section may
  begin below it.
- [The declared text changes in a later release] → The audit reports the gap again and the paragraph is updated in a
  Change of its own, as this one does.

## Migration Plan

Replace the opening paragraph, run the light gates, run the audit again on the committed head, prove, land and
publish `dev`. Rollback is the inverse edit in a new Change.
