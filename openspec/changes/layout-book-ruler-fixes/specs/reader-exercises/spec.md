## MODIFIED Requirements

### Requirement: A ruler run's folder holds that run's queries only

Before an `--ask` run writes its queries, the ruler SHALL remove every `.sql` file in its `runs` folder, and its README
SHALL say so, so that the queries in the folder are the ones its `results.tsv` reports. A run refused before its first
call SHALL leave the folder as it was. When `runs` is a symbolic link, the ruler SHALL refuse the run before it removes
or writes anything, and its README SHALL say so.

#### Scenario: A second run asks fewer times

- **WHEN** an `--ask` run follows an earlier one that asked more times or gave a brief that has since been removed
- **THEN** the folder's queries are the ones the second run's `results.tsv` reports.

#### Scenario: A run is refused

- **WHEN** an `--ask` run is refused because the host or DuckDB is missing
- **THEN** the ruler makes no call and creates no `runs` folder.

#### Scenario: The runs folder is a symbolic link

- **WHEN** an `--ask` run starts in a directory whose `runs` is a symbolic link to another directory
- **THEN** it exits with status 2, makes no call, removes no `.sql` file in the target, and writes no `results.tsv` there.
