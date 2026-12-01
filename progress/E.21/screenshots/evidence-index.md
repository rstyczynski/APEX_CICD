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

## 09: Release native qualification and Testing succeed

[Actual full viewport](09-release-native-and-testing-success.png) from browser run46704227520 shows all three jobs green for release run46700946640 after completion. Applicable AC-14/16/17/20. [Observation metadata](../tests/ui-release-success/observations.json), [native evidence](../tests/authenticated-release/evidence.json) and [retained rows](../tests/native-release/retained-after-final-tests.txt) distinguish visible workflow status from functional proof. The actual workflow duration16m33s includes setup and multiple jobs and is not an isolated benchmark. [Slide crop](09-release-slide-crop.png) enlarges status and all three job names without altering content.

## Nine-capture offline gallery verification (before native PowerPoint review)

Actual hosted browser run46705014127 at companion source1d21d8f renders the then-current nine-capture gallery from identical HTML bytes. All images decode and real Next/Previous/Full resolution navigation succeeds. [Overview](validation-final/gallery-overview.png), [Next interaction](validation-final/gallery-next.png), [Full-resolution opening](validation-final/gallery-full-resolution.png), [actual browser observations](validation-final/observations.json) and [HTML identity receipt](../tests/gallery-verification.json) preserve the checks. Final local link/anchor validation separately checks every image/evidence destination in the progress checkout.

## Native PowerPoint observations

Direct application-window capture subsequently worked for Microsoft PowerPoint. This does not resolve the earlier Chrome/Safari window-capture gaps. No unrelated home/recent-file views are included. The [native review receipt](../tests/deck-validation/native-powerpoint.json) separates representative native rendering from the complete artifact-render review.

### Native PowerPoint opens the 40-slide deck

[Full-resolution capture](10-powerpoint-draft-cover.png). The canonical revision-4 draft opens in Microsoft PowerPoint without a repair prompt. Cover text is unchanged in the final deck. Observed: Native opening and readable cover observed; this capture does not establish review of all slides. Authority: Product Owner handover/screenshot instructions and local P9. [Execution record](../tests/deck-validation/native-powerpoint.json).

### Shared master edit appears on slide 4

[Full-resolution capture](11-powerpoint-shared-master-slide4.png). In a disposable copy, the existing body-master slide-number field was changed to CHECK through native Slide Master controls. Observed: Slide 4 inherits the test-only CHECK label. It wraps in the narrow slide-number frame; this injected label is absent from the delivered deck. Authority: Product Owner handover/screenshot instructions and local P9. [Execution record](../tests/deck-validation/native-powerpoint.json).

### The same master edit appears on slide 5

[Full-resolution capture](12-powerpoint-shared-master-slide5.png). After leaving Slide Master, the second body slide is selected in the same disposable copy. Observed: Slide 5 inherits the same test-only CHECK label, establishing native shared-master editability and inheritance across two slides. Authority: Product Owner handover/screenshot instructions and local P9. [Execution record](../tests/deck-validation/native-powerpoint.json).

### Corrected architecture is readable in PowerPoint

[Full-resolution capture](13-powerpoint-corrected-architecture.png). Revision 5 is opened in native PowerPoint after splitting the SQLcl responsibility label onto two lines. Observed: All four responsibility rows, descriptions and page number are visible without overlap. Authority: Product Owner handover/screenshot instructions and local P9. [Execution record](../tests/deck-validation/native-powerpoint.json).

### Native SQLcl command listing in PowerPoint

[Full-resolution capture](14-powerpoint-native-command-listing.png). The actual revision-5 slide 25 shows the SQLcl commands used by the native workflow. Observed: Export, stage, verify, release and gen-artifact options are legible in Courier. Final revision shortens the title to add right margin; command text remains identical. Authority: Product Owner handover/screenshot instructions and local P9. [Execution record](../tests/deck-validation/native-powerpoint.json).

### Native closing slide in PowerPoint

