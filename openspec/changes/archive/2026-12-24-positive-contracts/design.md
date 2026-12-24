## Context

See [proposal.md](proposal.md). The contract asks a test to assert the complete accepted set by equality, or to name the
refused input where the product reads it. The four tests each had an `assertIn` of a fragment beside an `assertNotIn` of
the string that gluing two lines would make; the second told what must not happen but not what the output is.

## Goals / Non-Goals

**Goals:**

- State each of the four as an equality with its whole output, keeping every refusal the tests already check.

**Non-Goals:**

- Changing product behaviour or widening the four tests beyond what they now check.

## Decisions

- `tests/test_diagnostics_ledger.py`: the chapter lines of the slack frame equal the one chapter's complete line.
- `tests/test_model_ruler.py`: the whole frame equals the two briefs' summary lines.
- `tests/test_record_edges.py` and `tests/test_supply.py`: the evidence equals the complete text, so the joined-stream
  error could not pass.
- `AGENTS.md`: the first paragraph is the standard entry word for word.

## Risks / Trade-offs

- [An equality on a whole frame fails when a header changes] → the frame is the command's contract, so a change to it is
  what the test should catch.

## Review

An independent ocr review of `eb1dafc7..f22d55f1` (provider ucloud-gpt, model gpt-6.3-astra) covered
`AGENTS.md` and the four test files, as its manifest lists, and reported no finding.
