# Tasks: shorten the publication tests

Scope: `tests/` and the gate's comment in `.ethos/profile.toml`. New scope enters as a task here before it is worked.
Landing, publication and the lane's retirement follow the archive as workflow.

## 1. Changes, each measured by itself

- [x] 1.1 Compile the layout specimens with system fonts ignored; done when the specimens' tests pass and take less time.
- [x] 1.2 Make the record tests' scratch repository once per class; done when those tests pass and take less time.
- [x] 1.3 Start the supply tests' stand-in fetch without site packages; done when those tests pass and take less time.
- [x] 1.4 Start the book's compile and evaluation at the start of a run that needs them; done when the whole run passes,
      a run of an unrelated file starts neither, and a run that stops early leaves no process and no folder.
- [x] 1.5 Shorten the model ruler's timeout case from 1 second to 0.2, against a stand-in host that sleeps 5; done when
      the case passes.

## 2. Verify

- [x] 2.1 Compare the whole run with the baseline; done when the same tests and subtests pass, the coverage of
      `publication/` and `exercises/` is not lower, and `design.md` records both times.
- [x] 2.2 Bring `tests/README.md`, `CHANGELOG.md` and the gate's comment in `.ethos/profile.toml` up to date; done when the light gates
      pass.
- [x] 2.3 Run one independent review whose manifest lists the changed tests, and answer its findings in `design.md`.
