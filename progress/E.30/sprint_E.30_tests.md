# E.30 verification

## Scope and environment

PBI-130 and PLAN E.30 select an operational experiment. Stock Test:none / Regression:none does not waive the explicitly required receiving, native application or migration checks. Real GitHub PRs and Oracle fixtures were run in both version repositories. Prepared local Podman connection apex-cicd supplies Oracle FREEPDB1 and loopback ORDS/APEX. Native operations require SQLcl25.4.1.0, build25.4.1.022.0618, Java21 and matching project metadata. [Requirement mapping](sprint_E.30_requirements_evidence.md) distinguishes those mandatory outcomes from implementation choices.

## Receiving and integration — PASS

Primary feature PR1 first fails with ORA-20210; ordinary merge is policy-refused. Correction `4f0e91c2564e30c3b2b7bfb20cbc3aeff81c8844` passes on [the same PR](https://github.com/rstyczynski/APEX_CICD_E.30/pull/1), then integrated develop run48046396963 passes. [Original failure](tests/feature-first-failure.log), [refusal](tests/feature-refused-merge.log), [current complete PR/check/ordered-commit receipt](tests/hosted-evidence.json).

Forward primaryPR1 to companionPR1 and reverse companionPR2 to primaryPR3 retain original/receiving links and source attribution. Reverse order preserves the shared limit, dependent formatter and installation correction, excluding partner_diagnostic.sql. The companion was initially seeded with the wrong 1.x fixture. Its old line1 success is invalid as 2.x acceptance; companionPR3 restores the genuine E.28 template_write API and invalid-template refusal. Current [line1](tests/local-line1-receiving.log) and [line2](tests/local-line2-receiving.log) execute actual Oracle assertions with PASS markers and owned-schema cleanup. Hosted current companion checks also pass.

### Repository baseline verification

- The [primary `v1.0.0`](https://github.com/rstyczynski/APEX_CICD_E.30/tree/v1.0.0) resolves to `6e57279d2f3f490e4f36bea559bea121b32ca14f`.
- The [partner `v1.0.0`](https://github.com/rstyczynski/APEX_CICD_E.30_Foundation_2x/tree/v1.0.0) resolves to `6b8dd686c64cee412cb93c2b439a8ae1297172b4`.

The [baseline receipt](tests/hosted-baseline.json) records each repository's initial tag and branch refs.

### Receiving base verification

On 2026-12-08, a fresh clone of the primary E.30 repository confirmed that `training/e30/receive-name-limit-base` resolves to the first parent of the [receiving PR #3](https://github.com/rstyczynski/APEX_CICD_E.30/pull/3) merge. On that merge, `^1` selects the tip of `develop` immediately before the receiving changes landed.

Run this audit from the primary clone. The final line displays the commit only if the tag and the PR merge's first parent resolve to the same commit.

```bash
git fetch origin tag training/e30/receive-name-limit-base
merge_commit=$(gh pr view 3 -R rstyczynski/APEX_CICD_E.30 --json mergeCommit --jq '.mergeCommit.oid')
audit_base=$(git rev-parse "${merge_commit}^1")
tagged_base=$(git rev-parse 'training/e30/receive-name-limit-base^{commit}')
test -n "$audit_base" && test "$audit_base" = "$tagged_base" && git show -s --format='%H %s' "$tagged_base"
```

The check passed. Both refs resolved to `dd631b0e87c5937c72ab489c7a7647e11dee6a4f`, the merge of [feature PR #1](https://github.com/rstyczynski/APEX_CICD_E.30/pull/1). The walkthrough's tag-based range returned the three selected SQL changes in order. The [partner source PR #2](https://github.com/rstyczynski/APEX_CICD_E.30_Foundation_2x/pull/2) and [primary receiving PR #3](https://github.com/rstyczynski/APEX_CICD_E.30/pull/3) provide the source-to-receiving mapping:

1. Shared greeting-length prerequisite. Source `4439bd5dc68e95e3ebd69f8a52e2514367b2e591` → receiving `5036466b2e4fd19517621360ab0b13a9f03e6588`.
2. Enforce the shared greeting-length limit. Source `8452a8e3dde8ba36f30d6c4586ade8bcd28326b0` → receiving `94a2ffefe128f9f190afa5c533957ef19e4f2bce`.
3. Install the greeting limit before the dependent formatter. Source `1ebd702acb0933f1c40b11b3468c28dc25c70bcf` → receiving `d8e0245bd3389be18554c4a864adbdf5387aa68f`.

## Native promotion and identity — PASS

Primary checked PR5/6 freeze/promote patch1.2.1 to main tagv1.0.1; PR9/10/11 freeze/promote minor1.3.0 to main tagv1.1.0. Both fixture/native jobs pass. [Patch check](tests/patch-main-promotion-checks.log), [minor fixture](tests/minor-main-fixture-check.log), [minor native](tests/minor-main-native-check.log). The native job pins the official download/checksum, uses RUNNER_TEMP and always cleanup; source and tool metadata must remain unchanged after qualification.

The first frozen native check failed because released changes were no longer in next. Native PROJECT restaging and verification repair it; no custom release substitute supplies the ZIP. Direct main staging on returnPR7 is correctly refused by SQLcl. ReplacementPR8 checks the same candidate on a disposable native-review-candidate branch, preserving native/GitHub protections. [Frozen failure](tests/native-pr5-first-failure.log), [protected-branch refusal](tests/patch-return-native-failure.log).

The independently downloaded published [patch](tests/published-patch-artifact.json) matches all47 dist files at6350710e27bd1411ad7a5f8df8a7eb4bb45db3a3, SHA-2569b725e79cab7a51b08441719a19a313369b197696143756861d7eb0f39289ebb. Published [minor](tests/published-minor-artifact.json) matches all51 files at9d034a2a4acca86844089ad7b9add51773cd8047, SHA-256e07a1c831d37abd8003815306d5dfd0446781c83cf9cfdf052500523b6f4b549. Original deployed candidate receipts have identical checksums. [Final ancestry/identity](tests/final-ancestry.json) also proves both tested PR merge trees equal their resulting main tag trees, both tags precede develop and a new subsequent-development-check branch, and companion released main precedes its develop after checkedPR6. Primary final returnPR12 passes both jobs.

## Actual application patch/minor — PASS

Fresh E30_PATCH/830001 receives the original byte-verified E.29v1.1.3 baseline. The original Create greeting control and sole ID1 Hello World row are captured before update. After actual [native patch deploy](tests/native-patch-candidate-deploy.log), the transferred title/control appear. A single ordinary browser click saves Hello E30 World release. The refreshed report and independent [SQL readback](tests/patch-browser-readback.log) require exactly ID1 plus one new ID21, full original-row equality and unchanged configurations. Browser success is not the sole acceptance evidence.

Actual [native minor deploy](tests/native-minor-candidate-deploy.log) orders GREETING_LIMIT before FORMAT_MESSAGE. [Readback](tests/minor-readback.log) accepts80/rejects81 with -20106, retains trim behavior, both histories and all configuration values. Later enlarged UI captures are labeled read-only repeats, separate from the actual original save. [Capture ledger/gallery](screenshots/index.html).

## Fresh E.29 migration regression — PASS

Fresh E30_MIGRATION/830002 starts from its own original baseline: three old contracts, four original histories, full configurations, absent new schema/API. [Baseline preparation](tests/migration-prepare.log) and four byte receipts identify original E.29 packages: [legacy](tests/e29-baseline-artifact.json), [Foundation](tests/regression-foundation-artifact.json), [Hello](tests/regression-hello-artifact.json), [World](tests/regression-world-artifact.json).

Foundation native expansion overlaps80 legacy operations, preserving84 representations with both callers old. Typed parameters render Hola Mundo and reject an unknown template without a write. Hello and World each have an independent maintenance window: affected refusal, deliberate interrupted transaction, separate rollback assertion, native retry, unaffected100 successful writes/readbacks and40 native-overlap writes, with6 maintenance/34 recovered observations each. The Hello2/World1 mixed path passes between windows. Logs retain exact transaction outcomes; these finite workloads establish the exercised windows, not unlimited availability.

[Final preservation](tests/migration-final-preservation.log) verifies Foundation/Hello/World2.0.0, clear maintenance, full original rows/configurations, every successful request's exact readback, duplicate refusal,369 histories/369 details/368 requests. [Native repeat](tests/migration-world-repeat-deploy.log) executes zero changesets; [repeat observation](tests/migration-repeat-preservation.log) preserves the same results. Actual APEX component/configuration/ascending original-history reports were inspected and captured.

## Errors and limits retained honestly

The earlier attempted preservation script on the already completed E.29 target was not read-only, despite its filename. It correctly refused duplicate fixed IDs and rolled back; that is not counted as a migration replay. A corrected old-target read-only observation and this fresh complete replay supersede that gap. The fixture retry initially copied stale nested container files; a unique directory per run and serveroutput after PDB switch repair it. The bounded SQLcl help pager timeout is a convenience failure; documented native commands subsequently execute successfully.

The retained prepared-host credential accommodation does not establish production NFR-4 compliance or new-host credential reproduction. Serial developer/maintainer roles do not establish independent-person review. Accessible chat is preserved with exact coverage limits, not claimed complete. Visual/manual/publication/package audits are recorded separately in the [documentation audit](sprint_E.30_documentation_audit.md), [publication](sprint_E.30_manual_publication.md) and [handover](sprint_E.30_handover.md). No stock shell suite or simulated Git rehearsal is counted as native acceptance.

## Handover documentation and helper checks — PASS

[Illustrated coverage](tests/fr14-walkthrough-coverage.json), [eight live mode/backlinks](tests/series-browser-review.json), [all38 chapter-copy outcomes](tests/chapter-copy-links.json) and live byte verification qualify the completed manual. The chapter test uses actual native clicks and clipboard/manual-copy behavior; it is not simulated DOM output. [Four existing helper tests](tests/native-helper-check.log) exercise metadata/build refusal and native-diagnostic classification using mocked subprocesses; they establish helper guard behavior only, separate from the real SQLcl/Oracle acceptance above. [Final strict protections](tests/final-branch-protections.json) remain enabled including administrators.

## Closure readback and publication — 2026-12-08T13:31:09.124645+00:00

The copied E.30 native helper again reports SQLcl25.4.1.0/build25.4.1.022.0618 and passes the80/81 boundary, exact two patch greetings and original configurations in [closing native readback](tests/final-native-readback-closure.log). The independent migration [closing read-only assertion](tests/final-migration-readback-closure.log) confirms Foundation/Hello/World2.0.0, both maintenance flags clear,369 histories,368 successful requests, complete original/configuration equality, matching dual representation and request/readback integrity. These checks write no new greetings or snapshots.

Native PowerPoint shared-layout propagation passes on disposable slides6 and7 with the delivered file unchanged. The final53-entry offline gallery visibly renders its last test image and its actual Previous→Next→Full resolution path works. The [live publication receipt](tests/publication-resources.json) verifies124 resources, including both deck downloads, both galleries, all indexed images, all eight series mode URLs/backlinks and the legacy training-root redirect, at Pages46630dad0c6a4183c213a17525ca9edb47584aa6. GitHub Pages run48070582566 succeeds. The existing source README route is repaired by the static redirect, preserving the already qualified source histories.

## Fresh post-closure replay on 2026-12-08

Reproduced the historical failing feature in Oracle, replayed both ordered transfers, and verified the checked release trees, both native authoring packages, the browser patch and minor boundaries, and migration traffic across both native cutovers. All owned Oracle targets were removed after verification. [Replay evidence](tests/post-closure-replay-2026-12-08.md) · [BUG-96 through BUG-102](../../BUGS.md#bug-96--e30-native-setup-leaves-out-e29-inputs-in-a-sparse-progress-checkout)

## VS Code desktop replay on 2026-12-09

Replayed the review and release journey and native authoring and migration in the real VS Code window on PA27JCV. Fixed and reran the integrated-terminal paging and native terminal handoff issues. Both receiving fixtures passed and the independent Oracle cleanup inventory was clear. [Desktop replay evidence](tests/vscode-replay-2026-12-09.md) · [BUG-103 and BUG-104](../../BUGS.md#bug-103--e30-receiving-walkthrough-pauses-in-the-integrated-terminal-pager)

## Local restart without the earlier exercise folder

Simulated the Oracle responses for a fresh local target and an occupied target using a new exercise folder. Both paths reached the creation of a new ownership marker and a save request for `e29_target`. Only the occupied local path called cleanup. The operator route kept its existing collision refusal and a different PDB refused replacement. A cleanup ownership error stopped setup before provisioning. The rendered Bash blocks passed syntax checks, and both tutorial modes share the restart commands and synchronized SQL.

A disposable Oracle and APEX replay is pending. The live edition stays at the previous revision until the new target can be restarted and its baseline verified through SQLcl and the browser.

## Partner rule and receiving-team adjustment

Replayed the lesson Git commands against the hosted receiver baseline and the tagged partner source in a disposable clone. The receiving history had two semantic commits. The first preserved the full source trailer and the second changed only the trigger fallback from 80 to five. A new hosted merge and Oracle/APEX deployment of the revised release remain pending.
