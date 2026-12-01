# E.20 operating reference

## Supported tasks and boundaries

The [complete walkthrough and slide map](sprint_E.20_increment_demo.md) owns the source-to-release journey and full SQL disclosures. [PBI-088](../../BACKLOG.md#pbi-088-verify-multiple-feature-staging-with-ui-and-database-changes) owns acceptance, [design](sprint_E.20_design.md) owns choices, and [tests](sprint_E.20_tests.md) owns actual outcomes. The dedicated repository is [APEX_CICD_E.20](https://github.com/rstyczynski/APEX_CICD_E.20). This is a prepared-host Elaboration experiment with independent application exports and table sets, not production release acceptance or same-application conflict qualification.

## Prerequisites

Current inspection requires Git, authenticated GitHub CLI access to the private sprint repository and `code` on PATH for file viewing. Live native/browser work additionally requires the running apex-cicd Podman VM and apex-db/apex-ords containers, prepared APEX 24.2 E4A/B/C/I PDBs, their ORDS pools, qualified SQLcl 25.4.1.022.0618 with matching project release 25.4.1.0, JDK 21, Chrome and Playwright 1.56.1. The accepted cached SQLcl archive checksum is b717d83aa1a7ada2ca38e7c8be5b369ea6a2f9f50c5fdb55e18d263b471ecab9. The owned historical full-regression fixture and older qualified SQLcl are separate prerequisites described in the [test profile](../../docs/test-profile.md).

The laboratory adapter keeps new passwords and private SQLcl homes only under the OS temporary directory. They are temporary test inputs, not checkout environment authority. Never copy those credentials into .local-apex, GitHub jobs or the archive. Native author/target schemas are E20_OWNER and workspace E20; existing E1 schemas/accounts are outside the experiment. The initial provisioning commands refuse existing objects. A fresh replay requires unused isolated E20 namespaces in the declared services, not an instruction to erase retained schemas. The current final target supports read-only inspection and safe repeat.

## Recovery

Stop on SQLcl release/build mismatch before export/stage/verification/package/deploy. Select the approved executable for the current Git state; do not edit project metadata to make the check pass. Use a normal independent clone for native staging; linked-worktree trials omitted table alterations. Native verify must show Errors: 0 for each author contribution. The one expected no-soft-object warning reflects this table/APEX-only experiment.

Keep the original feature stage directories. Do not restage the merged release against main: the diagnostic trial generated duplicate A/C DDL and is retained only as rejected evidence. Validate the combined graph against its assembled-source ref and check exact original stage byte identity. Each original feature already has full native source/stage verification. Never deploy a diagnostic archive containing repeated migrations.

If a pipeline fails, inspect the named failing step and retained logs, fix the actual cause and dispatch a new run against the corrected branch. A successful process without its required evidence marker remains a failure. The first runs exposed SERVEROUTPUT resetting during ALTER SESSION; the correction enables it after the PDB switch. Pipeline tests execute real Oracle migrations and SQL queries; local authenticated browser checks separately verify APEX behavior.

## Evidence navigation

Use the [offline gallery](screenshots/index.html) for capture order, readable framed results and original viewport images. Each capture links its requirement and execution record. The [chat archive index](chat/index.html) and [export-method record](chat/export-method.md) links timestamped readable conversation/tool views and structured source, with explicit accessible coverage and writer-lag limits. Screenshots and archives contain no entered passwords. Their evidence supports the [handover](sprint_E.20_handover.md) and never substitutes for the native functional checks.

B is preserved for later integration, not promised as a directly deployable stale artifact. A later release must integrate the current accepted baseline and repeat native qualification before delivery. No later release is executed in this experiment.
