# Tasks

## 1. Supply

- [x] 1.1 Move the Mise pins (DuckDB, oasdiff, CUE, Vale, uv) and lock them; done when `mise lock` has checked every
      target and `mise install` installs them.
- [x] 1.2 Upgrade `uv.lock`; done when `uv lock --upgrade` resolves within the release age.
- [x] 1.3 Record the moves under Changed in the Changelog's Unreleased section; done when the format check passes.

## 2. Verification

- [ ] 2.1 The readiness gates pass on the new versions; done when `check.py` passes at the commit.
- [ ] 2.2 The full proof passes on the archive head in a host ticket.
