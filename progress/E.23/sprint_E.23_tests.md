# Sprint E.23 — Validation results

## Configuration and scope

Test: none. Regression: none. Mode: YOLO. [PLAN](../../PLAN.md#sprint-e23---investigate-apexlang-cicd-against-sqlcl-project-use-cases) and local P1 define a research-only iteration. A1/A2/A3 and B1/B2/B3 are not applicable. No percentage threshold converts a skipped runtime check into a pass. No production source, pipeline, native tool version, test verifier or target behavior changes.

## PBI-096 review

R1 source review: reviewed ten Oracle documentation/release/expert sources on 2026-12-02, recorded authors/dates/sections and limits in [sources](sources.md). Oracle release/changelog observations agree with the reported initial PROJECT support and later fixes. Exact configuration and compilation semantics remain unresolved. The import option naming inconsistency is explicit, rather than a guessed instruction.

R2 use-case review: compared the actual SRS UC-1 through UC-12 definitions, actor goals, main/failure flows and success criteria with the report’s twelve dedicated entries. Foundation-only delivery, invalid-configuration refusal, exact greeting/history behavior, controlled archive promotion, drift/repair, independent reproduction, semantic integration, onboarding, atomic reservation, deletion capture, safe refresh and baseline reconstruction all remain explicit. This proves research mapping coverage, not behavioral acceptance of an APEXlang stack.

R3 lifecycle review: compared native init/config, export, stage, verify, release, gen-artifact and deploy responsibilities with Oracle’s command reference. Packaging/compiler boundaries remain explicit questions. Git, Actions, PROJECT, utPLSQL and browser responsibilities remain intact. No custom lifecycle replacement is introduced.

R4 recommendation review: prerequisites distinguish initial standalone support, native PROJECT integration, selected files and translations. The project baseline remains historical 24.2/25.4.1 records. No runtime version, upgrade, performance, data-preservation or production-readiness claim follows. The recommendation begins with Q1/Q2 before a separate qualification experiment. No new backlog scope is registered.

R5 actual UI: native Chrome opened sources and the local report, navigated all major sections and exercised gallery thumbnail/Next/Previous/full-resolution links. Initial sticky-heading alignment was corrected and repeated captures inspected. Offline HTML uses relative local links/assets. Deck package/visual checks and final gallery recheck are recorded below when complete.

R6 archive: initial sandboxed native history API initialization failed, then succeeded under approved execution. Timestamp/thread snapshots retain native source plus persisted tool records, with paired readable conversation/tool views and explicit coverage. Later archive refresh and link verification are recorded below. No complete-export claim.

R7 audit/commit/publication: final results are owned by [audit](sprint_E.23_documentation_audit.md) and [closure](sprint_E.23_closure.md).

## Recovered review-tool failures

Default Python lacked Markdown; the installed bundled marked parser provides rendering without installing packages. Browser-host enumeration failed; native Chrome provides actual application-window capture. The first deck finalization omitted RUNTIME_NODE_MODULES for its import verifier; the corrected invocation supplies the existing bundled path and retains verification. The first link-check run correctly reported still-unwritten handover/test/audit/closure and pending deck targets. These are development diagnostics, not passing acceptance receipts.

## Artifacts

[Local link report](tests/local-links.json) records the current checked targets/anchors and errors. [Deck validation](tests/deck-validation-3.json) records package, layout and first-party import checks. [Slide map](tests/slide-map.json) identifies the 22 slides. Actual tool commands and returned errors/results are preserved chronologically in [chat tool activity](chat/index.md). [Screenshot evidence](screenshots/index.md) connects actual observations to R1–R5. Final review and timestamped check logs follow during qualification.

## Final document and visual qualification

PASS: finalizer receipt reports 22 slides, zero package findings, zero layout findings/warnings and successful first-party import. SHA-256 binds the final delivered PPTX to that receipt. All 22 final rendered slides were individually inspected at 1280 × 720, including the four focused actual screenshot excerpts, slide 7 commands, section dividers, native bullet wrapping and the closing. No clipping, overlap or unresolved data brackets were observed. The text-only technical cover follows the existing E.22 internal-handover style. There are no charts or chart data to preserve. [Rendered previews](tests/slides/) retain that inspection basis. Native PowerPoint viewing was attempted but its file chooser did not open the resolved presentation; no native PowerPoint rendering/master-edit claim is made.

PASS: all four documented Stage 1 commands executed successfully, opening actual files through code. The actual browser artifact journey and source inspection passed. Final eight-capture gallery reload and wraparound navigation passed: capture 8 Next reaches capture 1, whose Previous returns to capture 8. Earlier Next/Previous/full-resolution navigation also passed. Captioned full images are readable in the gallery, while thumbnails remain overview aids.

PASS: the current local-link report has zero errors and evidence-integrity checks verify all twelve use-case sections, the native lifecycle sections, deck bytes, slide editability, script-free readable HTML and paired archive files. The semantic review above supplies claim/requirement assessment beyond those structural checks. Final timestamped receipts and archive refresh preserve the checked state.

The closure deck changes only slide 20’s final lifecycle wording from delivered to Done. Revision 3 repeats package/layout/import validation. The changed slide and ending are inspected again. The earlier full-deck review remains applicable to unchanged content. Chat index/conversation/tool navigation was also exercised in native Chrome, displaying the actual requests/responses and separate collapsed tool activity.

## Timestamped check artifacts

[Document-review command log](tests/test_run_document_review_20261202T155353Z.log) records exact commands, outputs and exit codes.

[Publication evidence](tests/publication.md) confirms the remote closure hash. The initial local tracking-ref lock denial did not prevent the remote update; an approved repeat recovered local bookkeeping. This is Git publication evidence, not an Oracle execution result.

[Final receipt review command log](tests/test_run_final_review_20261202T155605Z.log) records the refreshed archive/link/deck integrity check and diff check.
