## Context

See [proposal.md](proposal.md). Each item is small and was found by a gate or a reviewer, not by a reader; what they
share is that the repository says one thing and does another: a page claims a state ETHOS no longer has, a task
names an interpreter that does not run it, and a list shows a fragment as a task's summary.

## Goals / Non-Goals

**Goals:**

- Each file states what is true of it, once.

**Non-Goals:**

- Summaries for the tasks that have none, or a test of the listing: a one-line comment is already listed whole, and
  the defect was a fragment, not an absence.
- The archived Changes, whose records keep the wording they were written with.

## Decisions

- The guides take ETHOS's own repair, so their front matter is the product's reading of its vocabulary rather than
  this Change's. `CONTRIBUTING.md` takes the same two lines by hand: its front matter is the same kind of record, and
  only the audit's docs root leaves it unreported.
- One `script-interpreter` for the file, not a `[script(...)]` argument on each task: one declaration, which a new
  script task inherits. It names `/bin/bash`, not the `bash` first on `PATH`: a laptop with Homebrew finds bash 5.3
  first, while the hosted macOS image has only bash 3.2, so a task written for the later bash would pass at home and
  fail on the runner. `/bin/bash` is the bash 3.2 that ran the tasks as `/bin/sh` on every macOS; the options are
  the ones each task set.
- `[doc]` only where the explanation runs over one line; the comment drops the sentence the `[doc]` now states, so
  each is written once.
- The Changelog keeps one entry per Change, each stating that Change's own acts. The `citation-file` entry loses its
  clause that the lock moves ETHOS alone: true of that Change, it reads in the Unreleased section as the release's
  whole lock change and contradicts the entry below it, which states nine other tools' rows. That entry stays as its
  own Change wrote it.

## Risks / Trade-offs

- [`/bin/bash` runs the tasks outside the POSIX mode in which `/bin/sh` ran them] → The reviewer ran `citation` and
  `exercises` under bash 3.2 outside POSIX mode and checked the other two with `bash -n`; the full proof runs
  `citation` and `edition-archive` through the tests, and the dev publication's hosted jobs run `ci-supply`.
