# Historical acceptance audit — superseded by PO scope decision

This record retains earlier observations. The clean macOS requirement was subsequently [removed](sprint_E.32_scope_change_clean_macos.md); use the [current acceptance audit](sprint_E.32_acceptance_remaining.md).

# E.32 remaining-acceptance audit

This audit identifies unfinished required outcomes, not additional acceptance criteria. Scope and requirement labels come from the [requirement-to-evidence checklist](sprint_E.32_requirements_evidence.md). No integration percentage waives mandatory behavior. The final native result and review responses are tracked separately in [tests](sprint_E.32_tests.md).

## Report, terminal and print interaction — R7/R8

**Current acceptance:** the prepared-host terminal standard/compatible/refusal/recovery and report/print interactions now pass; see [recovered UI](#recovered-code-and-actual-terminal-journeys--13-december-2026), [actual UI record](tests/ui-execution-20261213.md) and [passing delivery selector](test_run_A3_integration_delivery_20261213_recovered.log). The audit paragraphs immediately below preserve the initial outage and are superseded for those interactions. The clean-desktop learner prerequisite and dependent release/closure remain open.

Historical initial-outage audit:


Authority: PBI-138 Test and PLAN E.32 output/demonstration paragraphs explicitly require inspection of terminal and keepable/printable HTML, including disable/regenerate/print behavior and standard/compatible/refusal recovery journeys. Native setup/readiness, serialized HTML and snapshot regeneration can be checked independently and continue. Actual desktop/VS Code terminal outcome inspection and browser Print / Save PDF remain unverified.

Attempts: supported CUA initially captured the actual starting shell and setup-in-progress window, then returned `Computer Use server error -10005: cgWindowNotFound`. Reacquiring by bundle ID, resetting the CUA runtime and selecting the app again did not restore access. Native VS Code and Chrome fail independently with that exact error. Browser inventory and both IAB/Chrome creation routes return `The browser access host is unavailable`. Subsequent continuation reinitialized the kernel and repeated native app selection with the same failures. Direct evidence is the archived tool activity and [capture gap](screenshots/capture-gap.md).

Alternatives: command-line native checks and source/report tests qualify underlying behavior but cannot demonstrate an interactive print dialog. Artifact-tool slide rendering qualifies the deck only. A second native viewer and both supported browser routes were attempted; no window/viewport became available. Fabricated images or a custom browser automation substitute cannot satisfy actual captured interaction through the supported interface. Required external change: restore the connected desktop/browser access host and an accessible application window. No routine PO confirmation or new product permission is missing.

## Major interaction screenshots and gallery — R10

**Current acceptance:** the prepared-host terminal standard/compatible/refusal/recovery and report/print interactions now pass; see [recovered UI](#recovered-code-and-actual-terminal-journeys--13-december-2026), [actual UI record](tests/ui-execution-20261213.md) and [passing delivery selector](test_run_A3_integration_delivery_20261213_recovered.log). The audit paragraphs immediately below preserve the initial outage and are superseded for those interactions. The clean-desktop learner prerequisite and dependent release/closure remain open.

Historical initial-outage audit:


Authority: PO screenshot/gallery instructions require actual major actions/results, readable application framing, scenario ordering, thumbnails, previous/next/full-resolution and local evidence links. Two real starting/in-progress captures and exact crops are preserved; their final-display readability was inspected. The gallery is generated with local assets, captions and requirement/evidence links. Static resolution is checked separately.

Unmet: significant later standard/compatible/refusal/recovery/report/print outcome captures and actual gallery navigation. They were attempted when capture access failed, and cannot be recreated as historical evidence. After access is restored, replay actions and label captures as later repeats. The HTML source and local asset checker can verify link targets, but cannot prove navigation controls and readability in a browser. Required external change and supported alternatives are the same inaccessible UI host as above.

## Archive navigation — R11

**Current acceptance:** the prepared-host terminal standard/compatible/refusal/recovery and report/print interactions now pass; see [recovered UI](#recovered-code-and-actual-terminal-journeys--13-december-2026), [actual UI record](tests/ui-execution-20261213.md) and [passing delivery selector](test_run_A3_integration_delivery_20261213_recovered.log). The audit paragraphs immediately below preserve the initial outage and are superseded for those interactions. The clean-desktop learner prerequisite and dependent release/closure remain open.

Historical initial-outage audit:


Authority: PO archive instructions require native accessible history with timestamp/thread snapshots, readable actual turns, separate tools, coverage/redactions and usable local navigation. Supported Codex app-server `thread/read` plus persisted native records supply accessible actual content; exports, source coverage, HTML escaping and local links can be refreshed and audited without the UI host. These independent activities continue.

Unmet: actual browser navigation between conversation, tools and index at display size. Static link/anchor resolution and source inspection cannot establish rendered interaction. Required external change: restore supported viewer access; then open the current index and a current conversation/tool pair, inspect and capture actual outcomes. The archive is explicitly partial for buffers, later messages and unavailable media; no missing turns are reconstructed.

## Tutorial release and live handover — R8/R9

**Current acceptance:** the prepared-host terminal standard/compatible/refusal/recovery and report/print interactions now pass; see [recovered UI](#recovered-code-and-actual-terminal-journeys--13-december-2026), [actual UI record](tests/ui-execution-20261213.md) and [passing delivery selector](test_run_A3_integration_delivery_20261213_recovered.log). The audit paragraphs immediately below preserve the initial outage and are superseded for those interactions. The clean-desktop learner prerequisite and dependent release/closure remain open.

Historical initial-outage audit:


Authority: tutorial quality guide release checklist; RUP P8/P9; PLAN E.32 learner journey and explicit PO execution instruction. The prerequisites2.1.0 source remains a draft; no new tutorial publication or closure is claimed. Native qualification, source synchronization, self-contained instructions, full SQL explanation, slide generation/inspection, link audits and review preparation proceed independently.

Unmet: rendered lesson replay/copy/navigation checks, affected tutorial release qualification and live publication verification, complete live demonstration/handover acceptance, and the final dependent quality/documentation exit reviews and closure. Publishing an unqualified edition would violate the release checklist, so a remote draft push must not be represented as tutorial release. New-host/clean-desktop coverage is not claimed by the prepared-host fresh-Bash replay; assess the applicable release checklist honestly before edition publication. No unrelated full E.31 or E.27–E.30 regression is required or authorized by this audit.

Supported alternatives tried are native fresh-shell and service/API checks, hosted macOS permissions, offline source/link checks, actual artifact renders and independent review. Those complete useful independent work; they do not prove unavailable UI interactions. Required external change: restore UI access, execute and record the pending visual checks, then complete dependent reviews, publication and truthful closure. PLAN must remain Progress and PBIs must not become Done until those requirements pass.


## Latest access state — sixth continuation, 2026-12-13

Native Safari became accessible and a separate task window was opened, while the connected browser host remains unavailable. Navigation to the real readiness report was not completed: the tool reported concurrent user changes, and both the attempted navigation and subsequent window selection were blocked despite a fresh state read. No report/print/gallery/archive observation or new capture passed. An asynchronous request for an undisturbed task-window interval is pending; silence does not establish availability.

The next permissible Safari step is to re-query its actual current state and select the task-owned window once uninterrupted authorized control is available, then navigate to the actual report and perform/capture the pending checks. Restoring the connected browser host is another supported route. Existing VS Code/Chrome failures remain dated evidence rather than a claim that native Safari is wholly unavailable. [Detailed continuation](sprint_E.32_continuation_20261213T1453.md) records exact outcomes, privacy remediation and remaining criteria.


## Latest actual UI results — seventh continuation, 13 December 2026

Native Safari rendered the actual compatible E.29 report and its six-page A4 print preview. Native Chrome then recovered independently. Its report Print / Save PDF action produced a genuine six-page PDF in the previous default E.31 screenshots folder; that newly created file was moved to [E.32 evidence](tests/e32-compatible-report.pdf), preserving unrelated E.31 files. All six pages were rendered with native Poppler26.12.0 and visually inspected at1100px: report identity/timestamp/READY, selected clients, all nineteen outcomes, private-location-only guidance and wrapped long paths remain legible. No physical printing or fresh database probe is claimed by this rendering check.

Chrome also exercised the updated gallery thumbnail, Next, Previous and Full resolution routes, and the actual conversation → separate expanded tool activity → index journey. Captures03–07 and [execution record](tests/ui-execution-20261213.md) preserve observed outcomes. These results supersede the earlier blanket browser/print/navigation outage descriptions; historical failure records remain dated evidence.

VS Code still fails its initial accessibility read after30 seconds. A supported Chrome `vscode://file/...` launch of the isolated training README was accepted, but the subsequent VS Code state read again timed out. Native Terminal remains tool-disallowed and is not retried. Standard/compatible/refusal-recovery integrated-terminal UI replay and its major captures remain unverified. The connected IAB host still reports unavailable; native Chrome is a working browser alternative. No inference is made from the unanswered Safari-availability question.

The tutorial fresh learner checklist also still lacks a desktop with no prepared tools, credentials or running services. Existing native minimal-PATH/isolated-config checks prove only the explicitly recorded prepared-host boundary. This sprint has not been given access to a separate clean macOS desktop; deleting or replacing the user's prepared host or private configuration is outside its scope. A clean supported macOS test desktop and restored supported VS Code control are required for that remaining replay. Browser and static evidence do not replace these criteria. Publication, final dependent phase exits and closure remain pending.

## Recovered Code and actual terminal journeys — 13 December 2026

Code is now visibly responsive. The [startup investigation](tests/code-startup-investigation-20261213.md) established a live main process with no editor renderer; Finder Open created a renderer and supported attachment later recovered. The PO independently confirmed responsiveness. No reinstall, broad process termination, profile deletion or lab reset occurred. The reason the earlier window disappeared remains unknown.

The manager executed latest-stable setup, explicit qualified Java/SQLcl selection, live standard E.29 readiness, explicit compatible path retention, live compatible readiness, wrong-build refusal and corrected readiness in the recovered Code Bash terminal. Standard, compatible and corrected checks each pass all19 actual checks against source HEADf9692bf561ee2c9865efe8b939861a1beeb71741 and the existing selected stack. Wrong SQLcl26.3.2.330.1443 refuses the required25.4.1.022.0618, blocks Oracle and returns exit1; the dependent-step marker is not executed. Default reports are produced; --no-html absence and historical regeneration pass visibly. [Actual execution and limits](tests/ui-execution-20261213.md), [gallery captures13–22](screenshots/index.html) and source JSONs preserve this new evidence.

This closes the prepared-host integrated-terminal access/replay gap. It does not qualify the guide's separate clean-desktop learner release checklist. The exact displayed acquisition/bootstrap instructions still require a macOS desktop with no prepared tools, credentials or running services. Existing native/GUI replays reused the prepared host, installed vendor distributions, authenticated account, acquired source and selected private target. No such separate clean macOS desktop is supplied or identified. Publishing prerequisites2.1.0, final dependent phase acceptance and sprint closure remain pending on that replay and live release verification; no lifecycle or backlog completion is claimed. Historical access-failure sections remain dated observations, superseded by this current result.

The PO explicitly answered “No separate clean macOS desktop available” after Code recovery. This confirms unavailable access, not a waiver of the tutorial-quality-guide Fresh learner replay criterion. Prepared-host GUI/CLI and hosted API checks cannot establish that start state. Required next external change: provide an accessible supported clean macOS desktop; then execute the exact acquisition/bootstrap and lesson blocks, complete affected release/live verification and dependent final reviews/closure. Existing user host replacement, credential removal and unrelated workload deletion were not performed. All currently independent product, UI, documentation and evidence work is preserved.
