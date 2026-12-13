## ADDED Requirements

### Requirement: An error report carries the edition's version and page

The repository SHALL offer a structured route for reporting an error in a released edition that requires the
edition's version and the number of the page. A check SHALL fail, naming the field and the form, when that route stops
requiring either.

#### Scenario: The route stops requiring a field

- **WHEN** the errata form's required fields no longer include the edition's version or the page
- **THEN** the check fails and names that field and the form.

#### Scenario: A reader reports an error

- **WHEN** a reader opens the issue page from the front page's errata route
- **THEN** the errata form asks for the edition's version, the page, the text as printed and the correction before the
  report can be sent.
