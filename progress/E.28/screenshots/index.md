# E.28 screenshot evidence

[HTML gallery](index.html) · [Requirements](../sprint_E.28_requirements_evidence.md)

## 1. Receiver starting state

[Capture](01-receiver-empty-start.png) · Requirements R1 · [Execution evidence](../sprint_E.28_setup.md)

The isolated GitHub window shows the empty sprint-owned 1.x repository before fixture preparation.

## 2. Forward receiving PR diff

[Capture](02-forward-pr-exact-diff.png) · Requirements R1, R3 · [Execution evidence](../tests/forward-pr-initial.json)

One receiving commit changes only the formatter return expression to trim the name. The PR targets main. This image supports diff review, not merge or check enforcement.

## 3. Forward native check succeeds

[Capture](03-forward-native-check-passed.png) · Requirements R3 · [Execution evidence](../tests/forward-hosted-initial.log)

The actual receiving-fixture check passed on the first forward candidate. No merge or enforced required-check claim follows from this screenshot.

## 4. Native protection is unavailable

[Capture](04-private-protection-unenforced.png) · Requirements R3 · [Execution evidence](../sprint_E.28_blockers.md)

GitHub explicitly warns that protection rules will not be enforced on this private repository. Both API alternatives also returned HTTP 403.

## 5. Actual receiving source in VS Code

[Capture](05-vscode-receiving-branch-formatter.png) · Requirements R1, R4 · [Execution evidence](../sprint_E.28_implementation.md)

The isolated training profile displays the saved formatter on receive/trim-name. This records source inspection, not a graphical cherry-pick or merge.

## 6. Offline manual in CLI mode

[Capture](06-offline-cli-mode.png) · Requirements R4, R7 · [Execution evidence](../tests/manual-cli-rehearsal.log)

The CLI acquisition instructions render readably in the actual local browser.

## 7. Mode switch jumps before repair

[Capture](07-mode-switch-jump-before-repair.png) · Requirements R4, R7 · [Execution evidence](../sprint_E.28_documentation_audit.md)

The inherited selector used hidden headings and jumped to a later chapter. This actual failure capture is preserved. The E.28 copy was repaired and rechecked.

## 8. Offline gallery navigation

[Capture](08-gallery-navigation.png) · Requirements R7 · [Execution evidence](../sprint_E.28_documentation_audit.md)

Thumbnail selection, Next and Previous return to the expected capture. The actual image is readable and opens at full resolution.

## 9. Mode switch preserves the shared section

[Capture](09-mode-switch-shared-section-restored.png) · Requirements R4, R7 · [Execution evidence](../sprint_E.28_documentation_audit.md)

After the repair, selecting VS Code shows its instructions at the same Prepare section. Switching back to CLI also preserves this section.

## 10. Published CLI mode

[Capture](10-published-cli-mode.png) · Requirements R4, R5 · [Execution evidence](../sprint_E.28_publication.md)

The deployed checkpoint page renders CLI instructions at the shared Prepare section. Reframed after display-size review so the shared heading remains fully visible.

## 11. Published VS Code mode

[Capture](11-published-vscode-mode.png) · Requirements R4, R5 · [Execution evidence](../sprint_E.28_publication.md)

Switching the deployed page to VS Code preserves the same shared section and URL anchor.

## 12. Graphical receiving branch dialog

[Capture](12-vscode-branch-from-receiver-main.png) · Requirements R1, R4 · [Execution evidence](../tests/vscode-forward-rehearsal.json)

Git Graph opens Create Branch at the exact receiver main base 82b4c07. The rehearsal branch preserves the actual PR and published main.

## 13. Graphical branch before selection

[Capture](13-vscode-receiver-branch-before-pick.png) · Requirements R1, R4 · [Execution evidence](../tests/vscode-forward-rehearsal.json)

The newly checked-out rehearsal branch and receiver main share 82b4c07 before cherry-pick. Source 1c12d62 is visible in partner history.

## 14. Graphical one-commit selection

[Capture](14-vscode-cherry-pick-record-origin.png) · Requirements R1, R4 · [Execution evidence](../tests/vscode-forward-rehearsal.json)

The actual Cherry Pick dialog identifies only source 1c12d62, Record Origin enabled and No Commit disabled.

## 15. Graphical receiving commit outcome

[Capture](15-vscode-one-pick-main-preserved.png) · Requirements R1, R4 · [Execution evidence](../tests/vscode-forward-rehearsal.json)

