# Design

## Context

Both checks are guards whose input is the thing they describe. The portable-inputs check holds that publication inputs carry no absolute host path, and today it can read only files that decode as UTF-8. The release writer holds that a release keeps the reviews read from the earliest review of the head's `book/` tree, and today it assumes every review in the record has the time of reading that bound is computed from. In each, the input that is not what the guard expects stops the guard with an exception instead of its own finding. The proposal states the motivation.

## Goals / Non-Goals

**Goals:**

- Each guard reports its finding through the path its module already uses: an assertion message for the check, `refuse()`'s exit 2 for the writer.
- No input that passes today changes its outcome.

**Non-Goals:**

- Validating the record's every declared field in the writer; `tests/test_acceptance.py` owns that.
- Changing what the portable-inputs rule accepts, or what a release keeps.
- Any reader-facing text, page count or version.

## Decisions

- **The check reads bytes.** Bytes are the form in which the rule is decidable for every input: a pattern of host paths matches in a figure or a font as it does in prose, and no decode step stands between the file and the finding. Skipping files that do not decode would leave a host path in a binary unreported; decoding with replacement would silently change what was searched. The platform already supplies the bytes, so this removes a step rather than adding one.
- **The refusal sits in `release()`, not in `entries()`.** `entries()` is the reader both commands share, and only the release bound depends on the time of reading. Locating the guard where it is needed keeps it a precondition of the two comparisons `release()` performs, rather than a second declaration of each kind's fields beside `tests/test_acceptance.py`'s.
- **Authority stays where it is.** `tests/test_acceptance.py` and the record's header own what an entry holds; the writer's guard names only what it cannot proceed without. The requirement that a record hold its declared fields is restated in this change's spec delta with both of its cases.

## Risks / Trade-offs

- A record with a review lacking a time of reading could not be released before this change either; the difference is the failure mode, exit 2 with a reason instead of a traceback. Nothing that succeeded stops succeeding.
- Byte matching finds a path as the platform writes it, in the bytes any editor produces. A path spelled in another encoding would not match — the text form could not read such a file at all, so the reach of the rule does not shrink.
