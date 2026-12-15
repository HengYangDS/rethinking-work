## MODIFIED Requirements

### Requirement: Review records hold only their declared fields

Each entry of the review record SHALL hold exactly the fields its kind declares; a reviewer's words and paths to local evidence SHALL stay with the findings, outside the tracked tree.

#### Scenario: A record holds more than its fields

- **WHEN** an entry of the review record holds a field its kind does not declare, such as the path of its findings or a point in the reviewer's words
- **THEN** a check fails and names the entry, because the record carries the review's facts, not its text.

#### Scenario: A review has no time of reading

- **WHEN** a review in the record carries no time of reading and the writer records a release
- **THEN** the writer refuses, prints that a review has no time of reading, exits with code 2 and writes nothing, because the reviews a release keeps are bounded by the earliest review read for the head's `book/` tree.
