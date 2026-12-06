## Context

The whole-book re-run of the 0.2.11 candidate (`9485f03`, PDF sha256 `96be1dc5…92e0`, 200 pages) ran after the
`sample-corrections` Change and found four deviations that touch prose
(`build/evidence/freeze-candidate-20261205/commands/rerun-20261206/`). Three are statements the printed
environment contradicts; one is a timing claim that a second run contradicts. A fifth difference (RTK's hook
rewrites command names in later session records) needs no text: the tools chapter already explains what the hook
does, and the re-run's report only records the observation.

## Goals / Non-Goals

**Goals**

- Every statement the re-run contradicted is corrected from what the runs showed, and no new claim outruns them.
- Both practices reproduce on a reader's machine that follows the book, including a reader whose home directory
  holds the user-level `~/.claude/CLAUDE.md` that the tools chapter creates.
- The appendix records the re-run's conditions, dates and limits as its own kind.
- The edition stays within 200 pages and its layout rules.

**Non-Goals**

- No claim about the `instructionFiles` setting's accepted values. Probe P6 wrote `"both"` and got the default
  behaviour; the CLI's strings name `claude-md`, `claude-md-or-agents-md`, `claude-md-and-agents-md` and
  `managed-only`, but none was run, and the chapter's subject is the default rule.
- No second run of the six non-`sh` blocks that are identical to 0.2.3 (two `json`, two `sql`, two
  `python`); the appendix says their 0.2.3 record is reused. The 67 `sh` blocks shared with 0.2.3 ran on
  this head with the other 24.
- No change to the RTK passage, the `openspec list` time column, or the two placeholders; the appendix records
  them as differences that do not affect a conclusion.

## Decisions

### 1. Correct the rule first, then the practice

The wrong sentence is the root: it states that a user-level file cannot suppress `AGENTS.md`. Fixing only the
practice would leave the rule contradicting the environment; fixing only the rule would leave the practice
unreproducible under the home directory. Both change. The rule now says what the terminal does by default, that
the user-level file is on the chain when the session starts under the home directory, and that the desktop app
loads both. The "same file" sentence gains the same condition.

### 2. The practices move outside the home directory

A reader who follows the tools chapter has a `~/.claude/CLAUDE.md`; under it the three-word answer cannot appear,
and the walkthrough's rule file is not read. Moving the directories to `/tmp` makes the printed commands
reproduce with that file present, as C1 and the walkthrough's re-run showed. The alternative — a step that edits
or moves the user file — would ask the reader to change a file the book has them create, and a settings step
would rest on an option value no run established. The move costs one clause of reason in each chapter and leaves
the expected answers unchanged. The log glob `*snapshot-vague*` still matches the session directory, whose name
derives from the path.

### 3. The `instructions` line explanation names the host

The quoted two lines came from a session in which both kinds were loaded, which the terminal default does not
produce under the home directory; the desktop app does. The explanation now says so and says what the terminal's
line would omit, instead of asserting that the user-level file does not interfere.

### 4. The observation's delay is stated as observed

The book claimed both entries return two minutes after the store. One run did; a later run still returned only the
first entry after about 130 seconds. The sentence now reports both outcomes and says the delay has no fixed value.
No further number is added: the service's extraction schedule was not measured.

### 5. A sixth kind in the appendix

The re-run has its own dates, versions, scope and limits, and the corrected passages cite it; it enters 运行的条件
as a sixth kind rather than being folded into the fourth or fifth, whose conditions and versions differ. The
instruction-file row gains the eight probes, with their count in the row, so the evidence sits with the trial it
belongs to. The paragraph points to that row instead of repeating its results.

## Risks / Trade-offs

- The appendix grows by about a dozen lines against a 200-page ceiling. The scratch build and the page ledger
  decide whether the chapter's last page can absorb them; if not, the paragraph is tightened, not the leading.
- `/tmp` is cleared on reboot; the practices are short-lived by design, and the book already treats practice
  directories as disposable.
- A future Claude Code release may change the default again; the appendix ties the statement to 2.1.337 and the
  re-run's date.
