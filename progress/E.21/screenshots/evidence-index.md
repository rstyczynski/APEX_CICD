# E.21 screenshot evidence index

[Offline gallery](index.html). Captures are chronological observations, not substitutes for native tests. Images01/02 are native Chrome application-window captures from a separate single-tab task window. The browser host was unavailable. Later native Chrome and Safari capture returned cgWindowNotFound, so further authenticated click-by-click screenshots could not be captured. The supported alternative was an isolated GitHub-hosted Playwright browser test, separate from the user's computer. It captures real public GitHub pages at1600×1000 and tests the actual offline gallery. Public pages omit authenticated merge controls; captions do not claim those controls are visible. No mock UI or generated application imagery is used. Gaps in the native interaction sequence remain explicit rather than reconstructed.

Each full-resolution capture was inspected directly. Slides use deterministic crops of02/05 to enlarge relevant checks/status and preserve the original images. Those derivatives are [failure crop](02-failure-slide-crop.png) and [bulk crop](05-bulk-slide-crop.png), not new observations. Final slide renders are inspected at1280×720. Initial gallery navigation was exercised in actual Chromium by run46694918015; final gallery repeat is recorded separately before handover. Local link validation checks all referenced image and evidence files.

## 01: Hosted bulk validation starts

[Full-resolution capture](01-hosted-bulk-starting.png). Opening the dedicated E.21 Actions page shows the real manually dispatched bulk run. Observed: Run 46684381230 is in progress. This starting capture establishes no test success. Applicable requirement: PBI-089 AC-19 and AC-20. [Associated record](../tests/hosted-pilot-bulk/evidence.json).

## 02: E.5 assertion failure prevents merge

[Full-resolution capture](02-e5-failed-testing-blocked-merge.png). The actual PR screen shows failed native validation and required Testing checks after the trimming mutation. Observed: Merge pull request is disabled. A separate ordinary CLI merge attempt also returned nonzero. The native backing image had blank padding beyond the application and was cropped to its observed 1462 × 949 window bounds. Applicable requirement: PBI-089 AC-16 and AC-20. [Associated record](../tests/pr1-blocked-merge.log).

## 03: Public E.5 failure PR

[Full-resolution capture](03-public-e5-failure-pr.png). Actual 1600 × 1000 Chromium viewport from isolated hosted browser run 46694918015; captured before corrective merges. Observed: The original one-commit trimming mutation is visible with its failed commit check. Public view does not expose authenticated merge controls. Applicable requirement: PBI-089 AC-14, AC-19 and AC-20. [Associated record](../tests/ui-first/observations.json).

## 04: Public E.6 failure PR

[Full-resolution capture](04-public-e6-failure-pr.png). Actual 1600 × 1000 Chromium viewport from isolated hosted browser run 46694918015; captured before corrective merges. Observed: The original E.6 message mutation and failed commit check are visible. Native assertion results are retained separately. Applicable requirement: PBI-089 AC-14, AC-19 and AC-20. [Associated record](../tests/ui-first/observations.json).

## 05: Authenticated bulk workflow succeeds

[Full-resolution capture](05-authenticated-bulk-success.png). Actual 1600 × 1000 Chromium viewport from isolated hosted browser run 46694918015; captured before corrective merges. Observed: Run 46693674913 shows successful native execution and Testing. Native release qualification is correctly skipped for this integration candidate. Applicable requirement: PBI-089 AC-14, AC-19 and AC-20. [Associated record](../tests/ui-first/observations.json).

## 06: E.5 correction merges after fresh checks

[Full-resolution capture](06-e5-correction-merged.png). Actual 1600 × 1000 public Chromium viewport from hosted browser run46701252902. Observed: The actual public PR shows the failed original commit, corrected green commit and merged result09582b5. This later observation records the outcome, not the earlier merge click. Applicable requirement: PBI-089 AC-16, AC-17, AC-20. [Associated record](../tests/ui-release-start/observations.json).

## 07: E.6 correction and updated base merge

[Full-resolution capture](07-e6-updated-base-merged.png). Actual 1600 × 1000 public Chromium viewport from hosted browser run46701252902. Observed: The public PR shows the original failure, correction, updated-base commit26eb946 and merge594eaab after checks passed. Applicable requirement: PBI-089 AC-16, AC-17, AC-20. [Associated record](../tests/ui-release-start/observations.json).

## 08: Release PR validation starts

[Full-resolution capture](08-release-pr-validation-starts.png). Actual 1600 × 1000 public Chromium viewport from hosted browser run46701252902. Observed: Actual release run46700946640 is in progress. Native candidate execution has started; native release qualification and Testing have not passed at this capture. Applicable requirement: PBI-089 AC-16, AC-17, AC-20. [Associated record](../tests/ui-release-start/observations.json).

## Capture limitations

Some intermediate native test actions and recovery clicks lack application-window screenshots because the native host could no longer resolve the target window. Their actual native reports, GitHub run metadata and ordinary merge refusals remain functional evidence. Later merged-PR captures record later public states only. The starting release UI also contains a service notice about a future public pull_request_target policy change; it is not a failed test or evidence of future execution permission. Current execution receipts establish current behavior, and future platform execution policy must be checked before later replay.