[Full-resolution capture](15-powerpoint-native-closing.png). The final Q&A slide is selected in the actual 40-slide revision-5 deck. Observed: Closing text and inherited slide number 40 are readable. The deck is closed without saving native-app changes. Authority: Product Owner handover/screenshot instructions and local P9. [Execution record](../tests/deck-validation/native-powerpoint.json).

## Final fifteen-capture gallery verification

Actual hosted browser run46711711516 passes at companion source b445fc9. The offline HTML is byte-identical to this checkout and all fifteen captures decode. Real Next/Previous/Full resolution interactions pass. [Overview](validation-handover/gallery-overview.png), [Next](validation-handover/gallery-next.png), [Full-resolution opening](validation-handover/gallery-full-resolution.png), [observations](validation-handover/observations.json) and [identity receipt](../tests/gallery-verification.json) preserve the final repeat. Authored local links/anchors are checked independently; validation captures are supporting evidence rather than recursively added gallery entries.

## Resumed correction captures

Captures 16–17 record actual public PR5 and native qualification starting states in hosted Chromium run46725191413, with browser viewport 1600×1000 and timestamps in [the observation record](../tests/ui-corrections-start/observations.json). Their criteria are PBI-089 AC-2/10/16/17/19. They do not prove later functional success or authenticated merge controls. The current native CUA attempt returned “The browser access host is unavailable”; no local application capture is claimed. The hosted regression also decoded all existing gallery images and tested Next, Previous and full-resolution links. A repeat will verify the expanded gallery before handover.

Captures18–19 show the actual public PR6 open state and corrected bound validation in progress from [run46733163111](../tests/ui-corrected-release-start/observations.json). The original seventeen-image gallery decoded, and Next/Previous/full-resolution navigation passed in that same browser test. The final expanded gallery is rechecked separately.

Capture20 records all three successful jobs in actual corrected native release46732821126. [Full viewport](20-corrected-native-release-success.png), [presentation crop](20-corrected-native-release-success-detail.png) and [timestamped browser observations](../tests/ui-corrected-release-success/observations.json) retain the context. This functional run is distinct from the later actual-head protection check.

Captures21–22 show actual corrected draft slides37/36 in native Microsoft PowerPoint Slide Show, with only black letterbox bands cropped. [Native receipt](../tests/deck-corrections-native.json) binds the unchanged draft hash and43-slide count. The embedded screenshot renders and both slides are legible. The draft remains a draft pending complete regression/closure; no later final-state observation is invented.

Capture23 preserves the actual PR7 open integration state before promotion. Its browser attempt failed later on PR6 because networkidle did not complete within60seconds; [exact failure](../tests/ui-membership-recovery-failure.log) and [partial observations](../tests/ui-membership-recovery/observations.json) are retained. The capture is valid; that incomplete browser run is not counted as a gallery pass. Navigation now waits for DOM content and a visible heading, followed by actual screenshot/font/image rendering and existing gallery interaction checks.

## Current directory-boundary correction captures

### Directory-boundary correction enters real PR validation

[Full-resolution capture](24-directory-pr9-starting.png). Actual public PR9 viewport1600×1000 captured2026-12-01T21:53:26.320Z by hosted Chromium run46753711596, before integration completed. Observed: The current40-contract correction is open into develop. This starting state does not establish passing checks or merge authority; subsequent integration receipt records success. Applicable authority: PBI-089 AC-2/8/16/19; Product Owner screenshot instructions. [Associated record](../tests/ui-directory-integration/e21-ui-46753711596/observations.json).

### Current release PR10 awaits complete native qualification

[Full-resolution capture](25-directory-pr10-starting.png). Actual public PR10 viewport1600×1000 captured2026-12-01T22:18:39.617Z by hosted Chromium run46757329215. The displayed workflow state is the observed starting/pending state, not final success. Observed: The release combines the corrected develop source into main. Independent base/head/candidate identities and eventual check results are retained separately; public UI supplies no authenticated merge control. Applicable authority: PBI-089 AC-16/17/19; Product Owner screenshot instructions. [Associated record](../tests/ui-directory-release-start/e21-ui-46757329215/observations.json).

## Final corrected release and native presentation observations

