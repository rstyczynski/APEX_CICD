# E.27.1 requirement-to-evidence checklist

[PLAN](../../PLAN.md#sprint-e271---replicate-the-e27-walkthrough-in-vs-code) assigns [PBI-132](../../BACKLOG.md#pbi-132-replay-e27-graphically-in-vs-code-with-an-illustrated-walkthrough). The [execution contract](sprint_E.27.1_setup.md) records the reused [E.27 design](../E.27/sprint_E.27_design.md) and [manual](../E.27/sprint_E.27_user_manual.md). This checklist distinguishes accepted outcomes from tooling choices.

## Mandatory acceptance

R1. Fresh training clones and the same release starts, SQL, sequence and tags as E.27. Source: PLAN E.27.1 and PBI-132. Observed: both repositories cloned with VS Code Git: Clone, checkout v1.1.0/v2.0.0 and local main recreated at those tags. Captures 01–03 and 08. Both source construction and reverse reception are verified in captures 23–42 and the final Git receipt.

R2. Actual graphical SQL editing, staging, commits, readable tags, partner remotes and fetching. Source: PBI-132 description and PLAN replica rule. Observed for forward: captures 03–13. Reverse source construction completed after the temporary interruption recovered; 23 shows the four actual source commits/tags. Captures 25–42 cover reverse remote/fetch, inspection, ordered reception, attribution and final state.

R3. Exactly one forward fix with attribution and before/after comparison. Source: PBI-132 Test and E.27 manual section 2. Observed: 11 shows receiving baseline versus source formatter; 12 selects only the fix with Record Origin; 13 shows the receiving source trailer; 14 compares received/source snapshots with formatter absent from differences. [Read-only observation](tests/forward-observation.log) confirms one commit over v2.0.0 and its exact source SHA. This proves Git transfer, not Oracle behavior.

R4. Three dependent reverse changes, prerequisite order, diagnostics excluded and original line-specific APIs preserved. Source: PBI-132 Test and E.27 manual sections 3–4. Verified by actual graphical construction and reception, captures 23–42 and the [final Git receipt](tests/final-git-observation.log). It records exactly three receiving source trailers in prerequisite order, byte equality of the three selected SQL files, diagnostics absent in receiver/present in source, and each API unchanged from its own baseline. Earlier E.27 evidence is not substituted for this replay.

R5. Real isolated VS Code window captures, synthetic training content, legible at intended size, no sensitive data in retained images/chat/tools. Source: PBI-132 description/Test and USER_PREFERENCES privacy entry. Window-only screenshots 01–42 exist and show synthetic SQL training data. Early captures retain imported historical author names; later Git mailmap display uses a synthetic author identity. Initial app selection observed unrelated window metadata before any screenshot, and a native clone destination dialog exposed unrelated folder labels through accessibility text. Capture stopped at those points. Later browser app selection similarly returned unrelated sign-in tenant metadata before a separate gallery window was opened. No credentials were entered and no screenshot of those unrelated windows was taken. Versioned archives redact unrelated metadata explicitly. Earlier service/tool records cannot be removed by editing local archives. Consequently the original all-chat/tool-output privacy criterion cannot be truthfully marked met; its deviation requires a Product Owner disposition after the complete reviewable delivery is available.

R6. Explain required extensions and any unavoidable terminal actions. Source: PBI-132. Observed VS Code 1.147.0 and marketplace Git Graph 1.30.0. Git Graph supplies Record Origin absent from this VS Code build’s built-in cherry-pick implementation. The training author/mailmap preparation used local Git configuration commands and must be disclosed. Core edits, commits, tags, fetch and forward cherry-pick were graphical.

## Mandatory execution and handover

R7. No new analysis/design and no test/regression gates. Source: explicit PLAN E.27.1 description and none/none fields. Applied. Documentation/functional observations remain required; no tests/run.sh execution is claimed. Historical E.27 Oracle results retain their original scope.

R8. Offline screenshot gallery with ordered groups, overview, previous/next, original images, captions, requirement/evidence links and link/render checks. Source: current Product Owner execution instructions, Screenshot gallery. Implemented in [gallery](screenshots/index.html) and [evidence index](screenshots/index.md). Desktop Chrome file:// review verified overview, adjacent and keyboard navigation, original image opening and a linked final-Git evidence record. Static link validation and final visual review are recorded in the audit.

R9. Timestamped paired conversation exports, separate tool details, structured source, indices and exact coverage. Source: current Product Owner Chat history archive instructions. Initial native app-server thread/read snapshot succeeded outside the sandbox. [Archive index](chat/index.md) records coverage. Refresh after interruption/retry and before final response; readable views exclude reasoning/instructions/accounting.

R10. Walkthrough, manual, presentation, direct demonstration, P8 audit, local commits, recorded closure and final push to APEX_CICD origin. Source: current execution instructions and RUP_patch P8/P9. Both replay directions are verified. Walkthrough/manual/deck/gallery and native Git evidence exist; final visual/link/archive audits and local commits are recorded in the audit. PLAN remains Progress until all accepted outcomes, including the R5 privacy deviation disposition, permit closure.

## Implementation choices

An empty named VS Code profile, local partner remotes and Git Graph are implementation choices supporting R1–R6. The dedicated private [APEX_CICD_E.27.1 repository](https://github.com/rstyczynski/APEX_CICD_E.27.1) is authorized sprint infrastructure, not an acceptance criterion requiring extra releases. No former sprint remote is changed. No SQLcl PROJECT processing occurs, so NFR-5’s compatibility gate is not invoked.
