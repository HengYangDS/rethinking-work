## Context

The faces were chosen by a trial on 2026-12-01 (`build/evidence/repo-benchmark-20261201/licence-and-faces.md`): each
variant changed only `body-faces` on `dev` `3842c47` and was built and measured against the base. Noto Serif CJK SC set
every line where Songti SC did; of the open Latin faces, the serif's own Latin added four pages, and Charis, SIL's open
release of the Charter design, reflowed the fewest pages. The owner left the choice of faces to the editor (O246).

## Goals / Non-Goals

**Goals:**

- The PDF embeds only openly licensed faces, and the rights notice names a source and a licence for each.
- Every runner builds the edition from faces pinned by checksum.
- The edition keeps its pages and passes the layout rules in the new faces.

**Non-Goals:**

- No change to the sans, code or symbol faces, to the type sizes or to the leading.
- The build does not yet ignore the host's own fonts (decision 4).

## Decisions

1. **Noto Serif CJK SC 2.003 and Charis 7.000.** The trial's figures decide: Noto Serif left the page ledger unchanged,
   and Charis reflowed fewer pages than Libertinus, STIX Two or PT Serif and opened fewer lines. Both come from
   maintained releases under SIL OFL 1.1, the licence of the sans face already supplied.
2. **The supply names its archives by three manifests each.** `<name>.url` holds the address, `ci-<name>.sha256` the
   archive's place and checksum, `<name>-faces.sha256` the faces taken from it; `ci-supply` reads every `*.url`. A face
   is taken by its file name wherever the archive keeps it, and only when the name occurs once, because the Noto Serif
   archive keeps its faces in `OTF/SimplifiedChinese/` and Charis's in `Charis-7.000/`, while Noto Sans's are at the
   root. Adding a face is adding three files; Noto Sans CJK SC keeps its manifests, which already follow the form.
3. **The brewfile does not gain the font casks.** `ci-supply` installs the brewfile on runners, and a font cask writes
   into the account's font folder, which the runner-supply requirement forbids. A contributor installs the casks
   (`font-noto-serif-cjk-sc`, `font-charis`) or runs `ci-supply`; the README's table says so.
4. **The host's fonts stay visible to Typst.** Compiling with `--ignore-system-fonts` would make every build read only
   pinned faces, but every local build would then need `ci-supply` first. Where that extension would join: the
   justfile's `typst` calls and the tests' compile. Until then, another release of a face installed on a host can
   change wrapping, as the README states.
5. **The two faults the new faces open are cleared at their place.** The table of appendix D leaves 「量）」 alone in
   the cell 「1 + 1（轻量）」, and the sentence on the pack's tools opens a justified line before 「DuckDB」. Measured in
   the lane (`committee-structure/body-faces/lane/variants-1.out`, `variants-2.out`): moving 0.01 of the first column's
   share to the third clears the cell and changes no other line's fault; a wider third column taken from the fourth or
   the second leaves single characters elsewhere. Three rewordings of the sentence each clear the line. Its two
   readers first chose 「机器上须先装好」, which opened the line again, and then, from four measured wordings,
   「须已在机器上装好」 for 「机器上须已安装」, which clears it (`lane/variants-3.out`, `variants-4.out`;
   `committee-structure/body-faces/review/readers-exchange.md`).
6. **The rights notice drops the Apple faces and the emoji face.** The lane's PDF embeds Charis, Noto Serif and Sans CJK
   SC, DejaVu Sans Mono and Libertinus Serif only (`pdffonts`); no emoji face is embedded, so the row that named one
   goes. The notice states what OFL 1.1 says of a document made with its fonts, as a note on the licence's text.

## Risks / Trade-offs

- A hosted runner fetches both archives on every job (138.6 MB and 10.5 MB); the download path of `ci-supply` is first
  exercised on such a runner after the landing. On this host the present path was read (every archive's faces present)
  and each listed face was found once in its unpacked archive.
- The faces change on every page. Every page was looked at in the head's faces (task 2.2,
  `committee-structure/body-faces/look/findings.md`): no fault of a face. The readers' recurring item, commas and colons
  that look narrow, is the compositor compressing full-width marks to justify a line; the base build compresses the same
  marks in the same lines, and Noto's compressed comma reads more like a Latin one than Songti's. Limiting that
  compression is a book-wide setting left to a later Change, with the break after the en dash of 「S04–S06」 (p. 101),
  found the same way.
