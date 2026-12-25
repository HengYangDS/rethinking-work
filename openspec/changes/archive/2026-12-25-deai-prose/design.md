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
- An automated gate or a machine-checked threshold: the committee recommended metrics as alarms only, never
  a gate. The ratios in the Skill guide the rewrite review; no script checks them.
- Renaming terms, merging chapters, moving 「上手」 or narrowing the type area.

## Decisions

- **The chapter varies by function; no two consecutive chapters open or close the same way.** Five
  opening kinds (a concrete document, a failure, a quoted line, a table of numbers, or a judgment it
  earns) and five closing kinds (an action, a record, a run's output, a person's situation, or a
  question left open) rotate; where a chapter states a principle or method, the lead line
  poses the question the chapter answers, phrased differently from chapter to chapter, and at most a third of
  those lead lines end on a question mark;
  no more than a third of the chapters close on a restatement or a maxim; a scenario precedes each
  principle; every chapter has at least one turn (a counterexample, a failure, something that does
  not fit); a chapter never opens by announcing what it will do.
- **A paragraph does not stamp a judgment by default.** It opens with what the reader needs (a fact,
  an action, a document, a question); the judgment comes when the paragraph has earned it; it stops
  on the fact. A short judgment that only labels what the paragraph says is rewritten; where it is
  the point the paragraph then earns (p162, p135), it stands.
- **One main assertion to a sentence; a colon and semicolons are for a list the reader must hold
  side by side.** Split a chain into sentences of subject and verb; average about 35 characters.
  Pronouns and condition markers stay plain.
- **A rewrite leaves the fact pillars where they are.** Numbers, commands and parameters, quoted
  words, limits, who answers for what, chapter and table references: check each claim with its
  subject, value, unit, conditions and owner before and after, keeping its row and column. A rewrite
  adds no fact, figure, example or quotation.
- **The voice standard is the book's own best passages.** The opening section of `composition.md`,
  "The voice this book sounds like at its best", draws its rules from pages the committee named
  (p23–24, p58, p85, p106, p123, p135, p148, p162) and says a rule that marks one of them as poor is
  wrong; the committee also named p136 and p186, which the section does not quote. The skills gate caps a package at six files, so the voice standard is a section
  of `composition.md` rather than a seventh file; the first draft as a separate file was refused by
  the gate (`skill_portfolio_package_overloaded:book-chinese-prose:7`).
- **The digest.** `package.toml` covers every file the package includes; `expected_digest` is the
  digest the skills gate reports for the changed files.

## Risks / Trade-offs

- [A rule misfires on a good passage] → the opening section of `composition.md` names the calibration
  passages; the pilot is where the rules prove themselves, and a rule that marks one of them as poor
  is corrected.
- [A later writer ignores the rules] → the Skill's step 1 reads them and `composition.md` states them
  at the point of use; the Vale gate still holds the decidable forms.

## Review

One independent review (ocr, ucloud-gpt gpt-6.3-astra) read `9ce5b5d..1b1234dd` on 2026-12-25
(`build/evidence/deai-prose/ocr-review-1.json`): status complete, no file failed, ten comments (one
high, five medium, four low). All ten were checked against the repository and fixed in the edit that
follows.

- **High — spec conflict.** `openspec/specs/chinese-prose/spec.md`, "A chapter introduces a
  principle", requires a scenario before the principle and a lead line that poses the chapter's
  question; the chapter rule dropped both and capped question openings. Fixed: the rule now keeps
  the lead line and the scenario, tells the lead line apart from the body opening, and caps only the
  lead lines that end on a question mark. No spec delta is needed.
- **Medium — two citations.** 「复制很方便。」 (p162) opens its paragraph and 「先是地址，后是身份。」
  (p123) closes a sentence, so neither showed a judgment after evidence. Fixed: p135 and p23–24
  carry that point; p123 and p162 are described as they stand.
- **Medium — an added hour.** `human-voice.md` §5 required an hour the source does not record
  (p148). Fixed: time and place are named where the source records them; no added hour.
- **Medium — a mandatory rewrite.** The paragraph rewrite conflicted with the later permission and
  with p162 and p135. Fixed: a short judgment is rewritten when it only labels; it stands where it
  is the point the paragraph earns.
- **Medium — set membership.** Swapping owners keeps every value, so a set proves nothing about
  fidelity. Fixed: each claim is checked with its subject, value, unit, conditions and owner, with
  its row and column kept.
- **Medium — the sixty-character limit.** Verbatim quotations such as the prompt at context p184
  must not be split. Fixed: the count is for editable Chinese prose; quotations, commands, output
  and Typst markup keep their exact form.
- **Low — changelog.** It named `references/voice.md` and the archive path. Fixed: the section and
  `openspec/changes/deai-prose/`.
- **Low — design.** It pointed to the discarded seventh file; its kinds were counted as four for
  lists of five; its page list included p136 and p186. Fixed: the section, five and five, and the
  pages the section quotes.

A confirming review of `1b1234d..34a78c1a` (same reviewer, `ocr-review-2.json`) returned three more
comments (two medium, one low), all fixed:

- **Low — threshold.** The non-goal named hard thresholds while the Skill sets one-third ratios.
  Fixed: the non-goal is an automated gate; the ratios guide the rewrite review and no script
  checks them.
- **Medium — which chapters.** The spec requires a lead line when a chapter states a principle or
  method, and the afterword's lead is empty (`book/parts/closing.typ:25`). Fixed: the lead-line
  rule is scoped to chapters that state a principle or method; the chapters that only list
  exercises and the afterword are not held to it.
- **Medium — repeated conditions.** Keeping every repeated occurrence prevented consolidating a
  condition the spec says is stated once (`openspec/specs/chinese-prose/spec.md`, "A case has a
  limited scope"). Fixed: each distinct claim and its row and column are kept; a condition stated
  twice may be consolidated where it still applies to the same results.

A third review of `34a78c1a..f4bfd6a4` (same reviewer, `ocr-review-3.json`) returned one medium
comment: exempting a chapter without a lead line let an editor omit the lead. Fixed: the exemption
names chapters by content, the ones that only list exercises and the afterword.
