# E.27.1 screenshot evidence index

Actual VS Code window captures in execution order. [Gallery](index.html), [requirements](../requirements-evidence.md), [implementation](../sprint_E.27.1_implementation.md). Actual failed capture attempts remain labeled. Historical imported author labels in early captures are original source metadata. No capture is presented as Oracle execution.

## shot-01 — Fresh 1.x clone

VS Code opened the freshly cloned synthetic 1.x repository. This initial main followed published history; release selection and local-main recreation follow.

Requirements: R1. [Full image](01-fresh-1x-clone.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-02 — Select the historical 1.x release

The checkout picker selects v1.1.0 at f9ee14a. The local main pointer is subsequently recreated at that tag.

Requirements: R1. [Full image](02-select-1x-baseline-tag.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-03 — Original formatter

The real SQL formatter is open on training main before the whitespace change.

Requirements: R1 R2. [Full image](03-original-formatter-on-main.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-04 — Review the whitespace change

Source Control shows the edit from p_name to trim(p_name) before staging.

Requirements: R2 R3. [Full image](04-whitespace-fix-diff.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-05 — Source commit recorded

The graphical commit action completed. This early capture precedes the synthetic mailmap display refinement.

Requirements: R2. [Full image](05-source-fix-committed.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-06 — Git Graph marketplace

The exact marketplace result is mhutchie.git-graph version 1.30.0.

Requirements: R6. [Full image](06-git-graph-marketplace.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-07 — Tagged source history

The source history shows training main and e27-whitespace-fix on the new fix. Historical imported commit author labels precede the mailmap display refinement.

Requirements: R2. [Full image](07-tagged-source-history.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-08 — Select the historical 2.x release

The checkout picker selects v2.0.0 at c590048. The new local main starts there.

Requirements: R1. [Full image](08-select-2x-baseline-tag.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-09 — Add the local partner remote

The remote form points to the fresh 1.x training clone. Fetch Immediately is selected.

Requirements: R2. [Full image](09-add-forward-partner-remote.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-10 — Fetched partner, unchanged receiving main

Git Graph displays partner/main and the source tag while receiver main remains at v2.0.0. User Details shows only the synthetic training identity.

Requirements: R2 R3. [Full image](10-forward-partner-fetched-main-unchanged.png) · [Execution evidence](../tests/forward-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-11 — Compare before transfer

The real diff compares receiving c590048f on the left with source f3f02446 on the right. Only the formatter change is the selected fix.

Requirements: R3. [Full image](11-forward-before-source-target-comparison.png) · [Execution evidence](../tests/forward-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-12 — Record Origin before applying

The cherry-pick confirmation selects f3f02446, Record Origin checked and No Commit unchecked.

Requirements: R3. [Full image](12-forward-cherry-pick-record-origin.png) · [Execution evidence](../tests/forward-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-13 — Receiving commit records the source

The new receiver 736f47fc has baseline parent c590048f and an origin trailer naming f3f02446.

Requirements: R3. [Full image](13-forward-receiver-origin-attribution.png) · [Execution evidence](../tests/forward-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-14 — Compare after transfer

The source-to-receiver comparison omits format_message.sql because those bytes now match. Other line-specific files still differ.

Requirements: R3. [Full image](14-forward-after-comparison-formatter-absent.png) · [Execution evidence](../tests/forward-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-15 — Create the limit prerequisite

The real greeting_limit.sql contains the function returning 80. The file was saved and staged before the temporary UI interruption; capture 16 records its later completed commit.

Requirements: R2 R4. [Full image](15-reverse-prerequisite-sql-edit.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-16 — Prerequisite commit recorded

The saved greeting_limit.sql was committed as Define greeting name limit and tagged e27-define-limit.

Requirements: R2 R4. [Full image](16-prerequisite-committed.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-17 — Unsuccessful diagnostics creation attempt

An intended New File action instead left the folder Rename input active. The native warning says leading or trailing whitespace was detected in the file or folder name. This unsuccessful attempt is retained as recovery context; captures 18–20 show detection, restoration and the actual diagnostics file.

Requirements: R2 R4. [Full image](17-unrelated-diagnostics-sql.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-18 — Detect a misfocused folder rename

Source Control shows SQL files as moved/deleted after a mistaken Explorer rename. No such change was committed.

Requirements: R2 R4. [Full image](18-detected-training-folder-rename.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-19 — Restore the SQL folder

Explorer again shows sql and the original source files after the native Rename recovery.

Requirements: R2 R4. [Full image](19-training-folder-restored.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-20 — Save the independent diagnostics function

The actual sql/diagnostics.sql contains the source-only 2.x diagnostic. It is committed separately between prerequisite and use.

Requirements: R2 R4. [Full image](20-unrelated-diagnostics-saved.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-21 — Review the formatter dependency

Source Control shows the length check using greeting_limit while retaining trim(p_name).

Requirements: R2 R4. [Full image](21-dependent-formatter-diff.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-22 — Review installer dependency order

The installer diff inserts @@greeting_limit.sql before @@format_message.sql.

Requirements: R2 R4. [Full image](22-installer-ordering-diff.png) · [Execution evidence](../sprint_E.27.1_implementation.md) · [Acceptance checklist](../requirements-evidence.md)

## shot-23 — Inspect all four tagged source commits

Git Graph shows the exact four source commits and tags, including diagnostics between the selected dependent changes.

Requirements: R2 R4. [Full image](23-reverse-four-source-tags.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-24 — Revisit clean receiving 1.x main

The later real capture shows 1.x main still at its whitespace fix, with synthetic author display. This is a later repeat of source-history inspection.

Requirements: R1 R4 R5. [Full image](24-reverse-receiver-start-clean.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-25 — Add local 2.x as partner

Repository Settings specifies the other fresh clone as partner, with immediate fetch enabled.

Requirements: R2 R4. [Full image](25-add-reverse-partner-remote.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-26 — Fetched reverse history before main changes

The four source tags are available while receiving main remains at the whitespace fix.

Requirements: R2 R4. [Full image](26-reverse-fetched-before-main-change.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-27 — Comparison partly obscured by settings

The correct source/receiver revisions are selected, but the settings overlay obscures file names. Capture 29 supersedes this view for readability.

Requirements: R4. [Full image](27-reverse-before-selected-and-excluded-files.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-28 — Unsuccessful diff opening while overlay remained

This capture still shows the graph behind settings. It is not evidence that the formatter diff was opened; capture 30 records that action.

Requirements: R4. [Full image](28-reverse-before-formatter-diff.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-29 — Inspect all reverse file differences

The unobstructed comparison lists diagnostics, the three selected SQL files and line-specific API/contract differences before transfer.

Requirements: R4. [Full image](29-reverse-before-unobstructed-comparison.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-30 — Inspect formatter before transfer

The real before-transfer SQL diff shows that receiving 1.x lacks the length check already present in sending 2.x.

Requirements: R4. [Full image](30-reverse-before-formatter-visible-diff.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-31 — Inspect installer before transfer

The real installer diff shows greeting_limit.sql must precede the formatter.

Requirements: R4. [Full image](31-reverse-before-installer-visible-diff.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-32 — Inspect the excluded diagnostic

The source commit adds the independent line_diagnostic function. This is the change left on 2.x.

Requirements: R4. [Full image](32-inspect-excluded-diagnostics-source.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-33 — Select prerequisite first

Cherry-pick confirms source 09d46586 with Record Origin enabled.

Requirements: R4. [Full image](33-reverse-pick-1-define-limit.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-34 — Select dependent formatter second

Cherry-pick confirms source f5e1a118 with Record Origin enabled, after the prerequisite.

Requirements: R4. [Full image](34-reverse-pick-2-use-limit.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-35 — Select installer ordering third

Cherry-pick confirms source 481e3635 with Record Origin enabled. The diagnostics source is never selected.

Requirements: R4. [Full image](35-reverse-pick-3-installer-order.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-36 — Receive all three selected changes

Receiving main advances through the three selected native Git commits. The unrelated source diagnostics commit remains on the source line.

Requirements: R4. [Full image](36-reverse-three-selected-commits-applied.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-37 — Inspect received installer origin

Receiving 7f074e09 records source 481e3635 and parent 5c5720f3.

Requirements: R4. [Full image](37-received-installer-origin.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-38 — Inspect received formatter origin

Receiving 5c5720f3 records source f5e1a118 and parent 39964bab.

Requirements: R4. [Full image](38-received-formatter-origin.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-39 — Inspect received prerequisite origin

Receiving 39964bab records source 09d46586 and has the original receiving whitespace fix as parent.

Requirements: R4. [Full image](39-received-prerequisite-origin.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-40 — Compare final source and receiver

The complete source/receiver comparison shows no difference in greeting_limit.sql, format_message.sql or install.sql. Diagnostics remains different, along with line-specific API/contracts.

Requirements: R4. [Full image](40-reverse-final-source-receiver-comparison.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-41 — Show diagnostics exists only in source

The real file comparison shows diagnostics.sql on sending 2.x and absent on receiving 1.x.

Requirements: R4. [Full image](41-diagnostics-excluded-from-receiver.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)

## shot-42 — Inspect final receiving file tree

Explorer lists the received prerequisite, formatter and installer under sql, with no diagnostics.sql.

Requirements: R4. [Full image](42-final-receiver-formatter-and-file-tree.png) · [Execution evidence](../tests/final-git-observation.log) · [Acceptance checklist](../requirements-evidence.md)