One new attributed rehearsal commit appears above preserved receiving main. Independent Git checks verify source bytes, exact count and trailer. No second PR or merge is claimed.

## 16. Native required check blocks pending candidate

[Capture](16-native-required-check-pending.png) · Requirements R3, R7 · [Execution evidence](../tests/forward-recovery-identities.json)

After strict protection was enabled, GitHub shows one required check pending and disables Merge pull request for the changed candidate on the same PR. This is a pending-state capture; the failing result is recorded separately.

## 17. Failed Oracle check prevents merge

[Capture](17-native-failed-check-merge-disabled.png) · Requirements R3, R7 · [Execution evidence](../tests/forward-blocked-merge.log)

The same forward PR now shows Required checks failing and disables Merge. The real merge request was refused with HTTP 405 because receiving-fixture is failing.

## 18. Forward recovery passes required checks

[Capture](18-forward-recovered-ready-to-merge.png) · Requirements R1, R3 · [Execution evidence](../tests/forward-pr-recovered-before-merge.json)

The same forward PR offers native merge after exact patch restoration, fresh Oracle checks and renewed receiving review.

## 19. Forward merge completes

[Capture](19-forward-native-merge-completed.png) · Requirements R1, R3 · [Execution evidence](../tests/forward-pr-merged.json)

Native GitHub reports the merged forward PR and resulting receiving main revision.

## 20. Reverse PR excludes diagnostics

[Capture](20-reverse-pr-three-files.png) · Requirements R2, R3 · [Execution evidence](../tests/reverse-pr-before-merge.json)

Three receiving commits change exactly three SQL files. The formatter uses the shared greeting limit.

## 21. Reverse candidate ready to merge

[Capture](21-reverse-reviewed-ready-to-merge.png) · Requirements R2, R3 · [Execution evidence](../tests/reverse-hosted.log)

Native GitHub reports a successful check and offers merge after receiving review.

## 22. Reverse receiving merge completes

[Capture](22-reverse-native-merge-completed.png) · Requirements R2, R3 · [Execution evidence](../tests/reverse-pr-merged.json)

Native GitHub visibly reports merged revision 0dc0cac after the checked receiving review.

## 23. Reverse graphical branch creation

[Capture](23-vscode-reverse-branch-dialog.png) · Requirements R2, R4 · [Execution evidence](../tests/vscode-reverse-rehearsal.json)

Create Branch targets historical receiver main 42cf951. Checkout was then performed explicitly through the branch context menu.

## 24. Reverse prerequisite selection

[Capture](24-vscode-reverse-prerequisite-pick.png) · Requirements R2, R4 · [Execution evidence](../tests/vscode-reverse-rehearsal.json)

Cherry Pick selects 764d39bc with Record Origin on and No Commit off.

## 25. Reverse graphical outcome

[Capture](25-vscode-reverse-three-picks.png) · Requirements R2, R4 · [Execution evidence](../tests/vscode-reverse-rehearsal.json)

Three actual graphical picks in dependency order exclude diagnostics. Git verifies exact tree equality with the real receiving PR and preserved local main.

## 26. Final reverse chapter in CLI mode

[Capture](26-final-reverse-cli-mode.png) · Requirements R4, R7 · [Execution evidence](../sprint_E.28_documentation_audit.md)

The repaired offline mode switch preserves shared chapter 4 in CLI mode. Smooth scrolling was removed to prevent an in-flight anchor transition selecting the preceding chapter.

## 27. Final reverse chapter in VS Code mode

[Capture](27-final-reverse-vscode-mode.png) · Requirements R4, R7 · [Execution evidence](../sprint_E.28_documentation_audit.md)

The repaired offline mode switch preserves shared chapter 4 in VS Code mode. Smooth scrolling was removed to prevent an in-flight anchor transition selecting the preceding chapter.

## 28. Published completed CLI lesson

[Capture](28-published-completed-cli.png) · Requirements R4, R5, R7 · [Execution evidence](../sprint_E.28_publication.md)

The deployed completed lesson renders in CLI mode at shared chapter 4. The CLI capture was reframed after checking heading readability.

## 29. Published completed VS Code lesson

[Capture](29-published-completed-vscode.png) · Requirements R4, R5, R7 · [Execution evidence](../sprint_E.28_publication.md)

The deployed completed lesson renders in VS Code mode at shared chapter 4. The CLI capture was reframed after checking heading readability.
