# Design

## Context

The front page already sends a reader who finds an error to the issue page and asks for the version and the page;
`tests/test_front_door.py` holds the issue link but nothing of what the route collects. GitHub's private
vulnerability reporting is enabled on the repository (read 2026-12-13 through `gh api
repos/HengYangDS/rethinking-work/private-vulnerability-reporting`: `{"enabled": true}`). `.github/workflows/verify.yml`
runs on `push` and `pull_request` with `contents: read` and reads no secret. ETHOS's own repository keeps `SECURITY.md`
at its root and a template under `.github/ISSUE_TEMPLATE/`.

## Goals / Non-Goals

**Goals:**

- One structured errata route whose required fields carry the edition's version and page.
- One stated private route for a security report, with scope and limits read from this repository's jobs.

**Non-Goals:**

- A pull-request template, a second issue form, a change to the repository's GitHub settings, a `security.txt`, and
  any change to the book, the edition or the release flow.

## Decisions

- An issue form, not a Markdown template. A form can require a field; a template can only ask. The ids are `version`
  and `page`, and the descriptions name the cover and the PDF's file name, the places the front page already names.
- `SECURITY.md` follows ETHOS's own file in shape — route, examples, documented limits, one maintainer — because the
  two repositories share one maintainer and draw the same line between a documented limit and a vulnerability; the
  examples are written for this repository's surfaces: jobs, release bytes and credentials.
- The check lives in `tests/test_front_door.py`, the module that already owns the reader section. It reads the form's
  blocks by id and asserts `required: true` on `version` and `page`. It holds structure, the ids and the required
  flags, never the form's prose.
- The front page's errata row names the form, so a reader is told which one to choose, and keeps the version and page
  the form collects.

## Risks / Trade-offs

- GitHub, not this repository, parses the form's YAML; a key outside the documented schema fails at the forge. The form
  uses documented keys only, and the first workflow run and the public new-issue page are that acceptance.
- The check pins two ids. Renaming one field alone fails it; renaming the route deliberately changes the requirement
  too.
- A security route on a repository whose main artefact is a book is proportionate to hosted jobs and published files,
  and costs one file.
