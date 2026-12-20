## ADDED Requirements

### Requirement: Exercise queries state their answer on missing, duplicate and out-of-scope rows

Each exercise query SHALL give the same answer on rows holding a NULL on one side, a duplicate key, an empty value or another event date as on the case's own data, and SHALL list the columns it reads instead of selecting every column of an inferred schema.

#### Scenario: A one-sided row has a NULL value

- **WHEN** an entity or security appears on only one side of a full join
- **THEN** its difference is computed against zero and its row is reported, not dropped or left NULL.

#### Scenario: The session query runs on another batch

- **WHEN** the recorded session query is run on a security whose latest available version is absent at the cutoff
- **THEN** its comparison column reads the absence of the point-in-time side, not a NULL return, and its event dates come only from securities in scope.

#### Scenario: The lighter model's query returns a security with no version

- **WHEN** the recorded lighter-model query finds no available version for a security at the cutoff
- **THEN** that row keeps the event date of the security's observations, and only its version columns are empty.
