# E.30 VS Code desktop replay — 2026-12-09

Opened a disposable E.30 training workspace in VS Code’s temporary profile. Moved that window to **PA27JCV** using the macOS Window menu. After moving, the menu offered the other two displays and omitted PA27JCV. Rechecked that placement while the tagged SQL was open. The repository and terminal operations ran in the integrated terminal of that window.

## Review and release inspection

- Used a fresh primary clone, inspected the corrected feature check, fetched the partner using the local `partner/v1.0.0` tag name and began the receiving history block. The integrated terminal stopped at an interactive pager prompt. The receiving diffs remained pending until the pager closed.
- Added `GIT_PAGER=cat` and `GH_PAGER=cat` to the lesson’s dedicated review shell. Repeated the seven command blocks in VS Code in a second fresh clone. Both receiving diffs, the checked patch/minor promotions and both `develop` ancestry assertions completed without pager input. The integrated terminal displayed `E30_VSCODE_REVIEW_PASS`.
- Opened VS Code’s built-in Source Control Graph, selected `v1.1.0` with the branch-and-tag picker and opened `greeting_limit.sql` with Quick Open. The editor displayed `return 80;`. Independent Git inspection confirmed the opened training clone’s `HEAD` resolves to the release tag.

## Maintainer terminal handoff

- Created a second integrated terminal through **Terminal: Create New Terminal (With Profile)**, selected Bash and renamed the terminal **E30 Native**. The preflight refused the companion checkout before sparse expansion or replay provisioning. Pasted the revised checkout path prompt and verified that it displayed the public APEX_CICD progress origin for the prepared sparse checkout.
- The walkthrough now identifies Terminal A and Terminal B in VS Code mode and checks the progress origin before any changes. The accepted replay proceeded from the correct checkout.

[Updated VS Code manual](../sprint_E.30_user_manual.html?mode=vscode) · [Bug register](../../../BUGS.md#bug-103--e30-receiving-walkthrough-pauses-in-the-integrated-terminal-pager)

## Native SQLcl migration from VS Code

E30 Native acquired all six corrected archives and matched each checksum, source commit, full file inventory and file bytes. On a fresh E30_MIGRATION/830002 target, pinned SQLcl 25.4.1.0, build 25.4.1.022.0618, completed Foundation expansion alongside 40 legacy read/write pairs. The Hello and World interruption calls produced their expected markers and both independent rollback assertions passed. Each window recorded 100 unaffected requests. The native Hello cutover logged 4 maintenance and 36 recovered samples, and the World cutover logged 3 maintenance and 37 recovered samples. Both configurations, the original history, and 368 exact successful requests were preserved. Reapplying World ran zero changesets. The documented selected-target cleanup removed app 830002 and its role file.

## Native authoring, fixtures and cleanup

Ran the full authoring companion in VS Code using a disposable E30_AUTHOR_REPLAY/830003 target. Exported, committed, staged, verified, froze and packaged both increments. The locally frozen Git distributions matched all 57 patch and 61 minor archive files. Both receiving fixtures passed from E30 Native. The target cleanup removed the author app and schema. An independent Oracle inventory confirmed that no migration, author or receiving fixture schemas remained, and the shared E1_DEV_C workspace stayed available. The guarded local cleanup removed the native scratch tree and preserved the replay logs. **Workspaces: Close Workspace** returned the temporary VS Code window to Welcome.

The local Markdown and HTML were regenerated. All 40 main and 12 authoring companion Bash blocks parsed. The static documentation check and four E.30 native-helper unit tests passed. The walkthrough retained the prior authenticated APEX browser submission evidence and inspected the existing GitHub PRs. [Previous browser result](post-closure-replay-2026-12-08.md#native-authoring-and-apex-replay) · [Static checks](document-static-check.json)
