## 1. The fixes

- [x] 1.1 Fix the prose check's skip pattern and the three word rules, with their cases. Complete when the Vale cases
      pass, the new sample-box case fails under the old configuration, and the book and `diagrams/` pass.
- [x] 1.2 Keep a week range with its unit and find a lead-in after a quote run, with a specimen test each. Complete
      when both tests pass and each fails without its fix.
- [x] 1.3 Fit figure 7 to the text block, with a test over every diagram. Complete when the test passes and fails on
      the old figure.
- [x] 1.4 Correct the coverage omit, test the release hash check, remove the two unread declarations and resolve the
      PDF tools once. Complete when the edition archive test passes and fails with the comparison inverted.
- [x] 1.5 Give the reading-paths table the column widths that keep the book at 200 pages with the week rule.
      Complete when a build has 200 pages and no line of the table holds one character, by the rule of task 1.6.
- [x] 1.6 Find a character alone under a line that begins with a hanging opening mark, with a case. Complete when the
      case passes, fails without the change, and the rule finds 读） on page 180 of the b9aa0b4 build.

## 2. Verify

- [x] 2.1 Have the whole change reviewed by a reader that has not seen it, and answer each finding. Complete when
      every finding has its answer.
- [x] 2.2 Have the changed table read and the new `book/` tree's commands reviewed by a reader who did not write the
      change, and record both. Complete when `tests/test_acceptance.py` passes with the recorded entries.
- [ ] 2.3 Run the full proof on the head through host admission. Complete when every gate passes.
