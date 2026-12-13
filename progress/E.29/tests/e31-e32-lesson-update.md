# E.29 lesson integration with E.31 and E.32 — 2026-12-13

## Scope and traceability

Lesson edition 3.3.0 updates both CLI and VS Code modes of the PBI-129 receiving-and-deployment exercise. E.31 / PBI-136 owns the default stack lifecycle and private password cache; E.32 / PBI-137 and PBI-138 own selected tools and read-only readiness. The shared prerequisites remain the installation authority. E.29 uses the fixed 3.3.0 helper tag and retains its application releases, native Git/SQLcl commands and per-run cleanup.

Applicable requirements are SRS FR-5 (release flow), FR-6 (isolation/recovery), FR-7 (compatibility), FR-11 (developer journey), FR-13 (native automation), FR-14 (both tutorial modes), and NFR-1/2/3/4/5/6 (private access, reproducibility, observable checks, configuration authority, qualified SQLcl and fixed sources). FR-15 live publication is pending for this edition. [SRS](../../../docs/srs.md#functional-requirements) · [Tutorial release checklist](../../../docs/tutorial-quality-guide.md#release-checklist) · [Lesson and changelog](../sprint_E.29_lesson.md#version-history)

## Checks and boundaries

The change replaces the retired rebuild instructions and scratch PATH/password examples, links the current setup procedures, selects Java 21.0.12.1+1 and SQLcl 25.4.1.022.0618 through Foundation, and checks each actual baseline/merged project checkout against the default local instance. The complete readiness SQL is carried from the E.32 reference. The operator-supplied PDB route explicitly retains its own existing guards and does not claim E.32 local-instance qualification.

Validation results are recorded below. No stack creation, replacement, credential retrieval, schema reset, hosted PR, PROJECT deployment or run-owned cleanup is authorized by the documentation check itself. Prior native receipts qualify their recorded editions, not this new command sequence.

## Release checklist status

The Product Owner requested GitHub Pages publication after the local update. Targeted qualification now covers the changed setup/readiness and unpublished per-run helpers. The following fresh/reused checks replace the earlier local-only pending assessment. Source tag and live deployment receipts are recorded after publication. No full new receiving PR or upgrade is claimed by this setup-focused replay.

## Executed local validation

`expand_user_manual.py` and `build_user_manual.py` completed successfully, regenerating the manual Markdown, self-contained HTML and the complete operating sequence in the increment walkthrough. `check_documents.py` passed after the final edit: 58 Bash blocks parsed, 236 documents and 80011 local links checked, both generated SQL expansions synchronized, standalone walkthrough synchronized, and 8 embedded JavaScript blocks syntax-checked. The expanded readiness SQL matches the E.32 reference. Both sign-in points now use the E.31 private-cache command. `git diff --check -- progress/E.29` passed. These are source/static checks, not browser or native execution receipts.

## Publication qualification — 2026-12-13

**Passed, fresh native setup.** A new sparse GitHub main clone supplied the existing scripts; the exact prospective 3.3.0 helper files were overlaid for qualification. In a new run folder, all ten E.29 tool checks passed, initialization allocated schema/app E29_RUN_829139/829139, and saved connection e29_target. The selected Java build was 21.0.12.1+1 and SQLcl release/build 25.4.1.0/25.4.1.022.0618. The local target was apex-cicd, apex-db/apex-ords, FREE/FREEPDB1, database 23.26.3.0.0, APEX 24.2, loopback ports 1521/8080. Foundation readiness passed all 21 checks for actual partner baseline cbca1452d3fb58f43bb0435e6cacc82d4f2c4f11 and the retained E.32 E.29 metadata checkout f9692bf561ee2c9865efe8b939861a1beeb71741.

**Passed, native deployment and browser.** The published 1.1.4 archive deployed 36 changesets into the generated mapping. A repeat deployed zero, with 36 previously run. An isolated Chrome context authenticated ordinary LAB_USER from its existing private home cache and displayed Create greeting. Passwords and login fields were not captured. [Browser receipt](e31-e32-330/app-browser.json) · [Baseline capture](e31-e32-330/fresh-baseline-app.png).

**Passed, restart and cleanup.** Repeating the displayed start command removed only the owned baseline app/schema and allocated E29_RUN_829179/829179. The displayed cleanup removed that second target and its SQLcl connection/mapping. The other app-ID inventory matched before/after. The stack, workspace, private home caches and exercise checkout were retained. No replacement or all-stack destruction ran.

**Passed, rendered copy and navigation.** Isolated Chrome exercised both candidate modes at 1440 and 390 pixels: all visible images loaded, no horizontal overflow or JavaScript errors, command copying matched the source, chapter copying reopened the correct mode in a fresh tab, switching modes retained the chapter, and the footer contained only 3.3.0. [Structured receipt](e31-e32-330/candidate-browser.json) · [CLI-start capture after mode switch](e31-e32-330/candidate-cli.png) · [VS Code-start capture after mode switch](e31-e32-330/candidate-vscode.png). Both actual copied readiness commands passed all 21 checks and returned FOUNDATION_READY in separate fresh minimal-PATH Bash sessions, using the existing descriptor with the same default instance fields.

**Reused evidence and boundaries.** The unchanged Git receiving/hosted PR and native upgrade actions retain [the actual integrated-terminal/hosted PR replay](vscode-published-2.1.0-replay.md), [E.29 functional evidence](../sprint_E.29_tests.md) and BUG-183's recorded dynamic-target baseline/update/restart results. This update changes no APEX export, package, Git receiving behavior, source selection or production workflow. Existing E.32 source tag training/e32/readiness-candidate-v2 supplies unchanged tool setup and native read-only queries; [E.32 publication qualification](../../E.32/sprint_E.32_publication.md) retains the exact acquisition/setup/build-refusal/recovery results. E.31's post-closure replacement/deletion paths remain outside the replay, as explicitly recorded in its reference. The new helper release is required because the prior local lesson named an unpublished 3.2.2 tag; publication creates training/e29/walkthrough-v3.3.0 instead of shipping that broken clone.

The first sandboxed readiness attempt could not inspect the Podman VM and refused a /tmp report path traversing the macOS /tmp symlink. Repeating with approved native access and canonical /private/tmp output passed. These were execution-environment failures, not passing lesson receipts. Browser startup likewise required approved native access. No failed attempt is counted as a pass.

## GitHub Pages deployment

The qualified source is c355518b35670c4b0dead504a786d4e3357993e9 on codex/e29-lesson-3.3.0 and fixed tag training/e29/walkthrough-v3.3.0. A fresh sparse clone of that public tag contained byte-identical qualified target helpers. Generator CSS and shared mode/copy/navigation inputs also match the tagged source. Main and the original checkout's Git index were not changed by publication.

Pages commit 5b80778fe6ad0d8325019089c9e2429091bc1071 changes only training/foundation/apex-page-transfer-and-migration/index.html on the latest gh-pages baseline. [Native deployment](https://github.com/rstyczynski/APEX_CICD/actions/runs/49155148050) completed successfully; Pages reports built for that exact commit with no error. The initial propagation check correctly observed old 3.2.1 bytes and is retained separately.

Both final canonical mode URLs returned HTTP 200 and exactly matched candidate SHA-256 f62ed47ed9f21cb5c299c1ecb8a7554f0e114bd94f6e7e32724ef021662a553a. Isolated Chrome repeated the two-mode/viewport/image/clipboard/chapter/mode-switch/version checks against the actual deployed site. [HTTP receipt](e31-e32-330/live-http.json) · [Browser receipt](e31-e32-330/live-browser.json) · [Build receipt](e31-e32-330/pages-build.json) · [Publication summary](e31-e32-330/publication.json).

Both live footer links opened the tagged GitHub changelog and its 3.3.0 heading. Index backlinks opened the training index with the corresponding direct mode entry present. Both legacy alias URLs preserved their mode and chapter while redirecting to the canonical edition. Clipboard-denied chapter copying opened the correct fallback prompt in each mode. [Navigation receipt](e31-e32-330/live-navigation.json). The first fallback test deadlocked by awaiting the click before dismissing its modal prompt; fixing the test's dialog handler resolved that harness error without a product change.
