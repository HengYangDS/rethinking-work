# Tasks

Scope: the lead-in rule's reading of the state, and the specimen that holds it. New scope enters as a task here before
it is worked.

## 1. Rule and specimen

- [x] 1.1 The lead-in rule reads the state through a context that holds the paragraph's text pieces; done when
      `publication/layout/style.typ` holds the rule and the edition builds with every text line where it was.
- [x] 1.2 A specimen holds a lead-in under a heading that links to the block it introduces; done when the specimen
      compiles without a warning with the rule and gives the convergence warning with the rule as it was.
- [x] 1.3 The changelog records the change; done when the light checks pass.

## 2. Verification

- [x] 2.1 The layout tests pass on the lane's head; done when `tests/test_layout.py` passes in a host ticket.
- [x] 2.2 A reviewer that has not seen the change reviews all of it; done when each finding is answered in the code
      or in the design.

The full proof runs once, on the archive head, as the landing procedure orders.
