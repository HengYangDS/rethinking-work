## Context

See [proposal.md](proposal.md). `tests/edition.py` builds the book once per process: a compile and an evaluation side by
side, about 11 seconds, started by the first check that needs them. The tests that run before that check take longer
than the build does.

## Goals / Non-Goals

**Goals:**

- Take the avoidable waits out of the test gate, each change measured by itself against the same command.

**Non-Goals:**

- Dropping, merging or weakening a test, or raising the guard.
- Running tests in parallel processes. It needs a new dependency (`pytest-xdist`) and a rule that keeps the edition's
  checks in one process; it stays open if the gate comes near the guard again.

## Decisions

- **`tests/conftest.py` starts the build once pytest has collected the run**, and only when a collected test is an
  `edition.Edition`, so a run of one unrelated file compiles nothing. Run without pytest, `build()` starts it itself.
- **The evaluation writes to a file, as the compile's messages do**, so neither can block on a full pipe while no one
  reads.
- **One layout's CPU time is still the evaluation's own.** A finished child enters the process's children's time when it
  is reaped, and `build()` reaps the evaluation between two readings with nothing else between them.
- **The minute's limit is on the run, not on the wait.** Each process has a timer that ends it at the limit, whether or not a
  check waits for it, and one that ended in time is accepted however late it is collected. The timer signals the process
  itself: `Popen.kill` reaps an ended process first, and its CPU time would then count before `build()` reads it.
- **System fonts off in the specimens.** All 24 specimens were compiled both ways: the messages, the faces and every
  printed box are the same. A family that Typst cannot find is a compiler
  warning, which fails the specimen; a copy on the host no longer hides it.
- **`python -S` for the stand-in fetch.** It imports the standard library alone; the product under test starts as
  before.

## Risks / Trade-offs

- [A run that stops before it needs the build leaves two processes] → they are killed and their folder removed at
  exit.
- [The build now competes with the first tests for CPU] → on a host with few cores the gain is smaller; the hosted run
  shows it.

## Measurements

Under one host ticket on 2026-12-23, the whole suite as the proof runs it, before (`2de20285`) and after alternately:

| Run | Before, wall | After, wall | Before, CPU | After, CPU |
| --- | ------------ | ----------- | ----------- | ---------- |
| 1   | 86.9 s       | 64.3 s      | 104.4 s     | 95.0 s     |
| 2   | 77.2 s       | 64.0 s      | 99.4 s      | 92.5 s     |

The same 319 tests and 977 subtests pass on both sides. The coverage of every file under `publication/` and `exercises/`
is the same, line and branch; only the test files' own figures differ. The timeout case (1.5) was changed after these
runs. By module, the second pair: `test_layout` 16.7 to 6.1 s, `test_layout_helpers` 11.7 to 8.7, `test_record` 9.1 to 5.1,
`test_supply` 7.7 to 6.7; the untouched `test_diagnostics` and `test_model_ruler`, which now run beside the build, took 6.7 to
8.9 and 8.8 to 10.2.

Tried and not taken: coverage costs about 7 of the 77 seconds and already uses its fastest core, so it stays as it is.

## Review

An independent ocr review of `2de20285..8df5aeb7` (provider ucloud-gpt, model gpt-6.3-astra; its manifest lists every
changed test, the README, the changelog and the profile) reported four findings. All were right and are answered in the
commit that carries this section:

1. The README promised that every missing face fails a specimen; a missing weight of a present family does not. It now
   names the family and the warning.
2. `pytest --collect-only` started the build; the hook returns first.
3. A second process that failed to launch left the first running until the interpreter's exit; `launch` ends it at once
   (`test_a_launch_that_fails_ends_what_it_started`).
4. The limit bounded the wait and not the run, so a build that ended late was accepted; the timer above ends it
   (`test_a_command_still_running_at_the_limit_is_ended_though_no_check_waits` and
   `test_a_command_that_ended_in_time_is_collected_after_the_limit_with_its_cpu_time`).

Two further reviews read the answers (`8df5aeb7..f886d041`, `f886d041..54f93ae3`) and reported six more points. Five were
about one timer shared by both processes: what it covered while they were being launched, and one ended process keeping
the other from its limit. Each process now has a timer of its own, started right after it, which leaves none of those
cases. Both tests of the limit wait for a bounded time and reap nothing. A last review of the whole change
(`2de20285..8aafaf3d`) asked for two things: the README's words on a missing family, and that a timer never signal a
process number that was given away. `collect` and `stop` now retire the timer before they reap.

The review of that answer (`8aafaf3d..3c2da8ac`) had one point, not taken: an interrupt that lands between a timer's start
and its registration, in a caller that catches it and goes on. pytest ends the run on an interrupt, `conftest.py`
does not catch one, and the timer's thread ends with the interpreter.
