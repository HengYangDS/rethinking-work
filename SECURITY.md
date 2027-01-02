# Security

Report a vulnerability in this repository privately, through GitHub's private vulnerability reporting: open the
repository's **Security** tab and choose **Report a vulnerability**. Do not open a public issue or pull request for it.
An error in the book's text is not a vulnerability; the issue page's errata form is its route.

Examples of what to report, a way to:

- make a verification or publication job run code that the repository does not declare;
- make a build read a file or credential it is not given, or write one outside the build's own output;
- have a release page serve a file whose bytes differ from the SHA-256 list beside it;
- expose a credential in the repository, its history or a job's output.

These are documented limits, not vulnerabilities:

- The jobs are granted `contents: read` and no secret; a pull request from a fork runs with the same read-only token.
- The Mise-locked tools, the Typst packages, the fonts and the Python lock are pinned by exact version and
  checksum; a defect inside one of them is its publisher's to fix, though a way to make this build use an unpinned
  one is a report. Poppler is not pinned: [publication/brewfile](publication/brewfile) requests it from Homebrew
  without a version, and the CI Linux guest takes it from its system `poppler-utils` package. The hosted runner's
  own tools (`tar`, `gzip`, `shasum`, `sed`) are not pinned either.
- The release page's archive, and the PDF and practice pack it holds, are static files. A reader's viewer, machine
  or exercise environment is outside this policy unless a file of this repository causes the problem.

This repository has one maintainer, so a report is handled on a best-effort basis with no fixed response time. A fix
ships in a new version whose notes name it; earlier versions are not patched.
