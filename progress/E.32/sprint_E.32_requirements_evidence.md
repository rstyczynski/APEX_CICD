# Sprint E.32 requirement-to-evidence checklist

Authoritative scope: [PLAN](../../PLAN.md#sprint-e32---prepare-macos-foundation-tools-and-verify-lesson-readiness), [PBI-137](../../BACKLOG.md#pbi-137-install-foundation-cli-tools-on-macos-with-version-control), [PBI-138](../../BACKLOG.md#pbi-138-verify-foundation-lab-readiness-before-running-a-lesson), [SRS](../../docs/srs.md), and the actual PO request in the [chat archive](chat/index.md). Implementation choices belong in the design; they are not added acceptance criteria. No prior completion claim is evidence of this candidate.

## R1 — mandatory

Source: PBI-137 Test; PLAN E.32 tool installation.

Fresh Bash, latest stable native setup, explicit versions and compatible existing tools; actual paths/release/build; useful unavailable/incompatible refusal.

Status: Native functional evidence passes: [formal A3 log](test_run_A3_integration_20261213_144323.log) covers latest setup, pinned and retained compatible selections, unavailable version and actual next E.29/E.30 tools. Fresh minimal-PATH shell on the prepared Mac; prepared-host UI replay now passes; separate clean macOS execution is not required by the [PO decision](sprint_E.32_scope_change_clean_macos.md) and is not claimed.

## R2 — mandatory

Source: PLAN E.32 platform/configuration paragraphs; NFR-4.

macOS only; unsupported platforms refuse before installation; private home config and tool overrides; no scratch settings authority.

Status: Evidenced by nineteen formal unit methods plus private per-run home selections in [native acceptance](tests/native-latest.json). Unsupported platform refusal is a unit contract; no native Windows/Linux execution is claimed.

## R3 — mandatory

Source: PBI-137; PLAN E.32 SQLcl paragraph; NFR-5.

E.29 baseline25.4.1.0/build25.4.1.022.0618 and maintained E.30 baseline25.4.2.0/build25.4.2.37.1654 remain distinct. Project Git-state release and qualified build checked before PROJECT work; newest installation never overrides metadata.

Status: Native pass for both selected fixed Git baselines and exact SQLcl/Java handoff; incompatible build blocks Oracle work. [Formal A3 log](test_run_A3_integration_20261213_144323.log). No metadata rewrite or PROJECT operation.

## R4 — mandatory

Source: PBI-138 Test; PLAN E.32 readiness paragraphs.

Valid configuration passes actual lesson checks; wrong build, insufficient repository permissions and wrong database target refuse before mutation.

Status: Native passes correct E.29/E.30, wrong build/Java/database/PDB and [current hosted insufficient authority](tests/readonly-token-current/source-binding.json); strict assertion distinguishes API denial from outage and requires Git transport success. See [test coverage/limits](sprint_E.32_tests.md#native-coverage-and-limits).

## R5 — mandatory

Source: PBI-138; PLAN E.32 aggregate diagnostics.

Independent failures together with stage/resource, cause/uncertainty, corrective action; dependency-blocked checks explicit; no readiness mutations.

Status: Unit aggregate/typed-target contracts and native API-versus-Git, crossed endpoint, compatibility and dependency refusals pass. Native before/after observations remain unchanged; [receipt](tests/native-latest.json). No all-row preservation claim.

## R6 — mandatory

Source: PLAN E.32 existing-stack/capacity paragraphs; FR-26.

Preserve E.31 selected-stack/replace/delete and private credentials/HTML contract; explain selected Podman VM and separate create/start; capacity admission remains in delegated install.

Status: Preserved by unchanged E.31 lifecycle/capacity implementation, explicit separate learner instructions and native container/state/private-record comparisons. No E.31 destructive lifecycle replay or excluded regression is claimed. [Test limits](sprint_E.32_tests.md#native-coverage-and-limits).

## R7 — mandatory

Source: PBI-138 Test; PLAN E.32 output paragraph.

Clear terminal and default standalone printable HTML for completed runs; selected platform/tools/requests/resolutions/paths/config/results/next steps, applicable endpoints/password retrieval without values; disable and regeneration tested.

Status: Passed: real terminal/JSON/default HTML, disable and offline regeneration pass native checks. Actual report rendering, native print preview and six-page saved PDF now pass visual inspection; see [UI record](tests/ui-execution-20261213.md). Prepared-host integrated-terminal standard/compatible/refusal/recovery and disable/regenerate interactions now pass; see the latest UI record. [Remaining acceptance](sprint_E.32_acceptance_remaining.md#report-terminal-and-print-interaction--r7r8).

## R8 — mandatory

Source: PLAN E.32 learner journey; tutorial quality guide; FR-14/15 as applicable.

Self-contained concise learner instructions consistent with actual CLI and VS Code Bash route; real standard/compatible-tool and refusal/recovery demos; any published tutorial qualified live.

Status: Passed: self-contained [manual](sprint_E.32_user_manual.md), exact SQL bodies, paired walkthrough/deck and actual fresh-shell source/tool checks prepared. Standard/compatible/refusal GUI replay now passes on the prepared Mac. The separate clean-desktop gate was [removed by the PO](sprint_E.32_scope_change_clean_macos.md). Prerequisites2.1.0 source and actual publication/live footer/changelog/index checks now pass; [publication evidence](sprint_E.32_publication.md). Documentation11 and the [closure record](sprint_E.32_closure.md) complete the acceptance decision.

## R9 — mandatory

Source: PO execution instructions; RUP P8/P9/P15/P5.1.

Sprint remote work uses APEX_CICD_E.32; final progress publication uses APEX_CICD. Focused A2/A3; no regression; every executed phase independently reviewed; audits, commits, handover/deck, closure then final origin push.

Status: Passed: required repositories, local checkpoints, independent setup/design/construction reviews, including corrections, A2 pass and A3 native pass recorded. Actual Code replay evidence now passes the [affected A3 delivery selector](test_run_A3_integration_delivery_20261213_recovered.log). Quality3 accepts Phase4 and documentation11 accepts Phase5; actual demonstration and [closure](sprint_E.32_closure.md) are recorded. Closure8296e052 and main73f5f88b are actually pushed; [publication receipt](tests/closure-publication.json) and the final archival Git follow-up preserve the result. No regression required.

## R10 — mandatory

Source: PO screenshot/gallery instructions.

Capture major actual UI states as they occur, readable window/viewport captures and indexed offline gallery with working navigation/evidence links; use captures in demo/deck.

Status: Passed: thirty-six actual window captures and readable crops indexed in [gallery](screenshots/index.html) and slides. Report/print and gallery/archive navigation are now observed; terminal outcome captures13–22 now record real actions/results. Exact failures and alternatives in [audit](sprint_E.32_acceptance_remaining.md#major-interaction-screenshots-and-gallery--r10).

## R11 — mandatory

Source: PO chat archive instructions.

Timestamp/thread snapshots using native read/export, readable actual conversation + separate tools, coverage/redactions/local navigation; refresh before final response.

Status: Passed for accessible-history preservation and explicit coverage: [Native history snapshot](chat/20261213T134739832989Z_01a26fa6-db74-7371-b8d3-9152f88bae8f.html) cross-checks actual accessible messages against native thread/read; initial sandbox fallback is retained. Subsequent native exports retain exact accessible turns/tools and explicit privacy/coverage limitations. The supported final pre-closure snapshot covers174 actual messages/1589 separate tools; the final closing-activity snapshot20261213T175237678473Z covers175 actual messages/1615 separate tools and passes privacy/role-format/escaping/local-link checks, with declared cutoff limitations in the archive index. actual conversation/tool/index navigation passed in native Chrome; [UI record](tests/ui-execution-20261213.md). Coverage limits remain explicit.
