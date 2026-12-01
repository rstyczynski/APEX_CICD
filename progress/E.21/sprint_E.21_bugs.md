# E.21 defects and corrections

## BUG-1 — Fixture privileges

PBI-089, high, fixed. Real isolated installation failed ORA-01031 on identity-column fixture creation. Added CREATE SEQUENCE to owned disposable users; subsequent 14-test native runs passed. Earlier generated schemas were removed by the cleanup path.

## BUG-2 — Native annotation grouping

PBI-089, high, fixed. Initial native inventory found five E5 tests and no E6 suite because package annotations were contiguous with procedure annotations. Added the required separation. Native discovery then reported six E5/eight E6 tests. The verifier's approved inventory floor would refuse the earlier incomplete inventory.

## BUG-3 — APEX cleanup identity

PBI-089, high, fixed for current execution. SYS session deletion raised ORA-06598. Cleanup now authenticates as the isolated fixture user for public APEX session deletion, then removes only its workspace mapping/schema. Valid local matrix reports record successful cleanup. The earlier diagnostic residual fixture was subsequently removed through scoped recovery: [receipt](tests/diagnostic-cleanup-receipt.log) records zero residual schemas and zero residual sessions. No cleanup success is retroactively claimed for the failed original run.

## BUG-4 — XML dependency pin

PBI-089, high, fixed. npm audit identified known defects in the initial fast-xml-parser pin. Updated to 5.12.1, with zero npm-audit vulnerabilities reported. DTD/entity declarations are also refused. No vulnerable-pin completion is claimed.

## BUG-5 — Native host prerequisite

PBI-089, fixed. Native qualification46686243704 stopped on missing rg before completing the native path. Replaced that small check with portable grep. Subsequent native qualification46688027944 and 46689778173 succeeded. [Original failure](tests/native-initial-failure.log) remains attributable; the final release receipt establishes the final candidate separately.

## BUG-6 — Static publisher credential boundary

PBI-089 AC-14, fixed by replacing the design. The initial Ed25519 repository secret was unsuitable as an independent publisher root because candidate workflow access could expose signing capability. It was removed, and the static trust file is retained as retired history. Native GitHub OIDC artifact attestations now establish allowed workflow/run identity. The actual contracts run 46696444785 creates a valid wrong-workflow certificate and proves both CLI and action reject it. This is a trust-design correction, not an observed credential leak.

## BUG-7 — Stale proposed-merge ref

PBI-089 AC-3/16, fixed. Run46690531566 fetched a stale merge with older base/head parents after rapid branch updates and refused candidate policy. [Full failure log](tests/frozen-pr3-full.log) records the exact commits. The binder now checks both parents against current independently resolved base/head before any database setup, with bounded propagation retry. Fresh integration/recovery runs in the ledger pass. Separately, an ordinary E6 merge after develop advanced returned Required status check Testing is expected; refreshing the base and rerunning succeeded.

## BUG-8 — Dependency evidence runner identity

PBI-089 AC-8/12/13, fixed. Source inputs alone did not identify an external trusted executable checkout. The manifest now snapshots actual running CLI/library/action/package bytes before and after execution, and verification compares its current runner snapshot too. Native authentication unit cases and subsequent hosted runs use this behavior. The final six gates qualify current sources; earlier receipts remain version-scoped.

## BUG-9 — Hidden scoped Git edits

PBI-089 AC-2/3/8/12/13/19. Reproduced by new JavaScript contracts against the previous implementation. Direct worktree/index/commit comparison replaces dirty-summary trust, and evidence must match its recorded commit. The [correction record](sprint_E.21_corrections.md) owns final source-qualified validation.

## BUG-10 — Incomplete and self-derived definition baseline

PBI-089 AC-8/10/11/12/17/18. The prior prepared digest omitted semantic DDL and recorded expected values from the same deployed target. Oracle-native logical DDL and grants now compare targets to independently frozen committed-source authoring baselines. Live probes exposed invalid use of a transform on packages, transient package invalidation after REVOKE, and constraint-order instability after equivalent recreation. Each has an attributable probe and correction. Native packaged qualification and renewed gates determine completion.

BUG-9 audit extension: [broken-symlink-red.log](tests/broken-symlink-red.log) proves new scoped dangling symlink membership was omitted by existsSync. The lstat correction and focused JavaScript regression are pending after the currently frozen gate completes. No final closure is authorized by the prior37-case result.

BUG-9 directory-boundary extension: real15-test Oracle evidence at 02f944c remains incorrectly accepted after actual SQL changes behind fixtures/e5 -> ../docs/e5-linked. Fix e79a355 includes the directory boundary and rejects committed scoped symlinks. The precise pre-execution refusal and 40 JavaScript contracts pass; all required final-source qualification is renewed. [Counterexample](tests/directory-link-target-probe.log), [corrected refusal](tests/directory-link-target-fixed.log) and [correction record](sprint_E.21_corrections.md#final-audit-extension-directory-boundary-source-bypass).