### Ordinary protected release merge is visible

[Full-resolution capture](26a-directory-release-merged.png). Actual public PR10 viewport1600×1000 captured2026-12-01T22:30:34.194Z after ordinary merge. The helper's generic starting filename denotes page navigation, not an open-state claim. Observed: The public PR displays Merged into main. The exact native Git merge receipt and tree identities separately establish delivered source; no authenticated merge controls or earlier click sequence are invented. Applicable authority: PBI-089 AC-16/19; Product Owner screenshot instructions. [Associated record](../tests/ui-directory-release-readable/e21-ui-46760069818/observations.json).

### Final corrected release passes all three jobs

[Full-resolution capture](26-directory-native-release-success.png). Actual public release run46755497213 captured in a1600×1000 Chromium viewport by hosted browser run46760069818, after native-candidate and Testing graph labels became visible. The presentation derivative crops(340,270)–(1310,620), retaining the PR10 Success summary and all three green workflow graph nodes. The asynchronous sidebar still shows a spinner; no sidebar-job completion is claimed. Observed: Native candidate, native SQLcl release qualification and authenticated Testing all show success. Native artifacts independently prove3×15 tests,20 drift challenges,40 retained rows and cleanup; this screenshot supports the visible status only. Applicable authority: PBI-089 AC-10/16/17/19; Product Owner screenshot instructions. [Associated record](../tests/ui-directory-release-readable/e21-ui-46760069818/observations.json).

### Final release evidence in native PowerPoint

[Full-resolution capture](27-powerpoint-final-release.png). Direct Microsoft PowerPoint Slide Show window capture through supported CUA,2026-12-01 at approximately22:34UTC, slide37/43. Only black letterbox bands were cropped; original app captures and exact bounds are retained. Observed: The final corrected file opens without repair and displays readable actual content. The release screenshot and caption, explicit execution/backlog distinction and closing lifecycle boundary are inspected separately. The file is closed without saving and retains its validated SHA-256. Applicable authority: Product Owner screenshot/handover instructions; local P9. [Associated record](../tests/deck-directory-validation/native-powerpoint.json).

### Final execution and backlog boundaries in PowerPoint

[Full-resolution capture](28-powerpoint-final-outcomes.png). Direct Microsoft PowerPoint Slide Show window capture through supported CUA,2026-12-01 at approximately22:34UTC, slide42/43. Only black letterbox bands were cropped; original app captures and exact bounds are retained. Observed: The final corrected file opens without repair and displays readable actual content. The release screenshot and caption, explicit execution/backlog distinction and closing lifecycle boundary are inspected separately. The file is closed without saving and retains its validated SHA-256. Applicable authority: Product Owner screenshot/handover instructions; local P9. [Associated record](../tests/deck-directory-validation/native-powerpoint.json).

### Final native closing slide

[Full-resolution capture](29-powerpoint-final-closing.png). Direct Microsoft PowerPoint Slide Show window capture through supported CUA,2026-12-01 at approximately22:34UTC, slide43/43. Only black letterbox bands were cropped; original app captures and exact bounds are retained. Observed: The final corrected file opens without repair and displays readable actual content. The release screenshot and caption, explicit execution/backlog distinction and closing lifecycle boundary are inspected separately. The file is closed without saving and retains its validated SHA-256. Applicable authority: Product Owner screenshot/handover instructions; local P9. [Associated record](../tests/deck-directory-validation/native-powerpoint.json).

## Final30-capture gallery verification

Actual hosted Chromium run46761388978 passes on the exact final local HTML and all30 image bytes. All image elements decode, Next/Previous navigate correctly and full-resolution opening works from file:// without a server or external assets. [Identity/navigation receipt](../tests/directory-gallery-verification.json), [actual browser observations](../tests/ui-final-gallery/e21-ui-46761388978/observations.json) and [overview](../tests/ui-final-gallery/e21-ui-46761388978/gallery-overview.png) preserve the result. Supporting validation captures are not recursively added to the gallery. The separate authored-link audit checks all evidence paths and anchors in the complete checkout.
