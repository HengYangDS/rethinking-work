# Design

## Context

ETHOS declares one changelog preamble sentence in its repository paradigm and reports
`changelog-preamble` when a governed changelog's opening does not carry it, or links a versioned
Keep a Changelog or Semantic Versioning page. The obligation reports and does not block: the
accepted requirement in `repository-paradigm`, "Deterministic paradigm gaps carry a native repair",
keeps a changelog report-only, so rewording one is the repository's own act. See `proposal.md` for
why, and "A changelog preamble links no versioned format page" for the obligation.

## Goals / Non-Goals

**Goals:**

- The preamble carries the sentence ETHOS declares, so the paradigm report names no
  `changelog-preamble` gap on `dev`.
- The preamble keeps this repository's own sentences, which the requirement allows.
- The file's released entries keep their bytes, the `[0.2.11]` format-switch entry included.

**Non-Goals:**

- Changing the format version the repository follows. The paradigm owns it.
- Changing the entry grammar, the release lane's reading of the file, or any book or edition
  artifact.
- Editing the unlanded 2026-12-06 restructuring lane, or any other governed repository's preamble.

## Decisions

### 1. Replace the versioned sentence and keep the local ones

The preamble holds three statements: what the file records, then the convention sentence, then the
`VERSION` and PDF-identity sentences. The requirement keeps local sentences around the declared
one, so only the second changes its words and the other two stay where they are.

Alternative considered: replace the whole preamble with the declared sentence alone. Rejected: it
drops `VERSION` as the sole version source and the PDF identity pointer, which readers of this
repository rely on.

### 2. Take the version out of both links

The preamble links `https://keepachangelog.com/` and `https://semver.org/`. The check refuses
either versioned site, so dropping one and keeping the other would still report the gap, and a
preamble that names one convention's version and not the other's reads as an omission.

### 3. Leave released entries as written

`preamble_errors` reads the opening alone. The `[0.2.11]` entry records the format switch as history
and stays as written, as the requirement states.

### 4. Land on `dev` independently of the restructuring lane

`work/20261206-structure-and-argument` carries the same preamble edit inside a large book change
that has not landed. This Change is the smallest one that clears the gap: it touches `CHANGELOG.md`
alone, so it lands whether or not that lane does, and a later merge of that lane finds the preamble
already correct.

## Risks / Trade-offs

- A wrong word in the sentence keeps the gap → the paradigm repair names the sentence ETHOS
  declares, and `ethos status` reads it from there, so the next edit copies it.
- A reader loses the exact format version from the file → the links lead to the pages that state it,
  and the paradigm holds the version the repository follows.
- The restructuring lane's own copy of this edit conflicts when it lands → the conflict is one
  paragraph, and its resolution takes the preamble from `dev`.

## Migration Plan

One commit on `work/20261207-changelog-preamble` changes `CHANGELOG.md`. Nothing reads the version
from the preamble at build time, so no step needs a rebind or a rollback beyond `git revert`.

## Open Questions

None.
