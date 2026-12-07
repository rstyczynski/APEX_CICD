# E.27 design proposal

Status: Accepted — Product Owner approved the revised SQL-only design and explicitly directed proceeding on 2026-12-07.

## Team guide

Show a maintainer how to move a SQL fixture change between the main branches of two independently maintained Foundation versions. Keep the walkthrough in `docs/foundation-partner-transfer-guide.md`. Record the actual revisions, selected SQL diffs, receiving checks and release identities alongside each example. The [plan](../../PLAN.md#sprint-e27---produce-the-foundation-partner-transfer-guide) assigns PBI-127 and PBI-128. The [backlog](../../BACKLOG.md#pbi-127-establish-separate-foundation-1x-and-2x-simulation-repositories) owns acceptance.

## Reproduce both fixture baselines

Use the proposed private repositories `APEX_CICD_E.27_Foundation_1x` and `APEX_CICD_E.27_Foundation_2x` under `rstyczynski`. Identify the source revision and SQL inputs from the [proven Foundation experiment](../E.14/sprint_E.14_design.md). Reproduce the 1.1.0 legacy greeting contract and the 2.0.0 template/name contract in isolated fixture schemas. Keep each simulation release tied to its own validated main revision and asset checksum. Before and after each publication, compare the other repository’s main revision and release list to show it can stay at baseline.

## Transfer SQL changes on main

For each transfer, start from a clean receiving clone on `main`, record its starting SHA, fetch the sender’s `main` through a named partner remote and compare the affected SQL at the two revisions. Use `git cherry-pick -x` with explicit source SHAs so each receiving commit records its origin.

1. **1.x → 2.x, exactly one commit.** Choose a self-contained SQL fix on 1.x. Show the failing fixture assertion on 2.x, cherry-pick only the fix onto 2.x main, and rerun the assertion and receiving contract checks. Show that the transfer added exactly one commit and that its diff contains the intended fix.
2. **2.x → 1.x, multiple dependent commits.** On 2.x main, identify at least two compatible SQL commits where a later change requires an earlier one. Identify a separate unrelated commit on the same line and show its SQL change. Cherry-pick only the required SHAs onto 1.x main, prerequisite first. Show the ordered source-to-receiver commit mapping, verify from the receiving diff that the unrelated change was left behind, and run the 1.x fixture checks.

Record both receiving results in the guide. If the receiver’s remote main advances, fetch and revalidate against its new tip before publishing.

## Testing strategy and handover

Use unit checks for fixture expectations and commit selection, and integration checks for real repository fetches, fixture execution on Oracle and independent release publication. Git owns history and transfers. GitHub Actions exposes validation and release steps. Apply the project’s pinned SQLcl compatibility check before native PROJECT operations. Identify the exact SQL examples, commands and affected Foundation regression cases in the managed test specification before construction. The [test profile](../../docs/test-profile.md) governs test selection.

At handover, follow the guide live in both clones. Show each SQL diff and receiving query result, trace the selected commits to each checked release and confirm that the peer repository could stay at its baseline. E.28 introduces receiving SQL transfer PRs. E.29 demonstrates the running APEX page and migration. E.30 introduces feature, develop and release branches.

## Approval boundary

The Product Owner approved this design and directed proceeding on 2026-12-07, including the two named private simulation repositories, main pushes and simulation releases. Managed handover acceptance remains required.


### Testing Strategy

Test: unit, integration. Regression: unit, integration. This is the concrete specification implementing the approved strategy; no additional sprint scope is added.

## Test Specification

UT-127/128: use real temporary Git repositories to check named remote fetch, same-file revision comparison, exact selected commit order, cherry-pick attribution and exclusion of an unrelated commit. Reject a reversed dependent sequence. Run through tests/unit/test_foundation.sh:test_partner_transfer_unit.

IT-127: run both version-specific SQL contract assertions on fresh owned Oracle schemas, check valid objects, paired-write rollback, stored text/configuration and independently published baseline releases. IT-128: show the trim-name assertion failing before the one-commit forward fix; verify the exact one-commit delta and passing Oracle contracts afterward. Reverse transfer introduces sql/greeting_limit.sql followed by its use in sql/format_message.sql; omit the separate diagnostics SQL file. Demonstrate missing-prerequisite refusal in an isolated test schema, then verify both complete receiving contracts and release identities. All remote branch changes are native Git operations; no secondary pipeline controller is introduced.

Publish plain SQL simulation archives with checksums and source SHAs through repository-native GitHub Actions, after its Oracle validation succeeds. These repositories contain no SQLcl PROJECT metadata or native PROJECT artifacts; no PROJECT operation or qualified native-release claim is made. Local Oracle uses the existing Podman SQLPlus boundary in tests/foundation_lab.py with unique E27-owned schemas. This does not read or create saved credentials.

Exact new-code selection is progress/E.27/new_tests.manifest: unit:test_foundation.sh:test_partner_transfer_unit and integration:test_foundation.sh:test_partner_transfer_live. Existing regression selection is progress/E.27/existing_tests.manifest: unit:test_foundation.sh:test_foundation_unit, unit:test_foundation.sh:test_bridge_unit, unit:test_foundation.sh:test_windows_unit; integration:test_foundation.sh:test_bridge_live and integration:test_foundation.sh:test_windows_integration. New and existing manifests are disjoint. They cover changed transfer/release provenance and established paired-write/window semantics respectively. Exclude unrelated APEX/browser/APEXlang and governance suites because their inputs and mechanisms are unchanged. Revisit selection for changed shared dependencies. Seconds/minutes are estimates, not measured savings.

Execute A2/A3 new selections, then B2/B3 existing selections with tests/run.sh --unit or --integration --new-only and the named manifest. Timestamp all logs. Hosted release workflows validate their checked-out revision directly against Oracle before publishing and record the peer state before/after. Local integration independently executes the published SQL bytes. Fresh affected tests are required after relevant source, workflow, artifact, tool or environment changes. No full-suite default is inherited.

The executable union is tests/manifests/component_foundation_partner.manifest (new and existing partitions, no duplicates), reconciled as PLAN Regression scope foundation_partner. Commands use tests/run.sh --unit/--integration --new-only with the two recorded partitions. The reverse sequence includes a third installer-ordering correction in addition to the prerequisite and dependent SQL changes; all three are selected, the unrelated diagnostics commit is excluded.
