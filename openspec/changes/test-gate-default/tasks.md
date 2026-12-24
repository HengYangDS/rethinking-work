# Tasks: let the test gate take ETHOS's default hang guard

Scope: the guard in `.ethos/profile.toml` and one entry of `CHANGELOG.md`. Landing, publication and the lane's
retirement follow the archive as workflow.

- [ ] 1.1 Remove the test gate's `timeout_seconds` and state in the comment that ETHOS's default applies; done when
      `tests/test_profile.py` passes and the proof reports the gate under the default limit.
- [ ] 1.2 Replace the Unreleased entry on the 300-second guard in `CHANGELOG.md`; done when the light gates pass.
- [ ] 1.3 Run one independent review whose manifest lists both files, and answer its findings in `design.md`.
