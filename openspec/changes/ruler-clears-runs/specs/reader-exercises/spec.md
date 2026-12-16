## ADDED Requirements

### Requirement: A ruler run's folder holds that run's queries only

Before an `--ask` run writes its queries, the ruler SHALL remove every query an earlier run left in its `runs` folder,
so that the folder holds only the queries that its `results.tsv` reports.

#### Scenario: A second run asks fewer times

- **WHEN** an `--ask` run follows an earlier one that asked more times or gave a brief that has since been removed
- **THEN** the folder holds only the second run's queries and its `results.tsv`.
