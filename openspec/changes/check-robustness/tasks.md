# Tasks

## 1. Both checks report instead of raising

- [x] 1.1 The portable-inputs check reads bytes; done when every file under the four roots is searched for `/Users/<name>/` and `/private/tmp/` without a decode step, so a binary input yields the rule's finding. Evidence: `build/evidence/check-robustness-20261215/portable-inputs-probe.txt` — a 37-byte PNG holding a host path raises `UnicodeDecodeError` read as text and matches as bytes.
- [x] 1.2 The release writer refuses a record whose review has no time of reading; done when `tests/test_record.py` holds a case where such a record makes the writer exit 2 and leave the record unchanged, and the module's docstring lists the refusal with the others. Evidence: the new case passes in the lane's 6-case run and fails with `KeyError: 'read'` when the guard is removed.

## 2. Proof

- [x] 2.1 The full proof passes on the lane's head; done when the proof reports pass and its behaviour gate ran the whole suite. Evidence: `build/evidence/check-robustness-20261215/proof-9d13e70.out` — verdict pass at 9d13e70, every gate passing, the behaviour gate exiting 0 in 28.6 s.
