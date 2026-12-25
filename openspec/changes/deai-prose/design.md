## Context

See [proposal.md](proposal.md). The committee's report and evidence are at
`build/evidence/deai-20261225/report.md` (chair's report, `verify.md` for the verifier's corrections,
`README.md` for the index). Its first batch changes no body text: it writes the rules the rewrite
follows, so that later batches do not grow back into the same template. The previous prose rules
are `references/composition.md`, `human-voice.md` and `reading-brief.md`; the book's standard is
`book/parts/writing.typ` (「信、达、雅」), which this Change does not restate.

## Goals / Non-Goals

**Goals:**

- Replace the prescriptions that produce the template (fixed opening, paragraph carried by its first
  sentence, closing on the point) with rules that vary by chapter and keep what is concrete.
- Give writers and readers one voice standard taken from the book's own best passages.
- Bind the package digest to the changed files.

**Non-Goals:**

- Editing any chapter in this Change. The pilot (`invariants`, `context`, `leading`) follows in the
  next Change.
- A gate or a hard threshold: the committee recommended metrics as alarms only, never a gate.
- Renaming terms, merging chapters, moving 「上手」 or narrowing the type area.

## Decisions

- **The chapter varies by function; no two consecutive chapters open or close the same way.** Four
  opening kinds (a concrete document, a failure, a quoted line, a table of numbers, or a judgment it
  earns) and four closing kinds (an action, a record, a run's output, a person's situation, or a
  question left open) rotate; no more than a third of the chapters open on a question or close on a
  restatement or maxim; every chapter has at least one turn (a counterexample, a failure, something
  that does not fit); a chapter never opens by announcing what it will do.
- **A paragraph does not stamp a judgment.** It opens with what the reader needs (a fact, an action, a
  document, a question); the judgment comes when the paragraph has earned it; it stops on the fact.
- **One main assertion to a sentence; a colon and semicolons are for a list the reader must hold
  side by side.** Split a chain into sentences of subject and verb; average about 35 characters.
  Pronouns and condition markers stay plain.
- **A rewrite leaves the fact pillars where they are.** Numbers, commands and parameters, quoted
  words, limits, who answers for what, chapter and table references: compare them as a set before and
  after. A rewrite adds no fact, figure, example or quotation.
- **The voice standard is the book's own best passages.** The opening section of `composition.md`,
  "The voice this book sounds like at its best", draws its rules from pages the committee named
  (p23–24, p58, p85, p106, p123, p135–136, p148, p162, p186) and says a rule that marks one of them
  as poor is wrong. The skills gate caps a package at six files, so the voice standard is a section
  of `composition.md` rather than a seventh file; the first draft as a separate file was refused by
  the gate (`skill_portfolio_package_overloaded:book-chinese-prose:7`).
- **The digest.** `package.toml` covers every file the package includes; `expected_digest` is the
  digest the skills gate reports for the changed files.

## Risks / Trade-offs

- [A rule misfires on a good passage] → `voice.md` names the calibration passages; the pilot is where
  the rules prove themselves, and a rule that marks one of them as poor is corrected.
- [A later writer ignores the rules] → the Skill's step 1 reads them and `composition.md` states them
  at the point of use; the Vale gate still holds the decidable forms.

## Review

Pending.
