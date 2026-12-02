## ADDED Requirements

### Requirement: Openly licensed faces from pinned archives

Every face the layout declares SHALL be under an open font licence and SHALL be built into the locked Typst or taken
from a font archive that the publication supply pins by its address and SHA-256, with the SHA-256 of each face taken
from it. The supply task SHALL supply every archive the supply names and SHALL fail when a listed face is missing from
its archive or does not match its checksum.

#### Scenario: A runner without the faces builds the edition

- **WHEN** a macOS runner whose system holds none of the body faces runs the supply task and then the publication build
- **THEN** the PDF embeds only the declared faces, and the rights notice names a source and an open licence for each.

#### Scenario: An archive changes upstream

- **WHEN** a font archive at its pinned address no longer matches its checksum
- **THEN** the supply task fails before it installs any face from that archive.
