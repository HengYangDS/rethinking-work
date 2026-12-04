## Context

The repository's Python runs the tests, the exercises' checks and the practice pack; the book prints the exercise
command (`book-check` in `book/metadata.typ`), so the Python line its commands name is part of what a commands
review reads, beside the `book/`, `exercises/` and `publication/notes/` trees. Editions 0.2.x were released under
MIT; from the licence Change on, the repository is CC BY 4.0, while the printed edition note and the archive note
still say MIT until this Change.

## Goals / Non-Goals

Goals:

- The repository runs on Python 3.14, the line the owner's policy fixes for every ETHOS-governed repository but
  ETHOS, dmgr and di-effect.
- Every printed statement of this repository's licence says CC BY 4.0, with the holder and the `LICENSE` pointer
  unchanged.
- The head is proved and landed with the reviews that cover its trees, its notes and its Python line.

Non-Goals:

- The book's editorial revision, its edition identity and its release; they belong to the rebuild that follows.
- Relicensing editions 0.2.x already released; their MIT grant cannot be withdrawn.
- Changing ETHOS's licence check or its Python floor; that belongs to the ETHOS product session.

## Decisions

### Python 3.14 only, declared `>=3.14,<3.15`

The owner's global policy (2026-11-26) gives this repository Python 3.14 only. `.config/mise/config.toml` pins the
line and `.config/mise/mise.lock` records the release the lock resolves; `pyproject.toml` repeats the line for uv
and ETHOS, whose environment check refuses an interpreter outside it. `uv.lock` re-resolves for the new line; the
lock records the repository's declared 24-hour release age, not a date.

### The licence notes say CC BY 4.0, edited in place

Each of the three passages keeps its sentence and changes only the licence it names, matching the README's
「CC BY 4.0 许可证」. The holder and the pointer to `LICENSE` stay as they are; `LICENSE` holds the official text.
The 0.2.x MIT grant stays recorded in the README, not in the current edition's note.

### One paid commands review and one reading cover this head

`docs/publication-acceptance.md` orders the reviews once per head that changes the trees or the line. The commands
review reads the head's printed commands and the prose beside them against the run records, pairs the commands
with the last signed release's, runs every changed command old against new without a model, and records the
release it was paired with as `blocks_against`; the reading covers the two changed `book/` passages by a reader
who did not write them, and the reviewer records both with their declared fields only. The review is not repeated
at the archive head: the accepted landing re-runs the proof, not the model work.

## Risks / Trade-offs

- A reader holding a 0.2.x PDF holds the MIT grant; the README states which editions carry which licence.
- The 3.14 lock may resolve newer test tooling within the declared release age; the full proof runs the suite on
  the exact environment the lock produces.
- The printed text now says CC BY 4.0 while the released PDFs say MIT; no edition is built between the licence
  Change and this one, so no released artifact mixes the two.

## Migration

The lane starts from `52d1a01` (the licence Change's archive head). The toolchain changes first, then the notes,
then the review, then the proof and the landing as `build/evidence/driver/README.md` orders. A rollback is the
lane's branch; nothing is published by this Change.
