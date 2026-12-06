## ADDED Requirements

### Requirement: Each numbered part opens on its title page

The edition SHALL open each numbered part on a page of its own that carries the part's number, its name and one
sentence saying what the part asks, with a reading hint when the part needs one, and SHALL begin the part's first
chapter on the following page. The unnumbered closing group SHALL open on no such page.

#### Scenario: A part begins

- **WHEN** the book is built
- **THEN** the page before each numbered part's first chapter carries that part's number and name and no chapter head,
  and a check fails and names the part whose title page is missing or carries a chapter head.

#### Scenario: A part is added or removed

- **WHEN** a numbered part is added to or removed from the reading order
- **THEN** every part's number and every reference to a part follow the new order, and the counts check no longer
  expects the former number of title pages.

### Requirement: Checklists numbered in reading order

The edition SHALL print on each 做法清单 card one number, taken in reading order through the book, and SHALL list the
cards by number and name in 表 42. A check SHALL fail and name the card when a card carries no number or two cards carry
one number, and when 表 42 and the cards disagree.

#### Scenario: A checklist is added or moved

- **WHEN** a 做法清单 card is inserted, removed or moved in the reading order
- **THEN** every later card's number and 表 42 read the new order without an edit at a card.

#### Scenario: A card and the table disagree

- **WHEN** a card's number or name differs from 表 42's row for it
- **THEN** a check fails and names the card.
