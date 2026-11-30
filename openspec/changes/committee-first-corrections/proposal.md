## Why

An expert committee read the released edition 0.2.10 and scored it 81.33 of 100. Its two most agreed findings are
places a reader would copy or act on: three samples that do not do what the book says of them (the unattended task of
chapter 18, the handling of a secret in chapter 13, the condition under which `AGENTS.md` is read), and the opening
case, whose conclusion and whose check are stated more absolutely than the book's own rule of stating the use first.
The committee also listed sentence-level faults. These are corrected first, before any structural work.

## What Changes

- Chapter 18's unattended task: the script runs a fixed, reviewed query itself and the agent only reads the result
  (`--tools Read`, no allowlist); the script checks a trading calendar before anything else; the prose says why the
  query is not delegated, what a prefix rule and a bare `Read` on an allowlist admit, and that the sample is not the
  way a production schedule is run (`run.typ`). The places that restate the old setting follow it (`boundaries.typ`,
  `orchestrate.typ`, `practice-agent.typ`), and appendix D records the runs.
- Chapter 13: the vault's session key stays outside the agent; a wrapper script fetches the one secret and hands it to
  the one command (`boundaries.typ`).
- Chapter 11 and appendix C: the condition under which Claude Code reads `AGENTS.md` (`context.typ`,
  `back-matter.typ`).
- The opening case: its conclusion becomes a conditional and the check it leaves asks the note to say which standard
  and whose record the history follows, the user choosing by use (`work.typ`).
- Sentence-level corrections from the committee's list that do not sit in a passage a later Change rewrites, the two
  sentences that stated an explanation as fact, the time-zone notes, and three small gaps (the null row of the fourth
  exercise's wrong query, the role table's duty to tell the user, the samples' "see attachment").
- No requirement of the book changes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The corrections apply the existing requirements on verified commands and Chinese prose; no requirement's text
changes, so `skip_specs: true` applies.

## Impact

Files under `book/`, and `CHANGELOG.md`. The edition stays within 200 pages and every chapter on its pages. The
commands review, the reading of the changed passages by a reader who did not write them, and the full proof run on the
lane's final head. No release follows from this Change.
