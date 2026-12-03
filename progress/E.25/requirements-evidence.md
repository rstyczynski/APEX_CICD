# E.25 requirement-to-evidence checklist

## Outcome correction — 2026-12-03

PBI-099/PBI-100 met only their original reproduced-limitation alternatives: combined verification failed, and successful combined deployment, safe repeat, preservation of both contributions and cross-format protection were not demonstrated. Evidence-consumer/gate passes do not establish those capabilities or Oracle-documented technical impossibility. The [corrected completion report](sprint_E.25_completion_report.md#reporting-correction--2026-12-03) owns the correction, and [PBI-104](../../BACKLOG.md#pbi-104-resolve-combined-classicapexlang-delivery-for-the-same-app) owns the stricter resolution criterion through regular Oracle-documented paths without hacks. Original criteria and receipts below remain historical.

[BACKLOG](../../BACKLOG.md#pbi-099-assemble-classic-and-apexlang-staging-in-one-native-release) owns PBI criteria; [PLAN](../../PLAN.md#sprint-e25---replay-apexlang-stories-and-qualify-mixed-format-staging) owns assignments and test/reuse obligations. [SRS](../../docs/srs.md#use-cases-and-success-criteria), [architecture](../../docs/architecture.md#native-technology-responsibilities), local [P8/P9/P15](../../RUPStrikesBack.patch/RUP_patch.md) and the user's execution instructions supply applicable constraints. This checklist separates requirements from design choices. Functional evidence and all ordered gates pass; [recorded closure](sprint_E.25_closure.md) and final origin publication govern H4.

## Mandatory acceptance

R99 — PBI-099 Test: independently staged classic/APEXlang contributions in the same repository/session, same logical application, one native artifact and deployment/safe repeat preserving both changes, attributable stage/target state; OR reproducible native limitation, explicitly unqualified coexistence. Observed allowed limitation branch; [result](mixed-staging-result.md), [source/bundle assertions](tests/mixed-development-check.log). Verified native limitation outcome; final gates are recorded in [tests](sprint_E.25_tests.md).

R100 — PBI-100 Test: stale/conflicting mixed contributions cannot gain accepted release until correction/revalidation with both changes retained, original failure preserved; OR evidenced native limitation without claiming protection. Observed allowed limitation branch; [result](mixed-staging-result.md) and [native receipt](tests/mixed-native-limitation.json), with zero-error independent stages and combined/stale refusals. Verified native limitation outcome; final gates are recorded in [tests](sprint_E.25_tests.md).

R102 — PBI-102 Test and investigation replay definition: real selected APEXlang executions, historical classic records, original actor goals/outcomes, source/fixture/baseline identities, justified exclusions/reuse, fresh affected validation per candidate, identified differences/gaps. Verified by [five-story inventory](story-selection.md), [fresh merged-source run](tests/hosted-postmerge-release-state.json), [exact native/Oracle checks](tests/native-development-check.log) and [browser checks](tests/native-browser-final-assertions.log). Includes page/embedded behavior, developer-to-release and affected application integration boundaries; no full classic research repeat.

R103 — PBI-103 Test: source-linked comparison of correctness, churn/conflicts, effort, feedback/release/setup/fidelity where recorded; unknowns and confounding versions/hosts/workloads explicit; mixed outcome and justified recommendation. No duplicate classic replay or unsupported savings. Verified by [comparison](comparison.md), [historical hashes](tests/historical-sources.json) and [actual four-run measurements](tests/hosted-costs.json).

B1 — PLAN/BUG-1: real hosted passing report then platform cleanup failure retains report and publishes Testing failure; fresh successful cleanup publishes Testing success. Verified before ordinary protected merge; [real fault/clean assertions](tests/cleanup-development-check.log), [merge refusal](tests/cleanup-failure-merge-refused.log), [ordinary merge](tests/pr-merged.json).

G1 — PLAN and P15: justified exact new integration and affected smoke/unit/integration regression, ordered timestamped logs, source identity/isolation/cleanup, fresh complete candidate gates. Verified by [ordered gate receipt](tests/quality-gates.json) and [exact disjoint coverage](tests/coverage-union.json).

H1 — User screenshot instructions: actual major UI starting/action/outcome/error captures in screenshots/, legible viewport/window framing, requirement/result/test index, no secrets. Verified: [sixteen indexed captures](screenshots/evidence-index.md) and [display-size inspection](tests/gallery-verification.md); captures supplement functional assertions.

H2 — User gallery instructions: offline relative assets/links, grouped execution order, thumbnails, previous/next/full-resolution, render/navigation/link verification and demo/handover links. Verified by [gallery inspection](tests/gallery-verification.md) and [all relative links](tests/local-links.json).

H3 — User archive instructions: timestamp/thread snapshots, paired readable actual conversation and separate tools, structured source, coverage/index/limits/redactions, refresh before handover/final and after any --continue. Initial fallback and supported API snapshots exist in [archive](chat/index.md); successive native snapshots and pre-handover refresh retained; [readable integrity](tests/archive-readable-check.json) and actual browser navigation pass. Completeness is not claimed.

H4 — User plus P8/P9: implementation/docs/demo, manual, matching Markdown/PPTX handover, rendered slide inspection, audit/reconciliation, local commits, recorded truthful closure and final origin push. Verified: review/gates, [recorded closure](sprint_E.25_closure.md), local commits and [observed origin publication](tests/publication.json).

## Implementation choices

Reuse E.24 exact synthetic source, tool pins, prepared-target ABI and independent expectations, not its old pass as new candidate evidence. Use native Actions needs.oracle.result for BUG-1; no new application selector or custom scheduler. Use two owned disposable native stage branches and preserve generated files for mixed analysis; do not convert both to one format or use two applications to claim success. Record all changed dependencies and repeat affected gates.
