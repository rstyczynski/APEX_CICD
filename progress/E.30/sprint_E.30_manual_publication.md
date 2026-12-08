# E.30 manual publication

## Current execution edition

The completed guide is available in [CLI mode](https://rstyczynski.github.io/APEX_CICD/training/foundation/branch-and-release-workflow/?mode=cli) and [VS Code mode](https://rstyczynski.github.io/APEX_CICD/training/foundation/branch-and-release-workflow/?mode=vscode). The existing [E.30 alias](https://rstyczynski.github.io/APEX_CICD/training/e30/) remains supported. The [series index](https://rstyczynski.github.io/APEX_CICD/training/foundation/) lists the four manuals in order, labels E.30 Execution and handover edition, and links both modes. Existing source-repository README links to /training/ are supported by a small static redirect to this canonical index.

The [title update](https://github.com/rstyczynski/APEX_CICD/actions/runs/48074460935) published **Partner branches and releases** in the index, manual heading and browser tab at commit `c068fd775788c22c8a70a6488598c1a5e56f9996`. The updated HTML preserves all chapter anchors, and Chrome verified all seven legacy chapter links in both modes on both E.30 addresses.

## Verification and revisions

Revisionce094bc4f80c2f043c5be962a11ea8697dfb2d92 passed97 live resource byte comparisons and native Chrome inspection of all eight series mode links and their backlinks. The completed manual supersedes preparation, while historical synthetic rehearsal receipts remain explicitly historical. The initial push was safely refused because gh-pages advanced; newer shared index/manual history was merged without force or overwriting prior manuals.

SRS FR-18 was added during final reconciliation. The E.30 chapter controls were introduced in the subsequent publication history beginning at54b6f54e1ae826c61d94b698daf4f8501ac42c63 and are retained through newer shared title/icon updates. [All38 native chapter/mode checks](tests/chapter-copy-links.json) pass: nineteen chapters in each mode,37 actual Clipboard API successes and one exact manual-copy prompt. Actual copied CLI and switched VS Code URLs open in fresh tabs at the correct anchors and modes. The fallback is recorded separately rather than counted as a Clipboard API success. Local controls were also checked before live qualification.

The [current byte receipt](tests/publication-resources.json) records the verified final publication revision and every reviewed resource hash. [Series browser review](tests/series-browser-review.json) records actual followed links; [illustrated operation coverage](tests/fr14-walkthrough-coverage.json) records local/published step-and-image checks. Later evidence/deck-only publication updates preserve the already tested chapter implementation; final live byte verification is repeated after those updates. The [handover](sprint_E.30_handover.md), [gallery](screenshots/index.html) and [archive](chat/index.html) retain the current outcome and limits.

## Final handover publication

Pages revision46630dad0c6a4183c213a17525ca9edb47584aa6 is deployed by successful run48070582566. The final live check passes124 exact resource comparisons, including both31-slide deck downloads and all53 gallery captures. Existing prior manuals and concurrent shared index improvements are preserved. The legacy `/training/` route now redirects to the canonical Foundation index so both source README links resolve. [Current exact-byte receipt](tests/publication-resources.json). Later evidence-only bookkeeping can advance Pages without changing the qualified lesson or deck.

The closure-bookkeeping publication is `9b6aa49f2f0d5699f2967b632e017bcdba1d0ebe`, deployed successfully by GitHub Pages run48071483847. The final live check passes132 resources, adding the published requirement checklist, closure, completion report and audit in both aliases. The actual native Chrome redirect from `/training/` reaches the Foundation index and its eight mode links. The lesson/deck bytes are unchanged by this evidence update.
