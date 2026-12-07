# E.28 design and test specification

Status: Accepted under delegated YOLO authority, 2026-12-07.

## Design

[PBI-131](../../BACKLOG.md#pbi-131-validate-partner-sql-transfers-through-receiving-pull-requests) extends the [setup analysis](sprint_E.28_setup.md) and [E.27 design](../E.27/sprint_E.27_design.md). GitHub supports native pull_request workflows, PR diffs, source head identities, checks and merge commits; verify these through the actual API and Actions runs. References: [PR REST interface](https://docs.github.com/en/rest/pulls/pulls) and [pull_request event](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request). This is an Elaboration SQL simulation retained as teaching material, not production release qualification.

Initialize the sprint-owned 1.x repository at original whitespace-fix source 1c12d62 and the companion 2.x at pre-fix c590048. Add the same receiving-check workflow and explicit receiving assertions to both main branches before transfer. Use named partner remotes. Forward: branch from 2.x main, fetch 1.x main, cherry-pick only 1c12d62 with -x, open PR to main, inspect diff and Oracle checks, merge with a native merge commit. Then replay original three dependent changes and diagnostics on 2.x main as source development, retaining -x provenance. Reverse: branch from 1.x main, fetch 2.x main, cherry-pick the three actual partner commits in order, omit diagnostics, inspect/check/merge. Record original-to-current-source-to-receiver mapping, candidate and merge identities. E.30 owns source-development PRs; no extra branch control plane is introduced here.

Receiving checks install SQL into a fresh Oracle service fixture and execute existing common/line assertions plus applicable trim/length assertions. Baseline 2.x must be allowed to demonstrate its pre-fix trim failure separately; required PR expectations are selected by changed SQL capability with an explicit whitespace assertion on the forward candidate. No password is copied from existing host settings; disposable service setup uses a job-generated password. Native GitHub check results and independent local Oracle execution support different trust boundaries.

Produce one offline HTML manual with CLI/VS Code mode switching, shared checkpoints and exact evidence, published as repo_interchange_e28 on existing Pages. Do not claim unobserved VS Code controls were executed. UI access and screenshot capture are currently unavailable; retain explicit gaps and resume if access returns. No mocks qualify. Gallery includes only actual captures. E.29 handoff identifies both merged main revisions.

### Testing Strategy

Test: unit, integration. Regression: unit, integration. Scope: foundation_partner_pr. A2 exercises fresh branch ancestry, selection, attribution and negative order/identity cases using real temporary Git. A3 checks native PR/check/merge provenance and independently installs both exact merged source trees into fresh Oracle schemas. B2 retains E.27 real-Git selection plus foundation, bridge and maintenance-window unit cases. B3 retains bridge and windows live integration. SQL source and small workflow changes affect Foundation transfer contracts; exclude APEX/browser/APEXlang/deployment and governance suites whose sources and dependencies are unchanged. GUI/gallery/manual link and presentation review remain separate mandatory evidence.

Estimated costs: A2/B2 seconds, A3 several minutes including hosted Oracle startup, B3 minutes. No measured savings claimed. Reuse immutable E.27 Git commits only after SHA inspection. Reuse the prepared named Podman connection, with unique E28 schemas, unconditional schema/container-file cleanup, no retained application writes. Hosted Oracle service is job-owned and ephemeral. Repeat affected checks on source, workflow, expected identity, trust, dependency or environment changes. Fast Git identity/selection refusal precedes Oracle setup. Native GitHub Actions owns sequencing; scripts only assert results.

## Test Specification

UT-131: tests/unit/test_foundation.sh:test_partner_pr_unit. Fresh real Git branches must descend from receiver main, contain exactly selected source changes and -x attribution, reject dependent-first application, preserve receiver main before merge and exclude diagnostics. Pin expected original source changes; wrong selection must fail. Initially runnable red skeleton, then implemented in tests/foundation_prs.py.

IT-131: tests/integration/test_foundation.sh:test_partner_pr_live. Read recorded PR identities, require merged main-target PRs, compare actual head/base/merge, original and selected diff/order, and successful native receiving checks bound to the candidate; reject wrong SHA/check records before Oracle. Clone/check out actual merge revisions and execute receiving contracts on Oracle with clean isolated schemas. Both directions must pass, no threshold substitution for acceptance.

A2 and A3 use [new_tests.manifest](new_tests.manifest). B2 and B3 use [existing_tests.manifest](existing_tests.manifest). Their disjoint union is tests/manifests/component_foundation_partner_pr.manifest. No smoke gate requested; fast identity checks belong to A2 and early A3. Each gate logs its timestamp and command. Manual/gallery/archive links, actual publication/mode links, readable captures, rendered slide inspection and live demonstration are additional wrap-up checks, never implied by shell passes.

## Verified resume findings

The browser connector's unavailable host has a supported alternative: native Chrome and VS Code app control. Direct app-window capture and the forward graphical branch/checkout/cherry-pick now work. GitHub attaches a PR check run to its head SHA while Actions tests and logs the temporary merge commit; qualification therefore verifies both identities and candidate/merge tree equality. Original source patches are loaded from immutable verified bundles when replayed commits do not retain them as ancestors. These clarify evidence collection without replacing native Git/Actions/Oracle responsibilities.

Classic protection, an active ruleset and the native UI confirm the current account cannot enforce required checks in the private sprint labs. Public visibility authorization or an eligible account plan is now an external dependency, recorded in the [remaining-requirement audit](sprint_E.28_blockers.md). No substitute merge gate or change to accepted criteria is authorized.


Continuation at 22:14 UTC: both labs now report public without a Codex visibility mutation. Native strict receiving-fixture protection, including administrators, is configured successfully on both mains. The prior account blocker is resolved. Demonstrate an actual rtrim defect on the same forward PR, retain the native failing check and refused merge, then amend back to the exact selected patch, repeat relevant checks and refresh review. The final receiving diff remains exactly one original fix; discarded test candidates are preserved in evidence.

## Final continuation decisions

The earlier browser and private-plan restrictions above are historical. Native app control successfully demonstrated both directions. External visibility change resolved protection capability; Codex did not mutate visibility. Strict checks include administrators. Preparing the four partner development commits on source/name-limit required a native checked source PR #2 before its protected main could advance. The reverse receiving branch originally fetched that source branch; after source preparation merged, it fetched partner main and independently verified the same selected commits reachable there. A separate complete graphical replay then selected those main-reachable commits in order. This preserves the accepted source-main journey without bypassing protection or adding a custom control plane. Both receiving merges and qualification are in the [transfer receipt](tests/transfers.json).
