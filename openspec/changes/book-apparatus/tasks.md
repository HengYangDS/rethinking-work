# Tasks

Scope: running heads with the chapter's label, numbered and titled tables, and an index taken from marks (route stage
B2, without its figures). New scope enters as a task here before it is worked.

## 1. Running heads

- [x] 1.1 The running head names each page's chapter by its label and title; done when the edition builds within its
      ceiling and a check reads every page's head against the chapter openings.

## 2. Tables

- [x] 2.1 `matrix` numbers each table in reading order and sets its title above it, with 「表 N（续）」 on a continued
      page; done when the build refuses a table without a title and a check reads each table's number and title.
- [x] 2.2 Every table in `book/` has a title, and the fifteen citations at a distance cite their table by number; done
      when the edition builds without a warning.

## 3. Index

- [x] 3.1 The index collects the marks and orders them by declared keys; done when the build refuses a mark without a
      key and a key without a mark.
- [x] 3.2 Each entry is marked where the text explains it; done when the index prints every declared entry with at least
      one page and takes at most two pages.

## 4. Pages and acceptance

- [x] 4.1 The edition stays within 200 pages; done when `tests/test_layout.py` and `tests/test_publication.py` pass in a
      ticket on the head that carries the readers' agreed wording (`layout-6507f6994c57`, 199 pages).
- [x] 4.2 Every page is looked at; done when each page has been read for a fault of its head, its tables' titles and
      the index, and each fault found is fixed or recorded in the design (`book-apparatus/look/findings.md`: none on
      `ce03d1f`; the pages the agreed wording changes are looked at again).
- [x] 4.3 The book edit is reviewed; done when its commands review and reading are recorded in `reviews.toml`
      (both read on `b12f34f`: no finding on the commands; 24 points settled in the reading).

## 5. Verification

- [x] 5.1 One independent review of the whole change is answered in code or in the design; done before the
      archive (`code-review/report-1-b12f34f.md`; decision 7).

The full proof runs once, on the archive head, as the landing procedure orders.
