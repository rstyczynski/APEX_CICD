# E.26 requirement-to-evidence checklist

> Current disposition — 2026-12-03: Sprint E.26 and PBI-104 are Done by explicit Product Owner acceptance of the answer “request not supported by Oracle”. See the [closure decision](sprint_E.26_closure.md). The record below preserves the earlier criterion, findings and then-current unresolved status. Native failures and unverified functional capabilities remain unchanged; no Oracle documentation proof or delivery pass is invented.

[Backlog PBI-104](../../BACKLOG.md#pbi-104-resolve-combined-classicapexlang-delivery-for-the-same-app) owns R1–R7. [PLAN E.26](../../PLAN.md#sprint-e26---resolve-combined-classicapexlang-delivery-for-the-same-app) owns levels/assignment. [Setup](sprint_E.26_setup.md) records authority. All outcomes below are pending until linked to actual execution.

- [ ] R1: one application, two independently staged Classic/APEXlang contributions, one native release.
- [ ] R2: successful native verification and packaging, compatible pinned release/build.
- [ ] R3: combined deployment and safe repeat.
- [ ] R4: independent source/target and behavioral evidence preserving both intentions and existing data, fresh combined-candidate tests.
- [ ] R5: stale/conflicting-input rejection, corrected revalidation.
- [ ] R6: regular Oracle-documented path; no generated payload edits, bypass or custom replacement; no common-format staging, separate apps or separate releases.
- [ ] R7 alternative to R1–R5: explicit applicable Oracle documentation passage plus reproducible native evidence; report capability unavailable. Silence/local failure is insufficient.
- [ ] P15: affected coverage/cost/dependency audit and exact disjoint validation scope before construction; ordered Test integration then Regression smoke/unit/integration (new unit if support logic changes).
- [ ] P8/P9 and user execution instructions: actual demonstration, readable PPTX/walkthrough, manual, evidence index/gallery, archive, audited local commits and final origin publication. Closure only after every required outcome passes.

Investigation choices, not extra acceptance requirements: reuse frozen E.25 branches for reproduction, test global modes and native restage, investigate component scope and documented representation settings. These do not weaken the criterion or predetermine a limitation outcome.

## Current observations and pending acceptance

R1: independent frozen stages and same app identity are preserved in [source state](source-state.json), but no accepted combined native release exists. R2: the matching executable release/build and archive pin are [verified](tests/tool-pin-verification.json), while both combined verify modes fail in the [native record](sprint_E.26_tests.md). R3/R4: no combined package, deploy, repeat, target/behavior or retained-data acceptance exists. R5: corrected mixed candidate revalidation is unqualified. R6: no banned workaround or target mutation was introduced, but diagnostic compliance alone does not deliver the capability. R7: [Oracle source review](oracle-sources.md) supplies no qualifying explicit impossibility passage.

P15: [design](sprint_E.26_design.md) performs the dependency/coverage/cost audit before feasibility work. Full executable acceptance partition and ordered A3/B qualification remain pending a supported path, with no passing component fabricated. P8/P9 artifact work and review are detailed in the [audit](sprint_E.26_documentation_audit.md), [handover](sprint_E.26_handover.md), [gallery](screenshots/index.html) and [chat archive](chat/index.md). These do not replace the missing application demonstration or accept closure.

The Product Owner retained the exact criterion on continuation after interruption. The [remaining-requirement audit](remaining-requirements.md) records the unresolved native boundary and required external remedy.

The continuation also tried native SQL changelog output and both native recovery instructions. [Four additional executions](sprint_E.26_tests.md#additional-native-sql-output-mode-experiment) fail to establish R1/R2: regeneration drops the independent Classic stage, while retaining it leaves mixed verification failure in both modes. Native public setting descriptions supply no R7 statement. These are implementation investigation choices, not new acceptance criteria.

## Accepted closure checklist

- [x] Explicit Product Owner unsupported-outcome acceptance preserved in the closure decision and chat archive.
- [x] Original R1–R7 findings retained without changing a functional failure or missing proof to pass.
- [x] PLAN/backlog/board record Done for accepted investigation disposition, with closure links.

Final artifact, presentation, archive and publication checks are recorded in the documentation audit. Unchecked original functional criteria above describe unavailable capability under this accepted disposition.
