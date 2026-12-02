# Tasks

Scope: the repository's front door for readers. New scope enters as a task here before it is worked.

## 1. The reader's section

- [x] 1.1 README.md's first section is the reader's, in Chinese (the book's title and author; the latest edition; an
      error; a citation; the exercises; the grounds; the licence); done when `tests/test_front_door.py` passes and the
      two forge links answer 200.
- [x] 1.2 The contributor material keeps its content below the new section; done when the diff of README.md shows the
      section added, one paragraph moved unchanged under "Read and edit", one table heading renamed and the closing
      licence paragraph's pointer changed, and nothing else.
- [x] 1.3 The edition note says that the PDF and the practice pack stand under the source's MIT License, in the
      README's words, where the licence's full text is, that the changelog is in English and what an error report
      gives, and the companion appendix's sentence on the archive names the pack folder and the licence's text;
      done when `book/front-matter.typ` carries the sentence, the edition builds without a warning and
      `tests/test_layout.py` passes in a ticket.
- [x] 1.4 The edition archive carries `LICENSE` beside the PDF and the folder's note lists it; done when
      `tests/test_practice_pack.py` holds the file and its bytes and passes.
- [x] 1.5 The rights notice states the grant for the code as well, and the acceptance document's release step names
      the archive and its `SHA256SUMS`; done when both read so and Prettier passes on them.

## 2. The check

- [x] 2.1 `tests/test_front_door.py` holds what the section repeats (the release and issue pages of the address
      declared in `book/metadata.typ`, the declared title, subtitle, author and companion appendix title, every
      repository path it links to, the licence file among them, and the declared names of the archive's note and
      practice pack, the archive's file name as `publication/justfile` builds it, and every release or issue
      address the section prints); done when the test passes on the change and fails on
      a README with the release link removed, on one that links a release page elsewhere, on one whose title line
      differs, on one whose first section
      is the contributors', on a broken path, on a declared address or appendix title that differs, on another
      archive name and on a printed address of another home.
- [x] 2.2 `tests/README.md` names the check; done when the file links `test_front_door.py` and says what it holds.

## 3. Records

- [x] 3.1 The changelog records the change; done when `CHANGELOG.md` has the entry under Unreleased, Added, placed
      before Changed.
- [ ] 3.2 One independent review of the whole change is answered; done when every finding has its answer in the code,
      the Change's files or the design.
- [ ] 3.3 The Chinese section, the edition note's sentence and the folder's note are read by a reader who has not
      seen them, after the last edit; done when the reader's points are settled, the commands review of the head's
      `book/`, `exercises/` and `publication/notes/` trees and the reading of `book/` are recorded in
      `publication/acceptance/reviews.toml`, and `tests/test_acceptance.py` passes.

The full proof runs once, on the archive head, as the landing procedure orders.
