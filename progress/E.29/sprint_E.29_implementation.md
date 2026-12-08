# E.29 implementation record

[Design](sprint_E.29_design.md) owns choices; [checklist](sprint_E.29_requirements_evidence.md) owns acceptance. Work remains in progress.

## Isolated actual application and compatible bridge

Created task-owned E29_AUTHOR/E29_TARGET with transient generated credentials held outside the checkout. Bound schemas to existing E1_DEV_C solely for APEX hosting/authentication. Imported the actual root apex/f810001 application as 829001 and exported with pinned SQLcl 25.4.1.0 / 25.4.1.022.0618. Original source/isolation changes are recorded in tests/app-source-provenance.json. The application remains the root Hello/World UI and actual greeting_history/configuration schema. Added the domain bridge and independent Hello/World consumer procedures; their legacy/template API calls use the actual lab_runtime persisted greeting implementation. This is an Elaboration experiment, not production qualification.

## Observed failures and corrections

Native stage on protected main was refused; a slash-containing branch then produced native source/dist verification errors. Those logs remain failures even though native exit was zero. The narrow invocation helper now removes ANSI styling before rejecting ERROR/Errors summaries. Release verification passes with the native current release comparison, but does not erase the earlier comparison failure. Independent executable-body comparison excludes SQLcl snapshot metadata and checks the actual SQL bodies.

The first baseline deployment failed at seed with ORA-20302. Source review found that a text replacement intended to expand the original runtime's supported component versions did not match SQLcl-formatted spacing. The package therefore retained its 1.0.x-only version guard while fixture metadata said 1.1.0. No baseline UI, native deployment or consumer success is claimed for that candidate. Its native tag/history/logs are retained. Correct the actual author package explicitly, export again, regenerate from the pre-distribution source state on a slashless branch and qualify a fresh isolated target. This changes accepted domain behavior rather than bypassing SQLcl's client compatibility requirement. No earlier sprint schema or application is reset.

## UI and archive

Initial browser-host/native attempts failed with cgWindowNotFound and a VS Code timeout. These historical failures are superseded by the actual native Chrome/VS Code evidence below; the current credential hand-off is recorded separately. No screenshots are fabricated. Native history read succeeded outside the sandbox after the sandboxed attempt failed; exact coverage is in the chat index.

## Corrected qualifying increment

The first mapped 829002 caller-switch experiment lacked the inherited PBI-050 Foundation schema/API change. It is retained as characterization. Corrected partner v1.1.3 installs a real arbitrary-text legacy API and absent new implementation; partner v2.0.1 adds the actual details table, trigger, typed template API and native backfill. Qualifying target829003 then passes native expansion, separate independently released Hello/World migrations, mixed versions, interruption/recovery, concurrent unaffected writes, full preservation and no-op repeat. [Final functional record](sprint_E.29_tests.md) owns exact counts and scope. No label-only transition or failed candidate is accepted.

Native source verification covers changes before freezing; frozen release validation uses disclosed accepted-source branches. Primary Hello source/release PRs pass current hosted checks and review before merge. The new API binds actual structured entry IDs and rejects unknown templates without writes. The domain package is application behavior; narrow helpers remain one-invocation/byte-comparison glue. GitHub Actions owns visible sequencing, Git owns history and SQLcl PROJECT owns delivery. Root production source/method pins remain unchanged.

The complete-source switchable manual,29-capture gallery,19-slide editable review draft and standalone walkthrough are prepared. Actual native GitHub/VS Code and APEX login/recovery captures, graphical source replay and published mode/gallery checks now pass. Authenticated Home/greeting/component views and the live running-app walkthrough now pass after the user completes the password change; [blocker audit](sprint_E.29_remaining_requirements.md) records the exact boundary. No closure is asserted.

## Controlled visual baseline preparation

Prepared separate owned schema E29_VISUAL/app829004 from immutable native partner v1.1.3 after actual SQLcl release/build/metadata and full ZIP/tag byte checks. Native PROJECT performs all domain/APEX deployment. Minimal prerequisite user/grants/workspace mapping use Oracle's native administration, with generated role credentials added only to the existing private transient input outside checkout. No production/source/method changes, prior-schema resets or new credential store in scratch are introduced.

The actual original control/contracts/history are independently verified; optional distinct choices and original row/configuration snapshots are prepared. Existing author/qualified identities, qualified page and369/369/368 data state are freshly preserved. A v1.2.0 receiving checkout/ZIP is ready, but its page update is held for the missing actual before capture. Complete post-capture assertions are marked unrun. Current manual/standalone demo, draft slides, gallery and focused blocker/handover guidance describe those exact two targets and pending UI steps; they do not claim new UI or migration acceptance.

## Sixteenth-continuation native UI evidence

The latest Product Owner instruction removes the special Chrome isolation setup dependency. Native Chrome and VS Code now work; historical browser-host failures remain dated evidence. [Actual authentication](tests/native-browser-authentication.md) reaches mandatory password change for both existing authorized accounts, requiring user entry/confirmation/submission under Computer Use policy. No authentication bypass is implemented. Authenticated app acceptance and closure remain pending; the [current requirement audit](sprint_E.29_remaining_requirements.md) supersedes obsolete access/isolation blocker descriptions above.

[Native VS Code replay](tests/vscode-graphical-replay.md) uses built-in Source Control Graph plus native Git amendment for the full source trailer. [Independent verification](tests/vscode-replay-verified.json) proves the new local pick matches accepted268088c source and preserves main. [Actual GitHub review](tests/github-native-review.md) and [manual/gallery checks](tests/manual-gallery-ui.md) supply readable real captures, with anchor/mode-retention repairs visibly retested. The gallery is populated, rather than empty; its [registry](screenshots/captures.json) records exact chronology and evidence scope. SQLcl PROJECT, GitHub Actions and Git retain their native responsibilities. Fresh read-only checks preserve both the original visual baseline and qualified369/369/368 target. No native release or data-bearing migration is repeated for timestamps.

The19-slide review draft now embeds actual source-attribution and password-gate captures. [v4 validation](tests/deck-validation-review-v4.json) passes after correcting the finalizer runtime-module environment; changed slides and closing are inspected at1280×720, with an ordered overview and previous full-size review for unchanged slides. Original Home, updated-control submission, refreshed exact greeting, authenticated component views and dependent live demonstration/final closure remain missing. Static checks do not qualify those outcomes.

## Final browser increment

The user-operated credential dependency is resolved. Native PROJECT deploys only the receiving page to the controlled829004 target after actual before capture. The actual updated-control submission and report reload persist exactly one new greeting21 with preserved originals/configurations. Qualified829003 remains unchanged while its running versions/defaults/original history are inspected. [Final browser acceptance](tests/browser-acceptance.md) and fresh read-only logs own the observations. The rebuilt gallery has39 actual captures and the handover deck21 slides. No source/artifact/native migration is rebuilt or repeated unnecessarily.
