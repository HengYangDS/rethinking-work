## 1. Layout helpers

- [x] 1.1 Restructure `show par` so a paragraph that opens inside an element with an opening mark takes the half cell
      first and then runs the same lead-in and state logic as other prose. Complete when the page-height specimen
      with a bold opening-mark lead-in finds no page where it stands without its block and steps as a paragraph.
- [x] 1.2 Keep the paragraph directly before a chapter's closing with the closing block, and no other. Complete
      when the page-height specimen finds no page where the closing stands without that paragraph, the paragraph
      keeps its step, a block between them leaves it in place, and an opening-mark paragraph before the closing
      stays with it.
- [x] 1.3 Refuse a column heading or footer cell as a `tabref` row, require `figref` to mark one image figure, and
      fail `book-index` when a subentry's parent entry has no sort key. Complete when each new specimen fails on
      the old helper and passes on the new one.
- [x] 1.4 Correct the `chapref` comment to name `chaprun` and its output `第九、十章`. Complete when the comment
      reads so.

## 2. Hermes walkthrough

- [x] 2.1 State the gateway precondition before the card is created, the cron-job step before the real dispatch and
      the gateway check after the exercise; list the events as recorded, `completed` before `worker_result`. Complete
      when the passage names `hermes cron status`, `hermes gateway stop`, `hermes cron list`, `hermes cron pause`,
      `hermes cron remove` and `hermes cron resume`, and the event sentence agrees with itself.

## 3. Model ruler

- [x] 3.1 Refuse a symbolic-link `runs` folder before removing or writing anything. Complete when a new case exits
      2 with no host call, leaves a sentinel `.sql` in the target and writes no `results.tsv`, and the case fails on
      the old code.
- [x] 3.2 State the refusal in the ruler's README. Complete when the README says so.

## 4. Specifications

- [x] 4.1 Update the `layout`, `manuscript-structure` and `reader-exercises` deltas for the behaviour above.
      Complete when `openspec validate --strict` passes.

## 5. Acceptance and proof

- [ ] 5.1 Build the edition, check its page count against the ceiling and run the page diagnostics, and record the
      reading and commands reviews in `publication/acceptance/reviews.toml`. Complete when the records pass
      `tests/test_acceptance.py` and the page report shows no layout rule broken.
- [ ] 5.2 Have the whole change reviewed by a reader that has not seen it, and answer each finding. Complete when
      every finding has its answer.
- [ ] 5.3 Run the full proof on the head through host admission. Complete when every gate passes.
