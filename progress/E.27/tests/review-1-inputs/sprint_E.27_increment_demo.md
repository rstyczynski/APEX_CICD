# E.27 developer walkthrough

## Goal and starting state — slides 1–4

Use the [team guide](../../docs/foundation-partner-transfer-guide.md) as the complete operating procedure, including full SQL before invocation. It owns prerequisites, exact native commands, expected outputs, recovery and release identities. The two private repository tags reproduce independent legacy 1.1.0 and template/name 2.0.0 contracts. The recorded prepared lab is Oracle through apex-cicd/apex-db; Actions uses separate disposable services. No APEX browser work occurs in E.27.

## Transfers — slides 5–7

Follow “Rehearse the recorded transfers in fresh clones” in the guide. The forward count is exactly one and its SQL diff adds trim(p_name). The reverse count is three, prerequisite first, with diagnostics.sql absent. The native source-to-receiver mapping in tests/transfer-map.json identifies the original exercise; new rehearsal receiving SHAs differ naturally. Run the explained fixture verifier to see COMMON_PASS and the appropriate line marker, then E27_COMPLETE.

## Evidence and limits — slides 8–11

Inspect the guide's expected whitespace failure, missing-prerequisite refusal and actual receiving query results. Review all four source-bound releases and the final A2/A3/B2/B3 logs in the [test report](sprint_E.27_tests.md). A3 independently executes every published archive and compares its SQL bytes with tagged Git. The original deployed/released peer baseline stays unchanged, with the explicit distinction that main can contain unreleased maintenance work. These are SQL simulations. E.28 and E.29 remain separate.

## Product Owner review — slide 12

Inspect the [checklist](requirements-evidence.md), actual guide, release links and receiving diffs. The [handover](sprint_E.27_handover.md) records the live observations and pending managed acceptance. The matching [twelve-slide deck](sprint_E.27_increment_demo.pptx) is supporting material; the guide remains authoritative for operating steps. Approval is not inferred from passing tests or silence.
