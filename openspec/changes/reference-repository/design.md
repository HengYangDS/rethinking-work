## Context

Read before deciding: README.md (all sections), the released PDF's properties through `pdfinfo`, the latest release's
assets through the GitHub API (`rethinking-work-0.2.10.tgz`, `SHA256SUMS`), `publication/rights/third-party-notices.md`,
`docs/publication-acceptance.md`, and the root files and community profile of seven book repositories.

## Goals / Non-Goals

**Goals:**

- A reader arriving at the repository reaches, in the first section and in the language of the book, the latest edition
  and the ways to act on it (an error, a citation, the licence). The English title and its two sentences on the book
  stay above that section; the contributor material comes after it.
- What the new section repeats from a declaration (the repository's address, the title, the subtitle, the author, the
  companion appendix's title) is held by a check against that declaration, as are its paths; the rest is prose, true
  of the latest release, and is read.

**Non-Goals:**

- No second copy of the book, no web edition, no change to the edition's build.
- No setting on either forge: the home-page field is the owner's to approve.
- No new file at the root. The repository family's layout rule, which ETHOS checks, admits `CITATION.cff` and the
  other community files only from a later ETHOS release; when that release is installed here, the citation moves
  into `CITATION.cff` and the README keeps a pointer.

## Decisions

1. **The reader's section is a table, as the contributor section is.** Each row is a task a reader came for and where
   it is answered, so that a row can be corrected without prose. Chinese, because a reader of a Chinese book arrives
   reading Chinese; the repository's contributor guidance stays English.
2. **One licence, stated for every artefact.** The PDF and the practice pack built from the source stand under the
   source's MIT License, and the README's section, the edition note and the folder's note say so. The owner left
   the PDF's licence to the editor (2026-12-01). CC BY 4.0 for the prose was weighed and set aside: the repository
   family's licence contract, which ETHOS checks, keeps one recognized licence (MIT or Apache-2.0) in `LICENSE` with the
   same identifier in every root manifest, and has no scope by path, so a second licence for `book/` would state a
   second scope beside `LICENSE`. If the family wants a prose licence, it joins at that contract, for every book
   repository at once. The delivered folder carries the licence's text beside the PDF, because MIT asks that its
   notice go with every copy, and until now the text stood only inside the practice pack; the edition note points
   to the full text in the repository for a reader who holds the PDF alone. Neither restates the licence's
   condition: the text states it, and a paraphrase in the book could part from it. The README and the rights
   notice state the grant as `LICENSE` makes it, for the code as well as the manuscript; the edition note names what
   its reader holds (书稿、插图和练习材料, the exercises' code among the materials) and does not repeat 代码. These
   statements are read, not checked against each other. Each says that the third-party packages and faces keep their
   own licences, the folder's note too, so that no copy states the grant without its limit.
3. **The latest edition is a release link, not a version number.** A version number in the README would be a second
   source beside `VERSION` and the tag; the releases page always shows the latest one.
4. **The erratum route is the repository's issue page**, which the edition note (front-matter.typ:37) already names; the
   README repeats the route, not the form. Issue forms arrive with ETHOS's `forge-template-defaults`.
5. **The citation is given as text.** The row says what a citation carries; the title and the author stand once, in
   the line under the heading, where the check holds them. See the non-goal on `CITATION.cff`.
6. **The reader's section is README's first section, and the check finds it by position, not by its words.** The test
   reads the first second-level section, code blocks and comments removed, and holds it to `book/metadata.typ`, read
   through Typst as `tests/test_practice_pack.py` reads it: every link to a release or issue page is under
   `book-home` and both pages are linked, and an address printed in the section is read with the characters an
   address may hold and held the same way; the paragraph under the heading gives `book-title` and `book-subtitle` as
   《title：subtitle》 and `book-author`; `book-title` (the folder), `book-note`, `book-pack` and `book-companion`
   appear in quotation marks; the archive's name is `just --evaluate archive` with the version cut out; every linked
   path, normalized, is tracked by Git under its exact name. It names no Chinese word of the section, only the
   punctuation a name stands in, so the prose can be edited freely, and a README whose first section is
   the contributors' fails. Markdown cannot read a Typst declaration, so these are written twice; the check is what
   keeps the second writing equal to the first. A generated README was weighed and not built: one address and four
   names do not pay for a generator. The other appendix title the section quotes, 「条件与依据」, is a literal in
   `book/back-matter.typ`, not a declaration; declaring it would change `book/`, so it is held by reading.
7. **No year in the citation.** An edition's date comes from its tag; the row asks for the version and its release
   page, which carry it.
8. **Links in the section are inline, and the check refuses a reference definition anywhere in README.md.** A
   definition applies to the whole document, so one at the end could feed the section; a link the check cannot read
   is a link it does not hold.
9. **The section names the archive by what it is called and warns against the forge's source archives.** A release page
   lists two "Source code" archives beside the edition's under Assets, and their saved names carry the version too
   (`rethinking-work-0.2.10.zip` and `.tar.gz`, from GitHub's response headers, 2026-12-02); the row gives the
   archive's file name, which the check holds to `publication/justfile`'s `archive`, and tells the reader which one to take, what
   the folder holds and which note to read first, in the words of the book's companion appendix. The folder, the note
   and the pack are named as `book/metadata.typ` declares them (`book-title`, `book-note`, `book-pack`), and the check
   holds those names. Where the version number is printed (the cover, the PDF's file name) is said in the error row,
   because a report needs it. The practice pack is named as the folder it is, not as something the folder holds.
10. **The unseen reader's other points, and why they changed nothing.** Every edition has its PDF and practice pack
    on its release page (0.1.0 and 0.2.0 as two assets, from 0.2.1 inside the archive; read 2026-12-02), so 各版
    holds without 「自 0.2.1 版起」. No release since 0.2.1 attaches the PDF alone; the edition is one archive
    (`edition-delivery`), and the acceptance document's release step now says so. Unpacking on Windows has not
    been tried, and the book prints no step it has not run. 文件夹 names the unpacked archive and the pack folder
    where they are described; 目录 stays where a command runs in the folder, as the companion appendix's commands
    do.
11. **The independent review of `b876737` (15 findings) and what it changed.** Taken: the names and the archive's
    name as above (it had found a title line that could change unseen, and a separator the test assumed); addresses
    ended by punctuation; paths checked against Git, not a case-insensitive disk; reference definitions anywhere;
    `./LICENSE`, code spans and `~~~` fences read correctly; `git ls-files --error-unmatch` for every input of the
    archive, so a missing `LICENSE` stops the task; the folder's note is tested to name `LICENSE`; the changelog's
    entry on the licence; the comments in `publication/justfile` and `book/metadata.typ`; the acceptance step's two
    attachments; the folder's note keeps the third-party limit; task 3.3 names every tree the records cover. Not
    taken: the tag's form `v<版本号>` in the citation row is not checked, because the tag is made by
    `ethos land --release`, outside this repository's declarations, and the release step reads it back; an indented
    code block is not removed before links are read, because the section is a table and paragraphs and holds none.

## Risks / Trade-offs

- A README that opens in Chinese is less convenient for the English-speaking contributor the current README serves; the
  contributor sections stay in English below the reader's section, and nothing is removed.
- A release link cannot name a version, so a reader who wants a specific one browses the releases page; that page is
  itself the answer to which version is newest.
- From this Change's landing on `dev` until the next release, `dev`'s README describes a folder with the licence's
  text at its top, while the latest release's folder still has it only inside 实战练习. `dev` is public on GitHub, but
  the repository's page shows `main`, its default branch, so a reader meets this only on opening `dev`. `main` takes
  the README at the release's third step and the release is created at its fifth; for 0.2.10 those steps were about
  eight minutes apart. From the next release on, both folders have it at the top, and the gap closes.
