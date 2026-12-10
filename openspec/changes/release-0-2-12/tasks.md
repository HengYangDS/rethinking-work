# Tasks

Scope: release 0.2.12 from the head that lands the work since 0.2.11.

## 1. Version

- [x] 1.1 Set `VERSION` to 0.2.12 and move the Changelog's Unreleased entries under `[0.2.12]` dated the tag's day;
      done when the light gates pass.
- [x] 1.2 The commands reviewer reads the cover, the edition line, the colophon and the printed blocks in the release
      PDF of this head, and the reading is recorded as the `[[release]]` entry; done when `tests/test_acceptance.py`
      passes.
- [x] 1.3 The archive's reader note names where the third-party licences are printed in this edition; done when the
      note and the colophon of the release PDF name the same page.

## 2. Error rate

- [x] 2.1 A sample of at least 100,000 consecutive layout characters of the base's text, with the cover, title page,
      copyright page and contents, counts no more than one error per 10,000 characters by the classes of CY/T 266, and
      every error it finds is corrected with its kind across the book; done when the sample's result and the corrections
      are recorded in the commit that closes this task (`run-ea121de`: 51 pages 47-97, 100,878 layout characters, two
      counted places at 0.2 points, 0.02 per 10,000; the nine places of the coverage reading corrected in 8e1508b).
