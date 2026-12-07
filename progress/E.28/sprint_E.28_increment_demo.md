# E.28 receiving-PR demonstration

## Goal and starting state

Continue the Foundation lesson with reviewable receiving branches and Oracle evidence before integration into main. [PBI-131](../../BACKLOG.md#pbi-131-validate-partner-sql-transfers-through-receiving-pull-requests) promises one SQL fix forward and an ordered dependent selection back with diagnostics excluded. This checkpoint demonstrates the verified forward PR and the actual account limitation. The complete end-to-end demonstration remains pending and is not accepted.

Prerequisites: authenticated access to the private sprint labs, the prepared Oracle container for independent reruns, Git/GitHub CLI, and an isolated browser/editor window. Use the complete [switchable manual](sprint_E.28_user_manual.html?mode=cli) for acquisition, selection, review, recovery and pending reverse instructions. [Handover](sprint_E.28_handover.md) records observations and limits. [Gallery](screenshots/index.html) links actual interactions; [chat](chat/index.html) preserves accessible conversation.

## 1. Explain scope and native responsibilities

Slides 1–4 introduce scope and architecture. Git owns source selection/history, GitHub owns PR diffs, Actions checks and native merge enforcement, and Oracle executes the fixture contracts. This is the existing SQL training simulation. E.29 owns the APEX deployment. State the actual baseline: 1.x main 42cf951, 2.x main 82b4c07, forward PR head 83ae48a, initial merge candidate 2b49ed7. Main has not received the fix yet.

## 2. Inspect the selected correction

Slides 5–7. Open [forward Files changed](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/pull/1/changes). Show target main, branch receive/trim-name, one commit and one SQL file. Read the actual return expression before/after. Open **Commits** and the source attribution. Open the receiving clone's sql/format_message.sql in the isolated VS Code window and show the receiving branch. Shared checkpoint: selection does not change receiver main until merge.

For CLI inspection, GitHub CLI reads the actual PR and does not create another one:

```bash
cd "$(git rev-parse --show-toplevel)"
gh pr diff 1 --repo rstyczynski/APEX_CICD_E.28_Foundation_2x
gh api repos/rstyczynski/APEX_CICD_E.28_Foundation_2x/pulls/1/commits --jq '.[] | {sha,message:.commit.message}'
```

Expected: one formatter return change and the source trailer naming 1c12d620f2263e3962493669cd31bd6c1ff5e966. These inspection commands have been used on the actual PR; graphical branch-creation/checkout and one cherry-pick were independently replayed on `rehearsal/trim-name-vscode`, with exact Git checks in [the receipt](tests/vscode-forward-rehearsal.json).

## 3. Inspect executed tests and receiving review

Slides 8–9. Open **Checks**, select receiving-fixture and inspect the successful result. Show the recorded TESTED_CANDIDATE in the hosted log, then the developer/maintainer evidence comment in Overview. Explain scenarios: ordinary/trimmed greeting, atomic failure, retained greeting/configuration, 2.x history/detail and invalid-template behavior. Local Oracle runs use fresh owned schemas and cleanup. The actual workflow uses a fresh hosted Oracle Free service. GitHub attaches the check to head while testing the temporary merge commit.

The `code` command must be on PATH to view retained output:

```bash
code progress/E.28/tests/forward-developer.log
code progress/E.28/tests/forward-hosted-initial.log
```

Expected local markers: COMMON_PASS, LINE_2_PASS, TRANSFER_PASS, E28_COMPLETE. These log views support earlier execution; they do not themselves rerun Oracle. Full executable SQL and independent rerun instructions are in the test/implementation records, with pending qualifications explicitly identified.

## 4. Show the actual limitation

Slides 10–11. Open the native [protection creation page](https://github.com/rstyczynski/APEX_CICD_E.28_Foundation_2x/settings/branch_protection_rules/new). Read GitHub's warning that rules will not be enforced on this private repository. Show the retained API failure in the [blocker audit](sprint_E.28_blockers.md). Explain that green checks do not prove native merge enforcement. The required same-PR refusal/recovery remains pending the account-owner decision. Do not click merge or create an unenforced rule as a substitute.

## 5. Continue the reverse and final handoff after capability is available

Slides 12–14. The manual's reverse section preserves the exact original selection and exclusion. After the forward merge, develop 2.x source main and record its actual replayed SHAs. Receive the three prerequisites in order onto a new 1.x branch, omit diagnostics, create/review/check/merge its PR and record the actual resulting main revisions for E.29. Qualify 80/81-character boundaries and the preserved 1.x API. Demonstrate refusal/recovery on the same PR with fresh current-candidate checks and refreshed review.

Run the ordered A2/A3/B2/B3 gates, verify both manual modes locally and on Pages, inspect every final slide and perform the complete live journey before closing. No reverse merge or final handoff is available in this checkpoint.

## 6. Invite inspection

Slide 15 closes with Questions. The actual Product Owner response must be recorded verbatim or faithfully attributed when supplied. No satisfaction or acceptance is inferred from silence. The [requirement audit](sprint_E.28_blockers.md) identifies every incomplete group and the exact external decision needed next.
