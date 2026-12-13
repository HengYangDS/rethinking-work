## Context

See [proposal.md](proposal.md). GitHub reads `CITATION.cff` at the root of the default branch and formats it with the
`ruby-cff` library; GitLab 19.6 links the file without parsing it. CFF 1.2.0 requires `cff-version`, `message`,
`title` and `authors`; the top-level `type` may be only `software` or `dataset`, so a book is cited through a
`preferred-citation` of `type: book`, which GitHub's formatter uses in place of the top level when it is present. The
rebind follows the lane order of the 0.2.0-beta.14 bind (`openspec/changes/archive/2026-12-09-rebind-ethos-beta-14/`).

## Goals / Non-Goals

**Goals:**

- A citation a reader can copy from GitHub that names the book as its cover does, the released version and its page.
- No fact of the file kept by hand beside its source: each one repeats a declaration and a check holds it.

**Non-Goals:**

- A DOI: it needs a Zenodo connection, which is the owner's sign-in.
- Changing `README.md`, whose reader section already says what a citation carries.
- Answering anything else ETHOS 0.2.0-beta.15 reports; what it reports is recorded in the tasks.

## Decisions

- The author is a person given by `alias: 衡阳`, the name the cover prints. `ruby-cff`'s APA and BibTeX formatters print
  the alias when no family or given name is present (`apalike.rb` `format_name`, `bibtex.rb`, read 2026-12-13); split
  into family and given names, APA would print 「衡, 阳.」, which is not how the book names its author. An entity
  (`name`) would describe the author as an organisation.
- The title is the declared title and subtitle joined by a full-width colon, as `README.md` names the book.
- `version` and `date-released` are the released version in `VERSION` and the date of its Changelog section, at the
  top and in the preferred citation; the preferred citation's `url` is that version's release page, so the citation
  is the one `README.md` asks for. Between releases `VERSION` names the latest release; a release lane sets the new
  version, the Changelog section and these fields in one commit (release step 1), and the check refuses a commit
  that sets one without the others.
- `license` is `CC-BY-4.0`, the SPDX identifier that `pyproject.toml` names as `LicenseRef-CC-BY-4.0`; the check
  compares the two without that prefix.
- The check lives with the front page's (`tests/test_front_door.py`), which already reads the same declarations, and
  reads the file by indentation with the standard library: the repository's tests use no YAML parser, and the file
  keeps one key to a line. The file was validated once against the published CFF 1.2.0 schema with the
  `jsonschema` and PyYAML that ETHOS's runtime carries; that validation is evidence, not a gate.
- Bind the runtime as for 0.2.0-beta.14: copy the release's declaration into the `[tools."http:ethos"]` table after
  checking each checksum against `SHA256SUMS` and the asset digest, lock ETHOS alone for the three platforms, and
  run the release's own console `hook install --runtime <its runtime> --reason <text>`, which keeps the replaced
  runtime as `ROLLBACK`. Mise's 24-hour release age does not hold back an exact version in the lock.

## Risks / Trade-offs

- [A gate that passed under 0.2.0-beta.14 fails under 0.2.0-beta.15] → The light gates run after the bind and the
  full proof before landing; a failure is repaired at its owner, or 0.2.0-beta.14 is restored in a new Change and the
  retained runtime bound again.
- [Another lane of this repository runs its gates while the selection changes] → The host queue is read before the
  bind and the other lane's session is told first; its branch keeps declaring 0.2.0-beta.14 until it takes `dev`.
- [A release forgets the citation's version] → The check fails on the release commit until the file follows
  `VERSION` and the Changelog.
- [GitHub's formatter treats the alias differently from its source as read] → Read "Cite this repository" on `main`
  after the next publication of `main` and correct the file in a Change of its own.

## Migration Plan

Bind and lock in the lane, add the file, its check and the release step, run the light gates, review, archive, prove,
land and publish `dev`. Rollback: remove the file and its check, restore the 0.2.0-beta.14 declaration and lock in a
new Change, and bind the retained runtime from a Work Lane.
