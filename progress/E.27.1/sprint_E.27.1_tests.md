# E.27.1 verification record

Test: none. Regression: none, explicitly required by [PLAN](../../PLAN.md#sprint-e271---replicate-the-e27-walkthrough-in-vs-code). No automated test gates or regression suites were run. The [requirement checklist](requirements-evidence.md) records mandatory documentation and real graphical observation coverage.

## PBI-132 observations

Forward actual VS Code replay succeeded through clone, immutable release checkout, source edit, staging/commit/tag, local partner fetch, comparison, single cherry-pick with Record Origin and receiving attribution. The [read-only Git observation](tests/forward-observation.log) confirms one receiving commit above v2.0.0 and its exact original SHA. The formatter matches the source after the transfer. This proves native Git behavior on these clones, not Oracle execution.

Reverse actual execution completed after native UI access recovered. Source four-commit order includes independent diagnostics between prerequisite and use. The three individual cherry-picks used Record Origin and receiving details were inspected. The [final Git receipt](tests/final-git-observation.log) confirms exact order/count/source trailers, matching three selected SQL files, diagnostics absent in 1.x and present in 2.x, both version-specific APIs equal their own baselines, and clean working trees. The UI interruption and accidental folder rename were recovered before completion; neither is represented as a product Git failure.

Offline gallery rendering/navigation and evidence links were exercised in native Chrome. All 42 captures were inspected at 1200-pixel gallery width; obstructed attempts 27–28 are explicitly superseded by 29–31. All 20 final slide renders were inspected at 1280×720. The paired archive, link and presentation-package checks pass as recorded in tests/artifact-verification.json. These checks do not replace functional Git observations. R5 remains a recorded historical privacy deviation requiring disposition, not a passing acceptance result.

## Artifacts

[Forward observation log](tests/forward-observation.log), [structured forward receipt](tests/forward-observation.json), [final native Git receipt](tests/final-git-observation.json), [selected receiving diff](tests/final-selected-receiver.diff), [screenshot index](screenshots/index.md), [chat index](chat/index.md). The forward receipt contains exact read-only Git results; no test-run log is manufactured for the none/none selection.
