# chinese-prose Specification

## Purpose

Keep the book's Chinese accurate, idiomatic and faithful to its source meaning, in standard written Chinese with the wording and punctuation the book has decided.

## Requirements

### Requirement: Book prose keeps its decided wording

The book's sources, the figures' text among them, SHALL use none of the words that the book-wide decisions replaced or avoid, and SHALL set full-width punctuation against Chinese characters for the marks the declared style covers. The rules SHALL be held in one declared style, each with its source, date and cases that show it alerting and passing, and a proof gate SHALL run the cases and the rules on every change.

#### Scenario: A replaced word comes back

- **WHEN** a change brings a replaced or avoided word, or half-width punctuation that the rules cover beside a Chinese character, into the book's prose
- **THEN** the gate fails and names the file and the line, and the decided form where the book has one.

#### Scenario: A parenthesis pair the gate leaves to the reader

- **WHEN** a half-width parenthesis pair follows an ASCII letter, digit, underscore or `#`, as in 用Python(3.12)跑一遍。 and Smith(2020)的研究。, or holds more than 60 non-parenthesis characters on one line after a space
- **THEN** the gate passes it, while a half-width parenthesis beside a Chinese character still fails, and so do a pair after an accented Latin letter as Café(2020)的研究 and a mixed-width pair as 智能体（Agent)的基础。.

#### Scenario: A colon pair is not punctuation

- **WHEN** a Chinese character stands before a colon pair such as 主题::键
- **THEN** the gate does not flag it as half-width punctuation.

#### Scenario: A quotation keeps a speaker's words

- **WHEN** the book quotes a speaker whose own words a rule would flag
- **THEN** the quotation stands where the declared style skips a speaker's words, and the prose around it, every other sample box, figure description and table cell, and the prose after a code block, is still read.

#### Scenario: A decision depends on sense

- **WHEN** a decision cannot be told from the words alone
- **THEN** the declared style holds no rule for it, and the editing guidance leaves it to the reader.

#### Scenario: A word holds a replaced word's characters

- **WHEN** a word the prose uses holds the characters of a replaced or avoided word, as 评审的人 holds 审的人 and 更强的模型 holds 强的模型
- **THEN** the rule lists that word under its declared exceptions and the gate passes exactly the listed words, while every other word that holds the replaced one, such as 可能碰到 or 开头一段, is found until it is listed; a check holds each listed word to one of the rule's patterns and to the prose the gate reads.

#### Scenario: A quoted question

- **WHEN** the book quotes the words asked after 问, 追问 or 反问
- **THEN** the question mark stands inside the quotation marks and no mark follows the closing one, while a question used as a name takes none; the declared style holds no rule for it, and the reader checks it.

### Requirement: Chinese prose

Chinese prose SHALL reach its point through a concrete situation, in standard written Chinese and an even, third-person register that states facts and reasons from them, and SHALL state what a thing is and does, and what the team does and why, once. Editorial revision SHALL preserve the source's meaning, and a reviewer score, agreement or word substitution SHALL NOT establish that it did.

#### Scenario: A sentence is written or revised

- **WHEN** a sentence of the book is written or revised
- **THEN** its concepts are accurate, every word is in its dictionary sense, its collocations and paragraph are idiomatic, and its punctuation follows GB/T 15834.

#### Scenario: A passage could say more than it needs

- **WHEN** a passage would narrate in the first person, stress who did or wrote something, assert that an example really happened, deny or exclude a meaning the text never gave, restate a point just made, explain what is already plain, or use a coined label, maxim or enumeration whose only purpose is to sound systematic
- **THEN** it does none of these.

#### Scenario: The reader is told what to do

- **WHEN** a hands-on passage tells the reader what to do
- **THEN** it may address the reader and names the actor, prerequisites, action and observable result, while the rest of the book describes what the team does and why rather than instructing the reader.

#### Scenario: A passage is revised

- **WHEN** an editor revises a passage
- **THEN** its objects, actors, relationships, numbers, dates, negation, conditions, attribution and uncertainty stay as the source had them.

#### Scenario: A passage carries a detail

- **WHEN** a detail does not serve the point of its passage
- **THEN** the passage leaves it out, even when the detail is true.

#### Scenario: One source term has different meanings

- **WHEN** a source term refers to credentials in one passage and sensitive information or non-sensitive metadata in another
- **THEN** each passage expresses its own intended meaning in natural Chinese, and whole-paragraph source comparison and cold reading qualify the revision rather than a global replacement.

#### Scenario: A case has a limited scope

- **WHEN** a demonstration or worked result holds only under stated conditions
- **THEN** its scope is stated once, where the result is used, and the remaining details are pointed to in the back matter; the chapter does not repeat the conditions after each paragraph that uses the result.

#### Scenario: A judgement is described

- **WHEN** the book states what a judgement of work or of a member rests on
- **THEN** it names what the judgement rests on and nothing that the judgement does not judge.

#### Scenario: A run is cited

- **WHEN** a chapter rests a claim on a run
- **THEN** the chapter states the behaviour and its reasoning, including, for a tendency taken from runs, the conditions and run count where the result is used, and points to the appendix for the versions and the remaining details of the run without repeating them.

#### Scenario: An idiom says it more exactly

- **WHEN** an established idiom, set phrase or allusion says a thing more exactly or more briefly than plain words
- **THEN** the prose uses it in its dictionary sense, and never as decoration or as a slogan.

#### Scenario: A chapter introduces a principle

- **WHEN** a chapter states a principle or method
- **THEN** a scenario precedes it, the statement appears once in everyday language with its reason, and the chapter's lead line poses the question the chapter answers.

#### Scenario: A passage is about people

- **WHEN** a passage describes colleagues, their work, their assessment or their growth
- **THEN** the person is the subject, the purpose comes before the mechanism, the support comes before the requirement, the procedure stays in proportion to the point, and the passage reads as written by a person for colleagues.

#### Scenario: An agent writes, edits or reads the book's Chinese

- **WHEN** an agent writes, revises or cold-reads the book's Chinese
- **THEN** it works from the repository skill `book-chinese-prose`, which points to the book's own chapter on writing for the standard and carries the terms, translated forms, human voice, composition and reading brief; a reading marks translated or wrong Chinese, coldness toward people, behaviour unlike people, unclear sentences, word choice or composition, and machine-made wording below the standard.

### Requirement: A pointer to a table row names the table

Where the book points from a reference to a row of an appendix's table by the row's quoted name, it SHALL write 「表中」 between the reference and the name, in the form the book's declared style holds.

The prose gate SHALL refuse a closing bracket, as a reference call ends, followed directly or after spaces, 「中」, 「中的」 or 「的」 by quoted names of one to thirty characters joined by 和, 与, 及 or 、 and a count of rows (一行 to 五行 or 几行, with 那 or 这 before it or not) without 「表中」.

#### Scenario: A row is pointed to without the table

- **WHEN** a change writes a reference call, directly or with a space, 「的」 or 「中」, followed by a quoted row name and 「一行」 or 「那一行」, without 「表中」
- **THEN** the gate fails and names the file, the line and the decided form; since Vale passes the rule the call's closing bracket and not its name, it does so after any closing bracket.

#### Scenario: A paragraph of the same appendix is pointed to

- **WHEN** a sentence points to a paragraph of an appendix and, with 「表中」, to a row of its table
- **THEN** the gate passes.

#### Scenario: A pointer the gate cannot see

- **WHEN** a pointer has no closing bracket before it, a name longer than thirty characters, words other than 那 or
  这 between the name and its count, or a count other than 一 to 五 or 几
- **THEN** the gate does not decide it, and the Skill's editing rule governs it.
