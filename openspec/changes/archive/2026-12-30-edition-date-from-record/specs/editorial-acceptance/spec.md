## MODIFIED Requirements

### Requirement: The release reading reads the PDF that ships

The release reading SHALL read the release edition built at the head to be tagged for the version's recorded date, through a
declared task, and the release's attachments SHALL be built only when the tag's build has the SHA-256 that the
`[[release]]` entry records.

#### Scenario: The tag builds another PDF than the one read

- **WHEN** `release-assets` runs on a checkout of the tag and its PDF's SHA-256 differs from the `[[release]]` entry's
- **THEN** it stops with both hashes and builds no attachment.
