# E.25 requirement-to-evidence checklist

[BACKLOG](../../BACKLOG.md#pbi-099-assemble-classic-and-apexlang-staging-in-one-native-release) owns PBI criteria; [PLAN](../../PLAN.md#sprint-e25---replay-apexlang-stories-and-qualify-mixed-format-staging) owns assignments and test/reuse obligations. [SRS](../../docs/srs.md#use-cases-and-success-criteria), [architecture](../../docs/architecture.md#native-technology-responsibilities), local [P8/P9/P15](../../RUPStrikesBack.patch/RUP_patch.md) and the user's execution instructions supply applicable constraints. This checklist separates requirements from design choices. No requirement is complete yet.

## Mandatory acceptance

R99 — PBI-099 Test: independently staged classic/APEXlang contributions in the same repository/session, same logical application, one native artifact and deployment/safe repeat preserving both changes, attributable stage/target state; OR reproducible native limitation, explicitly unqualified coexistence. Observed allowed limitation branch; [result](mixed-staging-result.md), [source/bundle assertions](tests/mixed-development-check.log). Full ordered gates pending.

R100 — PBI-100 Test: stale/conflicting mixed contributions cannot gain accepted release until correction/revalidation with both changes retained, original failure preserved; OR evidenced native limitation without claiming protection. Observed allowed limitation branch; [result](mixed-staging-result.md) and [native receipt](tests/mixed-native-limitation.json), with zero-error independent stages and combined/stale refusals. Full ordered gates pending.

R102 — PBI-102 Test and investigation replay definition: real selected APEXlang executions, historical classic records, original actor goals/outcomes, source/fixture/baseline identities, justified exclusions/reuse, fresh affected validation per candidate, identified differences/gaps. Pending. Includes page/embedded behavior, developer-to-release and affected application integration boundaries; no full classic research repeat.

R103 — PBI-103 Test: source-linked comparison of correctness, churn/conflicts, effort, feedback/release/setup/fidelity where recorded; unknowns and confounding versions/hosts/workloads explicit; mixed outcome and justified recommendation. No duplicate classic replay or unsupported savings. Pending.

B1 — PLAN/BUG-1: real hosted passing report then platform cleanup failure retains report and publishes Testing failure; fresh successful cleanup publishes Testing success. Pending, before relying on verifier.

G1 — PLAN and P15: justified exact new integration and affected smoke/unit/integration regression, ordered timestamped logs, source identity/isolation/cleanup, fresh complete candidate gates. Pending.

H1 — User screenshot instructions: actual major UI starting/action/outcome/error captures in screenshots/, legible viewport/window framing, requirement/result/test index, no secrets. Pending; captures supplement functional assertions.

H2 — User gallery instructions: offline relative assets/links, grouped execution order, thumbnails, previous/next/full-resolution, render/navigation/link verification and demo/handover links. Pending.

H3 — User archive instructions: timestamp/thread snapshots, paired readable actual conversation and separate tools, structured source, coverage/index/limits/redactions, refresh before handover/final and after any --continue. Initial fallback and supported API snapshots exist in [archive](chat/index.md); later refresh pending. Completeness is not claimed.

H4 — User plus P8/P9: implementation/docs/demo, manual, matching Markdown/PPTX handover, rendered slide inspection, audit/reconciliation, local commits, recorded truthful closure and final origin push. Pending.

## Implementation choices

Reuse E.24 exact synthetic source, tool pins, prepared-target ABI and independent expectations, not its old pass as new candidate evidence. Use native Actions needs.oracle.result for BUG-1; no new application selector or custom scheduler. Use two owned disposable native stage branches and preserve generated files for mixed analysis; do not convert both to one format or use two applications to claim success. Record all changed dependencies and repeat affected gates.
