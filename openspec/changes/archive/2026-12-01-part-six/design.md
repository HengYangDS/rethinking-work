## Context

The committee's suggestions 10 and 12 (report of 2026-11-30, `build/evidence/expert-committee-20261130/report.md`;
consensus item 5). The Change was drafted on the scratch tree of Change `tool-chapters` as an ordered chain of six
edit specs (`build/evidence/committee-structure/part-six/chain.txt`); applied one after another to that tree, the chain
gives the draft byte for byte, and the draft compiles without a warning at 192 pages with the early layout rules
clean. The facts about sources and publishers were gathered by a sub-agent on 2026-12-01
(`part-six/sources-20261201.md`) and each printed fact is one that report marks as read. The draft was then read in a
scratch copy by two readers and two fact-checkers who had not written it, and three times more by readers who had not
seen the agreed wordings, until a round found nothing; the text the lane commits is that agreed text, byte for byte.

## Goals / Non-Goals

**Goals**

- Part 6 says who pays for a person's growth and shows the three things that stay with a person in one scene.
- A reader of chapter 5 knows that the universe of securities is point-in-time data.
- A reader can tell which edition is in hand, where the next one appears, where to report an error, and from whom
  each tool of the book comes.

**Non-Goals**

- Chapter 29 does not move into part 6 (consensus item 5).
- The new modelling exercise whose data holds a delisted security belongs to the batch on exercises.
- Whether every command was rerun for an edition, and appendix D's account of its revisions, belong to the batch on
  evidence.
- The edition note does not list what changed in the edition; it points to the changelog.

## Decisions

1. **Appendix D states what each source says, in the form its entries already have.** The bottleneck argument of
   "The Goal" was read in a chapter summary, not in the book; the entry's wording stays within that summary. The
   entry for Naur says that the book's model in the mind is akin to his theory, not that it is taken from it: the
   paper speaks of programming only.
2. **Publishers stand in a table of their own, at the cost of one page.** A fifth column in the tool map narrows
   the column that says what each tool does and lengthens every row; a list set in running text is hard to look a
   tool up in. If a later batch needs the page, the fallback is the publisher in small type under each tool's name
   with the name linked to the home page. The table's facts were read on 2026-12-01 from the installed packages
   (the package manager's home page field, package metadata, licence files, code signatures); MCP's standing and
   Magpie's home page were checked on their own sites. AIGW's publisher is the book's author; its repository is
   public.
3. **The public repository's address is declared once**, as `book-home` in `book/metadata.typ`, and the edition
   note reads the edition from the same identity as the cover. Errors are reported in that repository's issues: it
   is public and has issues enabled. The note is set in the form of the colophon that ends the back matter and
   needs no new layout code; it stands at the foot of the contents' last page, which had the room.
4. **Chapter 31's scenario is marked as imagined** (设想). It is built on a fact chapter 1 gives (two vendors
   record suspension days differently) and on the chapter's own practice of checking a few dozen rows by hand; it
   states no vendor's notation.
5. **Chapter 5's sentence on delisted securities states no figure.** That securities delisted for failing a
   standard of results or price did poorly before the delisting follows from the standard itself.
6. **The publisher column names the owner by one rule, and the home-page column the address by another.** The
   publisher is the organisation or person that owns the project, named as its licence, author field, copyright
   string or own site names it, without the legal form; where none of these names one, the GitHub login, marked as
   such. The home page is the one the reader's own installation declares: the package manager's record first, then
   the package's own metadata, and the repository's registered home page only when neither declares one. A declared
   address is printed where it leads when that is the same page under another address; a root that routes to one
   edition of a documentation site is printed as declared, and a fragment is not printed. The two columns may
   therefore come from different records (semble's publisher from its own site, its address from the package), which
   the sentence before the table says. The rule was applied to all 32 rows by a fact-checker who did not write it.
7. **A pointer to a public source says so.** Chapters 3 and 13 write 「所引公开资料」 after the reference to the
   appendix, because that appendix opens with the table of grounds and a reader looks there first; chapter 2's
   pointer needs no such words, since the table has no row for it.
8. **Chapter 13 keeps its nine pages.** The pointer added a sixth line to a paragraph whose page was full, and the
   chapter's closing moved to a page of eight lines. The paragraph's last sentence drops 「是釜底抽薪的办法，」: the
   sentence before it has just said that the instruction fails when any one condition is missing, which the idiom
   repeats as a figure. The readers of that paragraph accepted the cut before it was built.
9. **The edition note names a path of the repository** (`publication/rights/`) for the third-party licences. A move
   of that directory changes this sentence; the two are one fact in two places, and the note is the one a reader
   holds.

## Risks / Trade-offs

- The edition note prints an address that only the public peer serves; if the repository moves, `book-home` is the
  one place to change.
- Publishers and home pages change; the table carries its date, as the tool map carries the date of its versions.
- The page for appendix C's table is taken from the reserve under the ceiling of 200 pages.
