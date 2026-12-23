# Tasks: raise the test gate's hang guard

Scope: the guard in `.ethos/profile.toml` and two entries of `CHANGELOG.md`. Landing, publication and the lane's retirement
follow the archive as workflow.

- [ ] 1.1 Set the guard to 300 seconds and give its reason in the comment; done when `tests/test_profile.py` passes and the
      proof runs the gate under that limit.
- [ ] 1.2 Record the guard in `CHANGELOG.md` and limit the entry on the tests' time to the machine it was measured on; done
      when the light gates pass.
- [ ] 1.3 Run one independent review whose manifest lists both files, and answer its findings in `design.md`.
