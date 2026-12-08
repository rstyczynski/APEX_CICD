# E.27 first-time maintainer walkthrough

## Start with the problem — slides 1–2

The 1.x fixture has fixed extra spaces in a greeting name. We want only that one SQL fix in 2.x. Then three dependent changes come back to 1.x while a separate diagnostic stays on 2.x. The [manual](user_manual.md) introduces the problem and Git terms; the [team guide](../../docs/foundation-partner-transfer-guide.md) owns all copyable commands and complete SQL.

## Start in a known place — slides 3–4

Use the guide's ordinary-terminal training-area step. GitHub access and Git are prerequisites; no APEX_CICD checkout is needed for the local Git lesson. Keep the same terminal for both lessons. Each command group names its receiver and whether it reads GitHub or changes local files. The later Oracle section explicitly requires the prepared project terminal and checks its files before running.

## Receive one fix — slides 5–6

Sender is 1.x, receiver is local 2.x. Open the recorded 2.0.0 baseline, create local main, fetch partner main and inspect the chosen formatter diff. Apply source training/e27/trim with -x. Stop at the visible count of 1, the trim-only diff and the source attribution. The recorded real Oracle assertion fails before the fix and passes afterward.

## Receive related SQL — slide 7

Sender is 2.x, receiver is local 1.x. Define the length limit, use it in the formatter, and install the pieces in order. Select training/e27/limit, training/e27/formatter and training/e27/install, excluding diagnostics source training/e27/diagnostics. Stop at count 3, the intended file list, source attribution and the explicit message PASS: diagnostics.sql was left behind. Rehearsal receiving IDs can differ from the original published example.

## Verify behavior and recognize limits — slides 8–10

Follow the guide's complete SQL reference and prepared-project checks before the Oracle command. The new Git lesson alone does not establish a new Oracle pass. The qualified release inputs and original A2/A3/B2/B3 evidence remain source-bound. Review COMMON_PASS, line markers, E27_COMPLETE and the final zero-failure summary. Original greeting/settings survive. Missing prerequisites refuse installation.

## Review the next steps — slides 11–12

Current PLAN assigns receiving PRs to E.28, the running APEX/page/migration demonstration to E.29, and the full branch workflow to E.30. Review the [engineering response](sprint_E.27_handover_review-1-response.md), actual guide and receiving outputs. The developer rehearses every code block, but no first-time teammate usability pass or Product Owner handover acceptance is assumed. The [handover](sprint_E.27_handover.md) records the pending decision.
