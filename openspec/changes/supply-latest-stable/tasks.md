# Tasks

## 1. Supply

- [x] 1.1 Move the Mise pins (DuckDB, oasdiff, Vale, uv), remove the unused CUE pin and lock them; done when
      `mise lock` has checked every target and `mise install` installs them.
- [x] 1.2 Upgrade `uv.lock`; done when `uv lock --upgrade` resolves within the release age.
- [x] 1.3 Record the moves under Changed in the Changelog's Unreleased section; done when the format check passes.
- [x] 1.4 Name oasdiff 1.41 in the book's tool map; done when the cell matches the pin.

## 2. Verification

- [x] 2.1 The readiness gates pass on the new versions; done when `check.py` passes at the commit (all twelve at
      `afcb538`, `supply-latest-stable/lane/commit-1.log`).
- [ ] 2.2 The full proof passes on the lane's final head in a host ticket.
