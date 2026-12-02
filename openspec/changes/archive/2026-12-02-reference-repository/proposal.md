## Why

The repository is the source of a published book, but its first page speaks only to contributors: README.md is English
and, after two sentences on the book, turns to the repository's rules. A reader who arrives from a release finds there
no link to the edition, no word on how to report an error (the book's own edition note names the issue page; the README
does not) and no way to cite the book. Seven maintained book repositories were read for comparison (progit,
rust-lang/book, the-turing-way, r4ds, d2l-zh, HoTT, typst); five of them set a project home page, and every one puts
a reader path before its contributor path.

The repository's owner asked on 2026-12-01 for it to serve as a reference example of a book repository. The first gap a
team copying it meets is the front door.

## What Changes

- README.md gains a reader's section in Chinese as its first section, before the contributor sections: the book's
  title and author, where the latest edition is downloaded, how to report an error, how to cite the book, where the
  exercises, the conditions of the book's runs and the grounds of its main conclusions are, where a contributor starts,
  and the licence of the authored material, of the PDF and practice
  pack built from it, and of the third-party parts. The paragraph on the repository's rules that stood above the first section moves, unchanged, under
  "Read and edit"; that section's table heading becomes "Task"; the closing licence paragraph points where the
  reader's section points.
- A check holds what the section repeats from the edition's declarations: `tests/test_front_door.py` fails when README's
  first section lacks the release or the issue page of the address declared in `book/metadata.typ` or links such a
  page elsewhere, when it lacks the declared title, subtitle, author, companion appendix title or the names of the
  archive's note and practice pack, when a repository
  path it links to is not tracked under that exact name, when it does not link the licence file, when it names no archive of the name
  `publication/justfile` builds, and when it prints a release or issue address of another home.
- The edition note (`book/front-matter.typ`) says, in the README's terms, that the PDF and the practice pack stand
  under the source's MIT License; until now it named the source alone. It also says where the licence's full text
  is, that the changelog is in English, and that an error report gives the edition and the page.
- The edition archive carries the licence's text beside the PDF: `publication/justfile` copies `LICENSE` into the
  folder, the folder's note lists it with the third-party limit, and `tests/test_practice_pack.py` holds both. Until now the text stood only
  inside the practice pack. The companion appendix's sentence on the archive (`book/back-matter.typ`) lists it and
  names the practice pack as the folder it is.
- `publication/rights/third-party-notices.md` and the README state the grant as `LICENSE` makes it, for the code
  as well as the manuscript, and `docs/publication-acceptance.md`'s release step names what a release has carried
  since 0.2.1, the archive and its `SHA256SUMS`, where it named the PDF beside the archive.
- `tests/README.md` names the new check.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `edition-delivery`: two requirements are added, on what the repository's front page tells a reader about a
  released edition and on the names it repeats from the edition's declarations, and the archive's requirement adds the licence's text to what the folder holds.

## Impact

`README.md`, `CHANGELOG.md`, `tests/README.md`, one new test file, `tests/test_front_door.py`,
`tests/test_practice_pack.py`, `publication/justfile`, `publication/notes/archive-start.zh.txt`,
`publication/rights/third-party-notices.md`, `docs/publication-acceptance.md`, one sentence of `book/front-matter.typ`,
two phrases of `book/back-matter.typ`, a comment in `book/metadata.typ`, and `openspec/specs/edition-delivery/spec.md`
at the archive. The `book/` files are measured with the layout test, and the head's `book/` and `publication/notes/`
trees are reviewed and recorded in `publication/acceptance/reviews.toml` like any other; no file under `exercises/` changes. The proof's test run gains five tests, and the archive's test one file. The GitHub project's
home-page field is a setting outside the repository; setting it needs the owner's word and is not part of this Change.
