## Context

See [proposal.md](proposal.md). GitHub reads `CITATION.cff` at the root of the default branch and formats it with the
`ruby-cff` library; this change does not rely on GitLab reading the file. CFF 1.2.0 requires `cff-version`, `message`,
`title` and `authors`; the top-level `type` may be only `software` or `dataset`, so a book is cited through a
`preferred-citation` of `type: book`, which GitHub's formatter uses in place of the top level when it is present. The
rebind follows the lane order of the 0.2.0-beta.14 bind (`openspec/changes/archive/2026-12-09-rebind-ethos-beta-14/`).

## Goals / Non-Goals

**Goals:**

- A citation a reader can copy from GitHub that names the book as `README.md`'s reader line does, the released
  version and its page.
- No fact of the file kept by hand: a task fills each one from its declaration, and a check fails while the committed
  file differs from what the task writes.

**Non-Goals:**

- A DOI: it needs a Zenodo connection, which is the owner's sign-in.
- Changing `README.md`, whose reader section already says what a citation carries.
- Answering anything else ETHOS 0.2.0-beta.15 reports; what it reports is recorded in the tasks.

## Decisions

- The file is written, not edited. `publication/citation.cff` is its form, with placeholders for the declared title,
  subtitle, author and address (`book/metadata.typ`), the version in `VERSION`, the date of that version's section of
  `CHANGELOG.md` and the licence `pyproject.toml` names; the `citation` task in `publication/justfile` fills them, as
  the archive task fills the reader notes, escaping each value as a YAML double-quoted string, and writes nothing for
  a placeholder without a declaration or a version without exactly one dated section. The form lies beside the
  justfile, not in `publication/notes/`, whose reader notes a commands review reads with the book. Nothing
  already installed or in the Skills library generates the file from these sources (`tool-survey`, 2026-12-13); the
  CFF tools read or convert an existing file. A check that only compared a hand-kept file with its sources would keep
  the facts beside them, which the repository's design rules refuse.
- The check runs the task into a temporary file and compares it with the committed one, naming the task to run when
  they differ; it lives with the front page's (`tests/test_front_door.py`). A field added or changed by hand, a
  release that does not run the task and a changed declaration each fail it. The form is held by the template, which
  is reviewed like any source; Prettier parses both `.cff` files as YAML, so the formatting gate refuses a malformed
  one.
- The author is a person given by `alias: 衡阳`, the name the cover prints. `ruby-cff`'s APA and BibTeX formatters print
  the alias when no family or given name is present (`apalike.rb` `format_name`, `bibtex.rb`, read 2026-12-13); split
  into family and given names, APA would print 「衡, 阳.」, which is not how the book names its author. An entity
  (`name`) would describe the author as an organisation.
- The title is the declared title and subtitle joined by a full-width colon, as `README.md` names the book. The
  `message` asks for the citation below without listing its parts, so it repeats nothing that `README.md` says.
- `version` and `date-released` are the version in `VERSION` and the date of its Changelog section, at the top and in
  the preferred citation; the preferred citation's `url` is that version's release page, so the citation is the one
  `README.md` asks for. Between releases `VERSION` names the latest release; a release lane runs the task after dating
  the section (release step 1).
- `date-released` is the Changelog section's date, and the edition's printed date is its tag's. They agree when the
  tag is made on the section's date, as for every release since 0.2.0; 0.1.0's section is dated 2026-11-17 and its
  tag 2026-11-18.
- `license` is `CC-BY-4.0`, the SPDX identifier that `pyproject.toml` names as `LicenseRef-CC-BY-4.0`; the task removes
  that prefix.
- Bind the runtime as for 0.2.0-beta.14: copy the release's declaration into the `[tools."http:ethos"]` table after
  checking each checksum against `SHA256SUMS` and the asset digest, lock ETHOS alone for the three platforms, and
  run the release's own console `hook install --runtime <its runtime> --reason <text>`, which keeps the replaced
  runtime as `ROLLBACK`.
- The declared release age holds at landing. 0.2.0-beta.15 was published at 10:51 on 2026-12-13 (UTC+8), and Mise
  does not refuse an exact `http:` version that is younger than `minimum_release_age`, so the resolver does not hold
  the age here; the lane holds it by landing on `dev` no earlier than 10:52 on 2026-12-14, as the owner accepted for
  this lane on 2026-12-13. ETHOS is the only tool this repository declares by address, and the owner's standing
  constraint exempts repositories ETHOS governs from the release age of ETHOS's own releases (ETHOS's owner record,
  item C-16, 2026-11-28); its mechanism belongs to ETHOS and has not been delivered. `source-verification` is
  restated when it is, so this Change does not add a rule for that case.

## Risks / Trade-offs

- [A gate that passed under 0.2.0-beta.14 fails under 0.2.0-beta.15] → The light gates run after the bind and the
  full proof before landing; a failure is repaired at its owner, or 0.2.0-beta.14 is restored in a new Change and the
  retained runtime bound again.
- [Another lane of this repository runs its gates while the selection changes] → The host queue is read before the
  bind and the other lane's session is told first; its branch keeps declaring 0.2.0-beta.14 until it takes `dev`.
- [GitHub's formatter treats the alias differently from its source as read] → Read "Cite this repository" on `main`
  after the next publication of `main` and correct the template in a Change of its own.
- [The BibTeX export drops what its entry type lacks] → `ruby-cff`'s `@book` mapping has no version field, so the
  version appears only in the release page's address, and its citation key keeps only ASCII characters (`bibtex.rb`,
  `util.rb` `parameterize`, read 2026-12-13), so the key is `2026` and can collide with another 2026 entry in a
  reader's library; the APA form carries the version.
- [`source-verification`'s scenario says the resolver refuses a younger release, which Mise does not for ETHOS] →
  ETHOS's exemption for its own releases answers it (owner's constraint C-16; ETHOS's Change `release-age-readers`,
  owned by the session 「ETHOS 设计构建」); until it is delivered, a lane that moves ETHOS lands a day after the
  release.
- [`main` names a release page that does not exist yet] → Between a release's publication of `main` (step 3) and its
  release pages (step 5) the citation points to a page still to be created; both steps need the owner's word, and the
  page exists once step 5 is done.

## Migration Plan

Bind and lock in the lane, add the form, the task, the file and its check and the release step, run the light
gates, review, archive, and from 10:52 on 2026-12-14 prove, land and publish `dev`. Rollback: remove the file, its
form, task and check, restore the 0.2.0-beta.14 declaration and lock in a new Change, and bind the retained
runtime from a Work Lane.
