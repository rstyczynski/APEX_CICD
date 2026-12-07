# E.27 implementation in progress

The approved SQL-only [design](sprint_E.27_design.md) is being implemented in private repositories [Foundation 1.x](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_1x) and [Foundation 2.x](https://github.com/rstyczynski/APEX_CICD_E.27_Foundation_2x). Versioned baseline source is retained under [sprint-work/E.27](../../sprint-work/E.27/); Git history and published release identities will own later transfer revisions. Temporary clones under .local-apex are disposable, with no credential/settings authority.

## PBI-127

Local Oracle runs reproduce the 1.1.0 legacy-write and 2.0.0 template/name contracts on unique no-authentication fixture schemas, verifying retained history/settings and savepoint-protected paired writes. The provenance is the E.13 bridge reused by E.14, not a production APEX deployment. Native GitHub Actions push/dispatch workflows use a disposable Oracle service and publish plain SQL simulation archives only after validation. Hosted baseline/release jobs are pending; no independent-release success is claimed yet.

## PBI-128

A real Oracle whitespace defect was reproduced on the 2.x baseline before applying the one-commit 1.x trim fix. The receiving clone fetches through named remote partner, compares the same SQL file and cherry-picks with -x; the corrected Oracle assertion and receiving contract pass locally. The reverse sequence adds a length-limit function, uses it in the formatter, and corrects installer ordering. These are three selected commits, satisfying at least two dependent commits; the separate diagnostics SQL commit is excluded. Remote publication and final reverse evidence remain pending.

## Test-first and current verification

The registered new unit skeleton failed before implementation; the real-Git unit exercise now passes. Existing Foundation unit assertions pass 3/3. An isolated regression invocation failed preflight because a relative launcher path stopped resolving after its working-directory change; the unchanged-source retry uses its absolute path and is retained separately. It is not labelled a passing first attempt. Hosted job conclusions and published-source local integration are still pending. No PBI is marked complete.

## Final technical disposition

All four releases are published and passed hosted Oracle validation. Their downloaded archives match exact tagged source bytes and pass fresh local Oracle execution. Final ordered A2/A3/B2/B3 gates pass 1/1/3/2 entries respectively. [Verification](sprint_E.27_tests.md) supersedes the earlier pending-running statements. The [team guide](../../docs/foundation-partner-transfer-guide.md), [checklist](requirements-evidence.md), operating reference, twelve-slide walkthrough pair and [handover](sprint_E.27_handover.md) are ready for managed review. No Product Owner acceptance or closure is claimed. Git bundles preserve the partner history; scratch copies are disposable. Prototype SQL remains retained experiment source, not approved production implementation.
