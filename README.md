# Oracle APEX CI/CD Laboratory

## Sprint E.31 Oracle/APEX stack installation

Current installer behavior follows the Product Owner’s 13 December 2026 revision: an existing selected stack is reported without reinstalling it, including native properties and cached endpoint/password hints. Use `--replace` to recreate only that stack and its data; a new name retains other stacks automatically. The old `--preserve-existing`/`--overwrite` flags are removed. `--delete`/`--destroy` delete only the selected stack without reinstalling. A private printable HTML guide accompanies summaries by default; `--no-html` disables it and the offline `summary` command regenerates it. Capacity admission, native stage/OOM diagnostics, partial cleanup and guarded native force removal remain. [Current contract and unrun checks](progress/E.31/replace-contract-20261213.md). Changes are source-inspected; tests and installer execution were not run at the PO’s request. Original qualification below remains tied to its source revision.

E.31 completed PBI-136 in the authorized YOLO mode. The installer now selects pinned native versions, supports selected/all-stack cleanup and explicit preservation, and keeps generated defaults in a private home cache. Native development checks passed for Oracle 23.26.3 with APEX 24.2/ORDS 25.3 and APEX 26.1/ORDS 26.1.1; the 24.1 candidate failed and is excluded. The final native integration passes, independent quality review closes its findings, and both actual browser ADMIN logins pass. Prerequisites1.3.0 is live-verified; [closure](progress/E.31/sprint_E.31_closure.md) records the final review and scope limits. [Evidence checklist](progress/E.31/sprint_E.31_requirements_evidence.md), [manual](progress/E.31/sprint_E.31_user_manual.md), [walkthrough](progress/E.31/sprint_E.31_increment_demo.md), [gallery](progress/E.31/screenshots/index.html), [handover](progress/E.31/sprint_E.31_handover.md) and [chat archive](progress/E.31/chat/index.html).

## Sprint E.30 partner branches and native releases

Follow the [complete demonstration](progress/E.30/sprint_E.30_increment_demo.md), [editable 31-slide handover](progress/E.30/sprint_E.30_increment_demo.pptx) or [switchable CLI/VS Code manual](progress/E.30/sprint_E.30_user_manual.html). Real linked transfers and checked develop/release/main promotions produce native patch/minor releases whose ZIPs match the immutable main tags byte for byte. The actual browser greeting and fresh component migration preserve their original data and configurations. [Handover](progress/E.30/sprint_E.30_handover.md), [tests](progress/E.30/sprint_E.30_tests.md), [requirement evidence](progress/E.30/sprint_E.30_requirements_evidence.md), [53-capture offline gallery](progress/E.30/screenshots/index.html), [readable chat archive](progress/E.30/chat/index.html) and [closure](progress/E.30/sprint_E.30_closure.md) retain verification and limits. Open the [Foundation training index](docs/training/index.html) for the published reading sequence.

## Hands-on Git training: transfer changes between repositories

Practice cherry-picking one SQL fix from Foundation 1.x into 2.x, then transferring three dependent commits back in order while leaving diagnostics in 2.x. Follow the [CLI walkthrough](https://rstyczynski.github.io/APEX_CICD/repo_interchange/?mode=cli) or the [illustrated VS Code walkthrough](https://rstyczynski.github.io/APEX_CICD/repo_interchange/?mode=vscode).

## Combined Classic/APEXlang delivery correction — 2026-12-03

**E.24's APEXlang-only qualification and E.25's APEXlang-only replay passed; combined Classic/APEXlang delivery for the same application failed native verification and was not delivered.** The historical sprint Done states and passing evidence checks do not mean this capability is green. No mixed deployment preserving both changes was demonstrated, and the failed experiment does not establish technical impossibility. The [corrected E.24 report](progress/E.24/sprint_E.24_closure.md#reporting-correction--2026-12-03) and [corrected E.25 report](progress/E.25/sprint_E.25_completion_report.md#reporting-correction--2026-12-03) distinguish historical completion from capability outcomes.

[PBI-104](BACKLOG.md#pbi-104-resolve-combined-classicapexlang-delivery-for-the-same-app) and [Sprint E.26](PLAN.md#sprint-e26---resolve-combined-classicapexlang-delivery-for-the-same-app) are Done by explicit Product Owner decision on 2026-12-03, accepting the answer that the request is not supported by Oracle. The [closure record](progress/E.26/sprint_E.26_closure.md) distinguishes accepted investigation completion from the unavailable mixed-delivery capability. Original native failures and acceptance/proof gaps remain recorded. The [investigation context](docs/apexlang-investigation.md#combined-delivery-resolution--2026-12-03) provides related guidance. Earlier dated updates below retain their original scope and history.

**Sprint E.15 is closed.** The [walkthrough and presentation](progress/E.15/sprint_E.15_increment_demo.md) demonstrate real hosted Oracle validation and ordinary protected merge. The [acceptance checklist](progress/E.15/sprint_E.15_checklist.md) and [closure record](progress/E.15/sprint_E.15_closure.md) trace the verified outcomes and configured trust-boundary limits.

E.3 accepted and closed on 2026-11-09. Historical correction:  [native release implementation and evidence](progress/E.3/sprint_E.3_release_correction.md), [final Oracle lifecycle gap reassessment](progress/E.3/sprint_E.3_final_gap_analysis.md) and [current walkthrough/presentation](progress/E.3/sprint_E.3_increment_demo.md). The paper is E.3's authoritative lifecycle reference. The corrected local seed includes native release preparation before tag/package; historical remote runs remain separately attributed.

E.4 was accepted and closed on 2026-11-25; PBI-042/PBI-060 are Done. The prepared-host experiment delivered native
release 1.0.7 with A/C selected, B retained, actual parallel author processes and
central DEV synchronization/repeat. Start the [complete walkthrough](progress/E.4/sprint_E.4_increment_demo.md),
[editable presentation](progress/E.4/sprint_E.4_increment_demo.pptx),
[manual](progress/E.4/user_manual.md) and [handover](progress/E.4/sprint_E.4_handover.md).
[Tests](progress/E.4/sprint_E.4_tests.md) distinguish actual runtime evidence from
read-only assertions and record the approved counter-only checksum recovery.
[Independent Astra review/recheck](progress/E.4/sprint_E.4_handover_review-1-feedback.md)
confirms the delivered package with its stated experiment limits. The Product Owner
explicitly directed closure; [the decision](progress/E.4/sprint_E.4_handover.md#sprint-closure--2026-11-25)
and [PLAN](PLAN.md) record completion.

**From Git to APEX: traceable releases, safe upgrades and protected deployments.**

Our guiding principle: **Give developers flexibility through stable, industry-standard tools and techniques.**
E.2 evaluates optional tool compatibility against this aim in its
[analysis review](progress/E.2/sprint_E.2_inception.md#optional-tool-compatibility-hypotheses).

An executable delivery example for Oracle APEX and Oracle Database. A small Foundation/Hello/World application makes the important operations visible: capture source, review it in Git, build one release, validate it in integration testing, promote the same artifact to UAT and preserve application data through an upgrade.

The prototype runs on one Podman host using supported Oracle automation interfaces and small Bash/Python scripts. The source is public at [rstyczynski/APEX_CICD](https://github.com/rstyczynski/APEX_CICD). E.15 adds a bounded hosted GitHub/Oracle experiment; its assigned hosted experiment is verified; production qualification remains future work.

## apxTest SRS

The [apxTest SRS](docs/apx_test_SRS.md) is the development contract for mandatory product capabilities, including CLI/PLSQL/JavaScript access, the reusable GitHub Action, shared local/CI verification and the agreed native testing, evidence, file/module policy and reporting features. Its roadmap orders unfinished PBI-093–095, PBI-105–116 and PBI-118 work while preserving mandatory baseline behavior; agent-assisted authoring and the separate adoption checkpoint are distinguished explicitly. The [SRS review](docs/apx_test_SRS_review.md) records corrected gaps and remaining design decisions. BACKLOG owns individual acceptance criteria; sprint assignment and execution remain in PLAN and PROGRESS_BOARD.

The [implemented capability audit](docs/apxtest-capability-audit.md) maps code, original backlog requirements and delivery evidence, separating implemented obligations from the proposed roadmap.

## Sprint E.22 — traceable, shorter validation

Sprint E.22 is complete. All selected gates, native qualification, demonstration, presentation and final offline gallery navigation pass. The [closure](progress/E.22/sprint_E.22_closure.md) records acceptance and scope limits; the [gallery verification](progress/E.22/tests/gallery-verification.md) resolves the earlier access blocker.

The [complete walkthrough](progress/E.22/sprint_E.22_increment_demo.md) demonstrates executing apxTest version attribution, whole-manifest refusal before setup, actual two-version Oracle evidence and audited validation selection. The equal 43-case contract workload measured 78.442s versus 41.877s median across three paired runs, a 46.6% reduction from removing repeated cases. This does not claim a hosted/Oracle setup speedup. [Verification](progress/E.22/sprint_E.22_tests.md) owns current gate/native results and limits; [handover](progress/E.22/sprint_E.22_handover.md) owns review/closure state.

Use the [paired PowerPoint](progress/E.22/sprint_E.22_increment_demo.pptx), [manual](progress/E.22/user_manual.md), [checklist](progress/E.22/sprint_E.22_checklist.md), [offline screenshot gallery](progress/E.22/screenshots/index.html) and [accessible chat archive](progress/E.22/chat/index.html). [P15](RUP_patch.md#p15-design-validation-for-coverage-and-feedback-cost) and the [test profile](docs/test-profile.md#deliberate-validation-design) govern deliberate future validation design. The canonical method submodule remains unchanged.

## Sprint E.21 — apxTest delivery

The corrected apxTest source rejects hidden or unbound committed inputs and compares native Oracle definitions with independently frozen source references. All 40 JavaScript contracts, six required gates (full regression20/22/30), current integration/manual/release workflows and five actual CLI/action decisions pass. Native SQLcl PROJECT fresh/upgrade/repeat each pass 15 tests and preserve 40 complete retained rows. The [ordinary protected main merge](progress/E.21/tests/directory-pr10-merged.json) and [39-file mirror audit](progress/E.21/tests/directory-mirror-audit.json) identify the delivered source. Final handover inspection and renewed closure pass; [current tests](progress/E.21/sprint_E.21_tests.md) and [corrections](progress/E.21/sprint_E.21_corrections.md) own status.

Start with the [complete walkthrough](progress/E.21/sprint_E.21_increment_demo.md), [paired PowerPoint](progress/E.21/sprint_E.21_increment_demo.pptx), [operating reference](progress/E.21/user_manual.md), [mandatory checklist](progress/E.21/sprint_E.21_checklist.md), [handover](progress/E.21/sprint_E.21_handover.md), [offline gallery](progress/E.21/screenshots/index.html) and [accessible chat archive](progress/E.21/chat/index.html). Broader production readiness and Lifecycle Architecture acceptance remain separate decisions.

The [manual native utPLSQL walkthrough](progress/E.21/user_manual.md#manual-utplsql-execution-behind-apxtest) explains direct SQL calls, output capture and evidence limits. [PBI-094](BACKLOG.md#pbi-094-record-manual-utplsql-runs-as-verifiable-apxtest-evidence) proposes supported recording tools for this flow; it is unscheduled and does not change current pipeline acceptance.

[PBI-095](BACKLOG.md#pbi-095-reuse-verified-apxtest-evidence-before-rerunning-tests) makes verified-evidence reuse a mandatory delivery capability with optional developer invocation, explicit reuse/rerun reasons and mandatory fresh integration/release PR gates preserved. PBI-094's native-run recording is also mandatory. Both are Proposed and unscheduled; current run behavior is unchanged.

## E.25 APEXlang replay and native mixed-staging result

The [E.25 walkthrough/PPTX](progress/E.25/sprint_E.25_increment_demo.md), [manual](progress/E.25/user_manual.md) and [handover](progress/E.25/sprint_E.25_handover.md) follow five selected actor-story boundaries through real native source/candidate processing and application use. The [comparison](progress/E.25/comparison.md) identifies historical source/host/workload differences and unknown measurements. Native classic/APEXlang stages pass independently but combined verification fails under both global modes; [the preserved limitation](progress/E.25/mixed-staging-result.md) leaves coexistence and cross-format protection unqualified, as PBI-099/100 explicitly permit. BUG-1's real hosted fault/clean pair retains passing reports and requires platform cleanup success before green PR status. [Sixteen actual captures](progress/E.25/screenshots/index.html), [accessible history](progress/E.25/chat/index.html), [checklist](progress/E.25/requirements-evidence.md) and [source state](progress/E.25/source-state.json) identify actual coverage. The fresh integrated-source native run, all ordered quality gates and YOLO documentation/demonstration review pass; E.25 and all four assigned PBIs are Done under the [recorded closure](progress/E.25/sprint_E.25_closure.md). Work belongs to APEX_CICD_E.25 and its synthetic attestation companion; evidence stays here.

## E.24 native APEXlang qualification

The [E.24 walkthrough and presentation](progress/E.24/sprint_E.24_increment_demo.md), [operating reference](progress/E.24/user_manual.md) and [handover](progress/E.24/sprint_E.24_handover.md) explain the actual isolated native lifecycle, mapped reconstruction, source mutations and real application behavior. The [gallery](progress/E.24/screenshots/index.html) links twelve real captures to Oracle checks; the [history index](progress/E.24/chat/index.html) states accessible coverage. The [requirement checklist](progress/E.24/requirements-evidence.md) and [remaining-work audit](progress/E.24/remaining-work.md) trace current verification and full-gate limits. The existing prepared-source ABI now executes sixteen real native cases, and a compiler-valid no-op produces a genuine authenticated PR refusal. Fresh correction, all required quality gates and the complete 41-slide handover are verified. The handover records closure and publication. Production adoption remains separate. Executable work is in the separate APEX_CICD_E.24 companion repository pinned by its source-state record.

## APEXlang CI/CD investigation

[Sprint E.23](PLAN.md#sprint-e23---investigate-apexlang-cicd-against-sqlcl-project-use-cases) completed [PBI-096](BACKLOG.md#pbi-096-investigate-apexlang-cicd-against-current-sqlcl-project-use-cases) in YOLO mode on 2026-12-02. The [reviewed investigation](docs/apexlang-investigation.md) maps every SRS use case and native PROJECT lifecycle operation, distinguishing documented capabilities from project-specific qualification gaps. Start with the [research walkthrough](progress/E.23/sprint_E.23_increment_demo.md), [manual](progress/E.23/user_manual.md) and [handover](progress/E.23/sprint_E.23_handover.md). [Initial desk research](docs/cicd-research.md#apexlang-cicd-investigation--2026-12-02) remains linked as the starting analysis. No implementation or adoption is implied.

The [APEXlang replay and mixed-staging follow-up](docs/apexlang-investigation.md#proposed-apexlang-replay-and-mixed-staging-experiments--2026-12-02) records the Product Owner's revised scope: replay representative completed stories in APEXlang, compare with existing classic E.x evidence, and test one native release containing separately staged classic and APEXlang contributions. [E.24](PLAN.md#sprint-e24---qualify-native-apexlang-processing-and-test-evidence) assigns PBI-097/PBI-098/PBI-101 to native processing, reconstruction fidelity and test-evidence qualification. [E.25](PLAN.md#sprint-e25---replay-apexlang-stories-and-qualify-mixed-format-staging) assigns PBI-099/PBI-100/PBI-102/PBI-103 to replay, mixed-staging success/conflict cases and historical comparison using that foundation. E.24 is Done after verified YOLO execution and recorded closure; E.25 is complete in YOLO mode under the subsequent explicit end-to-end execution authorization. The current E.25 handover/checklist govern its evidence and closure, separately from the historical planning record. The [grouping rationale](docs/apexlang-investigation.md#sprint-grouping-and-evidence-reuse) explains the two-sprint minimum and reuse boundaries. No full classic replay or paired benchmark campaign is required; baseline differences and absent measurements must be stated. Scheduling does not activate execution or adopt a new toolchain.

## Laboratory design validation — Elaboration

The [validation programme](docs/validation-programme.md) plans ten capability-focused
sprints, E.5–E.14, against the proposed laboratory design. Group package APIs,
utPLSQL and fixtures into a testable-backend increment, then validate secure
contracts, traceable upgrades, candidate testing, AI review and merge controls,
isolated execution and reproducible delivery. The Foundation transition sprints
include their related catch-up and bridge experiments. E.x validates ideas;
production completion belongs to future C.n iterations. E.5–E.12 have completed their bounded experiments. E.13 is closed after verified YOLO execution; E.14 is closed; Lifecycle Architecture acceptance remains a separate Product Owner decision. [PLAN](PLAN.md) owns
assignments and the [roadmap](ROADMAP.md) explains the lifecycle.

## What works today

The assisted A–H walkthrough and native review-correction experiments demonstrate:

1. **Separate infrastructure and project setup.** Provision Oracle Database/APEX/ORDS first, then delivery control and individually assigned project schemas/workspaces. Check target identity and logical isolation.
2. **Foundation-first assembly.** A, B and C have private areas. Reviewed source snapshots build Foundation, Foundation/Hello and the complete application respectively. Incomplete checkpoints remain unavailable.
3. **Delivery of the same release artifact.** Build an immutable archive from reviewed Git source, validate it in **integration_test**, then promote those identical bytes to **user_acceptance_test**. Receipts bind the source revision, archive hash and target state.
4. **A compatible Hello patch.** Advance Hello from **1.0.0 to 1.0.1** while Foundation and World remain **1.0.0**. Integration testing checks fresh installation and upgrade from the initial release. The UAT preservation check confirms all fields of **21 baseline greeting-history rows**, earlier entries and complete configuration remain unchanged.
5. **Rejection of a known incompatible upgrade.** A Foundation **2.0.0** proposal conflicts with Hello/World dependencies and stops before maintenance, migration or application import.
6. **Detection and inspection of live drift.** A real Page Designer edit changes the live fingerprint without changing the component version. Deployment stops; the operator can compare published/live source before choosing restoration or Git reconciliation.

7. **One bounded forward repair.** In integration_test, fail after an additive index commits, retain the failed attempt and block ordinary access. Reject a changed partial observation, then apply a separate repair archive, preserve the 21-row baseline/settings and repeat unchanged without writes. See [chapter I](progress/E.1/cicd-walkthrough.md#i-inspect-and-repair-one-failed-additive-deployment).

These are demonstrated prototype outcomes, not a declaration that the complete sprint acceptance scope or full test suite has passed. See the [handover](progress/E.1/sprint_E.1_handover.md), [test evidence](progress/E.1/sprint_E.1_tests.md) and [completion assessment](progress/E.1/sprint_E.1_assessment.md).

## Explore the delivery story

- **[From Git to APEX — presentation](progress/E.1/sprint_E.1_increment_demo.pptx):** 29 slides covering architecture, Oracle interfaces, Git layout/cooperation, the A–I results and future CI pipelines. Includes editable diagrams adapted from the [draw.io model](progress/E.1/model.drawio).
- **[Presentation walkthrough](progress/E.1/sprint_E.1_increment_demo.md):** slide-linked review, commands, visible results and decisions.
- **[A–I use-case walkthrough](progress/E.1/cicd-walkthrough.md):** the main guided operating journey, with a separate script for each stage.
- **[Operator manual](progress/E.1/user_manual.md):** application inventory, endpoints, accounts and detailed operations.
- **[Repository and pipeline guide](progress/E.1/repo_layout.md):** shared source, private areas, merge guidance and proposed CI automation. This remains an Elaboration draft for [PBI-017](BACKLOG.md#pbi-017-deliver-a-repository-and-pipeline-reference-guide).

## Oracle interfaces and toolchain

1. **APEX / ORDS:** App Builder authors application definitions; ORDS serves the HTTP runtime.
2. **SQLcl with Java:** native `apex export` captures split SQL source for Git. Deployment maps the target through `APEX_APPLICATION_INSTALL` and executes the exported `install.sql`.
3. **SQLcl's bundled Liquibase:** applies separate, ordered database migrations. An application export does not contain the runtime greeting data or replace schema migration management.
4. **APEX export fingerprint:** `APEX_EXPORT.GET_APPLICATION` with `CHECKSUM-SH256` compares live application definitions with the successful deployment receipt.
5. **Git, SHA-256 and E1_CTRL:** identify accepted source/package bytes and manage reservations, deployment epochs and receipts.
6. **Bash/Python and Podman:** expose operator steps, run focused checks and host the lab.

Git is the integration authority. APEX Working Copies and Team Development are not used for release integration or promotion in this prototype. Split exports are text and can be diffed/merged by Git; shared files, IDs and dependencies still need review, followed by complete-candidate import and testing. See the [merge guidance](progress/E.1/repo_layout.md#merging-apex-export-files).

## Repository layout and environments

One repository contains all three components:

- [apex/f810001/](apex/f810001/): complete canonical split APEX application export, mapped to each target on import.
- [db/changes/](db/changes/) and [changelog](db/changelog.xml): versioned database migrations.
- [release/](release/): component versions, dependencies, supported starts and release proposals.
- [deploy/](deploy/): control definitions, guards, verification, import and publication SQL.
- [config/areas.json](config/areas.json): schema/workspace/application mappings.
- [scripts/](scripts/) and [tests/](tests/): operator entry points and executable checks.
- [docs/](docs/) and [progress/E.1/](progress/E.1/): requirements, architecture, procedures and current evidence.

A/B/C use **E1_DEV_A/B/C**, applications **810001/810002/810003**. The disposable integration area is **E1_INTEGRATION / 810004**; retained UAT is **E1_UAT / 810005**. These are private logical areas in one Oracle installation, not separate component repositories or isolated database servers. Hello and World both depend on Foundation.

Current A–C scripts replay reviewed sequential Git snapshots. Independent task branches, genuine parallel Hello/World integration and hosted PR/CI execution are proposed extensions, not demonstrated by that replay. Ignored `.local-apex/` is disposable tool/download/staging evidence only, except for the explicitly retained prepared-host e1-secrets.json accommodation in AGENTS.md. New credentials/settings do not belong there; runtime business data stays private.

Workflows must prepare tools and generated files through explicit setup and obtain environment settings and credentials from their configuration platform. **`.local-apex/` is disposable scratch only**, never a new environment-settings or credential store. The sole temporary exception is the Product Owner-approved read-only prepared-host lookup of the existing E.1/E.2 credential record, with the scope/ending trigger in [R1-L1](progress/E.3/sprint_E.3_handover_review-1-decisions.md#r1-l1--product-owner-policy-choice-required). That retained dependency must not be discarded as scratch. E.3 uses GitHub variables/secrets and job-scoped temporary SQLcl connections, as described in the [configuration guide](progress/E.3/sprint_E.3_github_configuration.md). [SRS NFR-4](docs/srs.md#quality-requirements-and-initial-release) and [PBI-054](BACKLOG.md#pbi-054-generate-the-complete-local-environment-from-a-fresh-checkout) retain the broader independent-operator/lab setup proof; a machine-specific environment file is not the required solution.

## Run a sprint with Codex

Use [bin/sprint-finalize.sh](bin/sprint-finalize.sh) with the `codex-cli`
broker launcher from [codex-cli](https://github.com/rstyczynski/codex-cli)
on `PATH`:

```bash
bash bin/sprint-finalize.sh --sprint E.17 \
  --extra-prompt "Also verify migration compatibility."
```

`--sprint` is required. Repeat `--extra-prompt` to append more instructions;
they remain in every retry. `--help` prints usage without launching Codex.
Edit the main instructions in [etc/sprint-finalize-master.prompt](etc/sprint-finalize-master.prompt)
and retry instructions in [etc/sprint-finalize-retry.prompt](etc/sprint-finalize-retry.prompt).
Both are plain text: `${sprint}` is replaced with the selected ID; the retry
template also supports `${rc}` (previous exit status) and `${prompt}` (the full
original prompt, including extra instructions). Template text is never executed.
The script always runs from this checkout. A new run stops the existing CLI broker,
then starts a new chat and resumes its saved state for up to ten attempts. Output and
chat state are retained in a printed temporary directory. Exit status is zero
only when the CLI succeeds and the marked final answer ends with
`Sprint status: COMPLETE`; interruption and exhausted attempts return nonzero.

After Ctrl-C, fix the problem and use the printed resume command:

```bash
bash bin/sprint-finalize.sh --sprint E.17 --continue \
  --extra-prompt "The environment error is fixed; retry the failed check."
```

`--continue` automatically resumes the last run for that sprint in this checkout.
A pointer under ignored `.codex-cli/sprint-finalize/` remembers its log directory.
It reuses the saved thread and original instructions, appends any new extra
instructions, and retains earlier logs. Each continuation gets a separate log
subdirectory and up to ten attempts. If no run is registered, it exits with an
error. You can still pass an explicit directory with `--continue RUN_DIR` to
select an older run or register a run created before automatic lookup was added.
The directory must contain `thread.json`, `sprint.txt` and `prompt.txt` for the
selected sprint; retain it until the work is complete. Runs created before this
directory-based resume feature lack the required metadata and cannot use this option.

If the broker definitively reports that the saved thread is not found, the
launcher stops on that first refusal with a nonzero exit instead of retrying the
unavailable chat ([PBI-091](BACKLOG.md#pbi-091-stop-sprint-finalization-retries-when-the-saved-chat-is-unavailable)).
It preserves the run directory and resume pointer, and saves live CLI diagnostics
separately as `attempt-N-stderr.txt`; assistant output stays in `attempt-N.txt`.
The error prints an explicit resume command for use after access is restored and
a command to deliberately start a replacement without `--continue`, after reviewing
and reapplying the saved `prompt.txt` instructions. A replacement is never started
automatically. Other failures retain the existing bounded retry behavior.

Run `python3 tests/test_sprint_finalize.py` for the focused
[launcher regression checks](tests/test_sprint_finalize.py). They use an isolated
mock CLI to verify failure classification, bounded retries, normal continuation
and preservation of logs/state; they do not launch a real sprint or broker.

Running it submits the included Product Owner authorization to activate/resume
the selected sprint in YOLO mode, accept CLI approvals, create sprint companion
repositories, commit work and push the progress repository on finalization.
The prompt requires the repository's RUP procedures, acceptance evidence and
recorded closure. Adding or viewing the script does not execute a sprint.

Chat archives under `progress/<sprint>/chat/` must include readable Markdown and
offline HTML snapshots with labeled User/Assistant requests and responses. Tool
activity stays separate in linked files or collapsed sections; raw JSON/JSONL is
retained only as structured source, never dumped into the readable views. Both
chat indexes link the available formats and record coverage, redactions and retry
context. Use native export when available, otherwise render supported history reads;
an ordinary `/export chat.md` message is not proof that a native export ran.

## Run the walkthrough

Clone with the delivery-method submodule:

```bash
git clone --recurse-submodules https://github.com/rstyczynski/APEX_CICD.git
```

The infrastructure provisioning path currently supports **macOS Apple Silicon**. Pure source/Python checks are separate from that host requirement. Open a Bash terminal inside the full checkout, position at its Git root, reconstruct reviewed release inputs and run local preflight:

```bash
cd "$(git rev-parse --show-toplevel)"
python3 scripts/cicd-release-inputs.py
bash scripts/cicd-walkthrough.sh --preflight
```

Then follow the [preparation chapters](progress/E.1/cicd-walkthrough.md#prerequisites-and-infrastructure-precheck) in order:

1. Check prerequisites and prepare the Podman host.
2. Choose whether to destroy an existing disposable lab. **Complete cleanup removes all lab applications and history, including UAT.** It preserves host credentials/tools, retained archives/evidence and unrelated Podman resources.
3. Install vanilla Database/APEX/ORDS using the [infrastructure procedure](docs/deploy.md#fresh-walkthrough-infrastructure-sequence).
4. Initialize project control, provision each area and configure its assigned developer.
5. Check readiness; run A–I using each chapter's script and browser instructions.

Preflight alone does not provision the lab or prove database readiness. Normal upgrades preserve UAT data; destruction is a separate explicit lifecycle operation. Scripts and their walkthrough chapters are maintained together as one operating artifact.

## Remaining validation

The [external review](progress/E.1/sprint_E.1_review-1.md) and [engineering response](progress/E.1/sprint_E.1_review-1-response.md) identified missing release inputs as an independent-reproduction blocker. The [BUG-2 correction](progress/E.1/cicd-walkthrough.md#prepare-reviewed-release-inputs) now reconstructs the exact historical archives from versioned recipes and pinned Git source. The [independent clean-checkout A–I rehearsal](progress/E.1/tests/clean_checkout_20261018.txt) now passes on newly provisioned infrastructure with new credentials and no copied release archives. It uses explicit runtime API fixtures; browser acceptance remains the separate assisted walkthrough.

Sprint **E.1 was closed by the Product Owner on 2026-10-18**. Important unfinished proofs are synchronized competing reservations, genuine parallel component integration, complete maintenance/request/verifier fencing, scoped schema-definition drift and broader recovery/concurrency coverage beyond the single integration-only failed-DDL/forward-repair proof. A verification retry or restored drift fixture is not that repair proof.

The [assessment](progress/E.1/sprint_E.1_assessment.md) recommends focused further Elaboration before full Lifecycle Architecture acceptance. Remote CI runners, protected-branch automation and release approvals are [future extensions](progress/E.1/repo_layout.md#future-pipeline-automation). Cloud deployment, production readiness and high availability are outside the demonstrated scope.

Known follow-up work is registered in the [Product Backlog](BACKLOG.md#pbi-018-prove-atomic-task-reservations-under-contention). The historical [E.1 coverage map](progress/E.1/sprint_E.1_assessment.md#open-work-backlog-coverage) connects PBI-018–035 to remaining criteria and deferred review concerns. On 2026-11-03 the Product Owner narrowed **E.3 to a simple Git-based
pipeline architecture prototype**. The [E.3 preparation](progress/E.3/sprint_E.3_pipeline_scope.md)
plans one Working Copy change captured in Git, a manually opened PR, a
label/title classification feeding Release Please version and changelog
automation, and a separately triggered release workflow where the deployer
selects the version tag. A reviewed release PR commits CHANGELOG.md and version
metadata before the workflow creates the tag and matching GitHub Release notes. Analysis/design will consider selective
future release automation. The former 15 full-solution assignments return to
the backlog for Construction or risk-driven later Elaboration; PBI-053 owns
this bounded prototype. The former five-item E.4 proposal was superseded by the approved PBI-042/PBI-060 scope. The [plan](PLAN.md) owns assignments
and status. Earlier native-team/Git-team split records remain planning history;
their full qualification and comparison gates are not E.3 prototype criteria.

### Sprint E.2 — Oracle lifecycle assessment

**Closed and accepted on 2026-11-03.** PBI-051 delivered the source-backed gap
analysis, focused native delivery/Working Copy exercises, runnable walkthrough
and Product Owner decision package. The [final assessment](progress/E.2/sprint_E.2_assessment.md)
and [accepted handover](progress/E.2/sprint_E.2_handover.md) record the closure.

Use the [gap analysis](progress/E.2/oracle-gap-analysis.md),
[native SQLcl walkthrough](progress/E.2/cicd-walkthrough.md) and
[decision presentation](progress/E.2/sprint_E.2_product_owner_handover.pptx).
The presentation is the 22 October review snapshot; the handover records the
subsequent acceptance and current follow-up decisions. The earlier increment
deck remains historical exercise material.

SQLcl PROJECT, Working Copies and Git can coexist. Component dependency and
automatic drift-protection gaps remain; reviewed forward repair is supported
but unexercised in E.2. Retained F artifacts still have their verification limit,
and a separate clean 25.4.1 comparison does not certify them. Identity and
protection qualification remain backlog work. E.1 evidence is unchanged.
[PBI-052](BACKLOG.md#pbi-052-define-semantic-versioning-rules-for-component-contracts)
retains component-contract/SemVer follow-up. Complex Foundation upgrades now follow the [small validation increments](docs/validation-programme.md).

### Sprint E.3 — Git pipeline architecture prototype

E.3 inherits E.2 native APEX/SQLcl capabilities, uses GitHub Actions as controller
and removes every E.3 Python helper and recurring source adapter. It implemented
the Working Copy/Git happy path and deployed selected tag
[v1.0.4](https://github.com/rstyczynski/APEX_CICD_E3/releases/tag/v1.0.4)
through a manually dispatched workflow in the private
[application repository](https://github.com/rstyczynski/APEX_CICD_E3).
PR labels and matching Conventional Commit squash titles feed Release Please's
version/changelog release PR. Both CHANGELOG.md and GitHub Release notes are
generated; neither PR merges nor tag publication deploys to the lab.

Start the [end-to-end walkthrough](progress/E.3/sprint_E.3_increment_demo.md),
[editable presentation](progress/E.3/sprint_E.3_increment_demo.pptx) and
[operator manual](progress/E.3/user_manual.md). The
[handover](progress/E.3/sprint_E.3_handover.md),
[implementation](progress/E.3/sprint_E.3_implementation.md) and
[test evidence](progress/E.3/sprint_E.3_tests.md) state actual results and limits.
Native source/distribution verification, hosted checks, the selected-tag run,
retained business fields, browser behavior and missing-changeset rejection passed.
The first remote run failed before deployment and its workflow correction is
retained. The release/tag is 1.0.4 while APEX's display footer remains 1.0.0;
automatic display-version stamping was not qualified.

PBI-053 and its three children are Done. E.3 was previously closed on 2026-11-05, then reopened by explicit Product Owner direction for PBI-058. The Product Owner accepted the correction and closed E.3 on 2026-11-09. E.4 is Done; E.5 is Done for its bounded YOLO backend experiment and E.6 is Done for its bounded YOLO secure-contract experiment and E.7 is Done for its bounded YOLO upgrade/release experiment and E.8–E.14 have completed their bounded experiments under the [validation programme](docs/validation-programme.md). This is an architecture
prototype, with concurrency, full identity preservation, drift/fencing and
broader recovery still registered for later work.

The [E.3 external technical review](progress/E.3/sprint_E.3_assessment.md#external-technical-review-conclusion)
concluded on 2026-11-04: three corrections independently verified at the selected
documentation/source/offline levels, with one explicitly approved temporary
prepared-host credential deferral. The Product Owner subsequently accepted and
closed E.3 on 2026-11-05; see the
[closure record](progress/E.3/sprint_E.3_handover.md#sprint-closure). Production
qualification remains outside this bounded prototype.

The [native correction record](progress/E.3/sprint_E.3_native_correction.md)
links the final workflow, source, archive and fresh gates. It preserves the
intermediate 1.0.2 browser failure and the native APEX_SESSION check added before
publication.

Run the versioned local lab runner with [scripts/e3-runner.sh](scripts/e3-runner.sh).
The [GitHub configuration guide](progress/E.3/sprint_E.3_github_configuration.md)
defines environment variables/secrets and generated job setup; no native.env or
.local-apex settings are required. .local-apex is disposable scratch only.

The prepared host has one explicit temporary exception: read-only interactive
password lookup from its existing E.1/E.2 record. That dependency must be retained
until replaced; it is not used by GitHub jobs or copied to new hosts. The
[R1-L1 decision](progress/E.3/sprint_E.3_handover_review-1-decisions.md#r1-l1--product-owner-policy-choice-required)
owns its scope and reconsideration trigger, not a claim of NFR-4 compliance.

[PBI-055](BACKLOG.md#pbi-055-reduce-repeated-pipeline-toolchain-setup) proposes
reducing repeated Java/SQLcl setup while preserving approved versions, tool
integrity and private job connections. The [deployment walkthrough](progress/E.3/sprint_E.3_increment_demo.md#f-manually-deploy-the-published-tag--slide-24)
explains the current setup and candidates for later optimization; this work
has no sprint assignment yet.

The [accepted E.3 lifecycle mapping and gap dispositions](progress/E.3/sprint_E.3_pipeline_scope.md#lc-1--oracle-apex-lifecycle-alignment-validation-historical)
connect the Oracle paper to existing backlog follow-up and new
[PBI-056](BACKLOG.md#pbi-056-provide-isolated-apex-environments-for-git-feature-branches)
for private branch environments and
[PBI-057](BACKLOG.md#pbi-057-show-the-deployed-release-identity-in-apex)
for deployed APEX release identity. Both new items remain unscheduled.

## Vision

The Product Owner accepted the vision on 2026-10-16: help Oracle APEX developers and DevOps engineers choose and reproduce a practical CI/CD approach, explain its tradeoffs and validate it with a small application. The product is an evidenced delivery example and its operating guidance. Foundation/Hello/World provides configurable greeting entries and persistent history so the workflow exercises application definitions, database objects and retained data.

See the [SRS](docs/srs.md), [candidate architecture](docs/architecture.md), [test profile](docs/test-profile.md) and [roadmap](ROADMAP.md) for the wider contract.

## External references

The supplied [Oracle APEX lifecycle reference](refs/apex-lifecycle-management-v3.pdf) remains external research input.

## Method

[RUPStrikesBack](https://github.com/rstyczynski/RUPStrikesBack) is an iterative delivery method for collaboration between a Product Owner and AI agents. It combines RUP lifecycle phases with a prioritized backlog, bounded iterations, explicit requirements/design, executable validation and Product Owner review. Each increment connects its implementation, tests and documentation so decisions can be checked against evidence.

This project includes the method as a [Git submodule](RUPStrikesBack/) and applies [project-specific policy](RUP_patch.md). [AGENTS.md](AGENTS.md) defines the agent entry points. [BACKLOG](BACKLOG.md), [PLAN](PLAN.md) and [PROGRESS_BOARD](PROGRESS_BOARD.md) track priorities, sprint selection and execution respectively. Sprint 0, I.1, E.1, E.2 and E.3 are closed. E.4 is Done for PBI-042/PBI-060 following explicit Product Owner closure on 2026-11-25; E.5 is Done for its bounded YOLO backend experiment and E.6 is Done for its bounded YOLO secure-contract experiment and E.7 is Done for its bounded YOLO upgrade/release experiment and E.8–E.14 have completed their bounded experiments under the [validation programme](docs/validation-programme.md). PLAN owns the current assignments and lifecycle states.

For external expert review, use the [rup-external-review skill](.agents/skills/rup-external-review/SKILL.md). Codex prepares the prompts and engineering replies; the Product Owner relays them to the expert through the linked round files. Review outcomes and implementation evidence remain distinct from sprint acceptance.

### Sprint E.5 — Testable backend experiment

The [complete E.5 walkthrough and slide deck](progress/E.5/sprint_E.5_increment_demo.md) demonstrate preserved Hello-entry page feedback through a shared package API, real utPLSQL regression detection and measured coverage, repeatable fixtures and native release exclusion of test objects. [Verification](progress/E.5/sprint_E.5_tests.md) records passing gates; [handover](progress/E.5/sprint_E.5_handover.md) records the live comparison and prototype limits. [The manual](progress/E.5/user_manual.md) owns operating steps and recovery.

### Sprint E.6 — Secure contracts and transaction behavior

The [complete E.6 walkthrough and slide deck](progress/E.6/sprint_E.6_increment_demo.md) demonstrate country-scoped native session/page behavior, [explicit component contracts](docs/component-contracts.md), compatible and breaking consumers, and partial-failure/competing-request boundaries. [Executed checks](progress/E.6/sprint_E.6_tests.md) and [handover](progress/E.6/sprint_E.6_handover.md) record the bounded outcomes. [The manual](progress/E.6/user_manual.md) owns operation and recovery.

### Sprint E.7 — Upgrade and release identity experiment

The [complete E.7 walkthrough and presentation](progress/E.7/sprint_E.7_increment_demo.md) and [manual](progress/E.7/user_manual.md) explain the isolated Oracle upgrade/state/integrity experiment. [Tests](progress/E.7/sprint_E.7_tests.md) record passing A1/A2/A3/B1/B2 gates, fresh-target upgrade/repeat and native Chrome release/source visibility. [Handover](progress/E.7/sprint_E.7_handover.md) records delegated YOLO acceptance and production boundaries. E.7 and PBI-065/PBI-077/PBI-057 are Done; E.8 remains Planned.

### Sprint E.8 — Integrated candidate testing

The [E.8 walkthrough and presentation](progress/E.8/sprint_E.8_increment_demo.md) explain trusted suite selection, real local Git merge execution, three Oracle test cadences and fail-closed reporting. [Operating reference](progress/E.8/user_manual.md), [design](progress/E.8/sprint_E.8_design.md) and [test report](progress/E.8/sprint_E.8_tests.md) define its bounded Elaboration scope; GitHub publication and production isolation remain outside this experiment.

### Sprint E.9 — current review and controlled merge (Done)

The [E.9 walkthrough](progress/E.9/sprint_E.9_increment_demo.md) and [handover](progress/E.9/sprint_E.9_handover.md) demonstrate accurate context, real Codex review, authenticated local publishers, report freshness and protected ordinary integration. The bounded experiment includes refusal/race cases and a recorded exception; it does not claim GitHub or production isolation qualification.

### Sprint E.10 — Isolated candidate execution

The [complete walkthrough and slide map](progress/E.10/sprint_E.10_increment_demo.md), [editable deck](progress/E.10/sprint_E.10_increment_demo.pptx), [manual](progress/E.10/user_manual.md), [verification](progress/E.10/sprint_E.10_tests.md) and [handover](progress/E.10/sprint_E.10_handover.md) document the real-container laboratory for [PBI-072](BACKLOG.md#pbi-072-validate-separation-of-proposed-code-and-privileged-validation), [PBI-073](BACKLOG.md#pbi-073-validate-concurrent-pr-isolation-and-superseded-run-cancellation) and [PBI-074](BACKLOG.md#pbi-074-validate-bounded-waits-and-cleanup-after-interrupted-testing). PLAN owns lifecycle status; this is not production sandbox qualification.


## E.11 reproducibility experiment

The [E.11 walkthrough](progress/E.11/sprint_E.11_increment_demo.md) describes the selected clean-source container execution slice and pinned-tool cache measurements. [Verification](progress/E.11/sprint_E.11_tests.md) distinguishes real container observations from synthetic integrity checks. [Handover](progress/E.11/sprint_E.11_handover.md) records successful technical second-operator execution and its explicit nested-runtime limits. This experiment does not change the SRS product acceptance requirements, qualify fresh-host APEX/SQLcl delivery or establish hosted pipeline controls. PLAN owns assignment/status; the E.11 design owns this bounded experiment.

E.11 is closed after verified technical second-operator reproduction; see [closure](progress/E.11/sprint_E.11_handover.md#sprint-closure). This accepts the bounded experiment, including its explicit nested-runtime limits, rather than full product deployment readiness.


### Sprint E.12 — Compatible Foundation extension and live catch-up

The [E.12 walkthrough](progress/E.12/sprint_E.12_increment_demo.md) owns operating steps for the isolated compatible-language and interrupted catch-up experiment. The real Oracle experiment verifies unchanged consumer reads/writes, optional language, retained history/configuration, interrupted recovery and exact source/target equality at the selected cutover. Its [design](progress/E.12/sprint_E.12_design.md) records mechanism choices; its [tests](progress/E.12/sprint_E.12_tests.md) distinguish executed gates from unverified production behavior. The [checklist](progress/E.12/sprint_E.12_remaining_work.md) and [handover](progress/E.12/sprint_E.12_handover.md) record acceptance and closure evidence. BACKLOG and PLAN retain requirement and lifecycle authority. This prototype does not replace the application-wide maintenance policy or qualify a production toolchain upgrade.

E.12 is closed after six passing gates (new 2/4/1, regression 11/12/21), delegated technical handover and a passing documentation audit. [Closure](progress/E.12/sprint_E.12_closure.md) records the local completion marker and remaining prototype limits. E.13 is closed after verified YOLO execution; E.14 is closed; Lifecycle Architecture acceptance remains a separate Product Owner decision.


### Sprint E.13 — Foundation bridge and recovery

The [E.13 walkthrough](progress/E.13/sprint_E.13_increment_demo.md) owns operating steps and the [design](progress/E.13/sprint_E.13_design.md) owns the transactional bridge mechanism. [Verification](progress/E.13/sprint_E.13_tests.md) and the [requirement checklist](progress/E.13/sprint_E.13_remaining_work.md) record real Oracle outcomes, six passing gates and the lifecycle evidence. BACKLOG and PLAN retain acceptance and lifecycle authority. This isolated prototype does not qualify production rollout, caller discovery or E.14 component maintenance windows.

E.13 closure: all six gates pass (new 1/1/1, full 12/13/22), local completion commit `f5bc924` exists and [closure is recorded](progress/E.13/sprint_E.13_closure.md). The [handover](progress/E.13/sprint_E.13_handover.md) records actual Oracle demonstration and delegated technical acceptance.

The Product Owner clarified that actual project progress is published to APEX_CICD (origin); APEX_CICD_E.13 is reserved for sprint experiments. The [E.13 publication audit](progress/E.13/sprint_E.13_publication_boundary.md) records the corrected destination and historical rejected attempt.


### Sprint E.14 — Component windows and architecture assessment

The [E.14 walkthrough](progress/E.14/sprint_E.14_increment_demo.md) owns the separate-window laboratory journey; the [assessment](progress/E.14/architecture_assessment.md) links accumulated risk evidence and proposes conditional Construction planning. The [checklist](progress/E.14/sprint_E.14_remaining_work.md) distinguishes mandatory experiment criteria from implementation choices and unverified production behavior. Lifecycle Architecture acceptance remains a separate Product Owner decision.

The [existing production follow-up inventory](progress/E.14/production_follow_up.md) preserves each Proposed item's definition/status and proposes dependency groups; its [resolution record](progress/E.14/production_follow_up.md#recorded-lifecycle-inconsistencies) documents the Product Owner-authorized correction of five E.10/E.13 backlog statuses to Done on 2026-11-26, matching their acceptance and closure evidence.

E.14 is closed and its progress is published to origin/main. The [closure record](progress/E.14/sprint_E.14_closure.md) owns the accepted bounded outcome; the [blocker disposition](progress/E.14/sprint_E.14_blockers.md) records resolved historical conditions.

E.14 is Done for PBI-050 and PBI-080 following explicit Product Owner finalization on 2026-11-26. All six gates pass (new 1/1/1; regression 13/14/23, with one recovered infrastructure retry). The [closure record](progress/E.14/sprint_E.14_closure.md) records completed phases and remaining production/milestone boundaries.

## Recent Updates

### Sprint E.29 — Native page transfer and Foundation replay

The [complete demonstration walkthrough](progress/E.29/sprint_E.29_increment_demo.md), [editable handover slides](progress/E.29/sprint_E.29_increment_demo.pptx) and [switchable CLI/VS Code manual](progress/E.29/sprint_E.29_user_manual.html) continue E.28 with the actual APEX application. Native receiving releases, corrected real Foundation/schema migration and authenticated before/after page journey pass. One browser submission persists **Hello E29 World review** exactly once; separate Hello/World windows, mixed versions, interruption recovery and complete original history/configuration preservation are verified. [Handover](progress/E.29/sprint_E.29_handover.md), [requirements](progress/E.29/sprint_E.29_requirements_evidence.md), [39-capture offline gallery](progress/E.29/screenshots/index.html) and [chat archive](progress/E.29/chat/index.html) preserve exact evidence and limits. The21-slide deck and illustrated manual retain the reviewed source/tag/artifact identities for E.30. [Sprint closure](progress/E.29/sprint_E.29_closure.md) and the [completion report](progress/E.29/sprint_E.29_completion_report.md) record E.29/PBI-129 Done.

### Sprint E.25 — Native replay and mixed-format limitation

Actual Builder/APEXlang source work, native application replay and real cleanup failure/recovery are retained with independent Oracle checks. Native same-application mixed verification fails in both global modes. The [E.25 handover](progress/E.25/sprint_E.25_handover.md) records current gates, material limits and the final lifecycle decision.

### Sprint E.23 — APEXlang research

[PBI-096 investigation](docs/apexlang-investigation.md) maps every SRS use case and native PROJECT lifecycle operation to published support, project implications and remaining qualification questions. Review the [complete walkthrough](progress/E.23/sprint_E.23_increment_demo.md), [tests](progress/E.23/sprint_E.23_tests.md) and [handover](progress/E.23/sprint_E.23_handover.md). Native toolchain adoption remains a separate decision.


### Sprint E.15 — Integrated GitHub and Oracle execution

PBI-083 is Done. Candidate Actions is disabled in the authorized companion repository; trusted validation executes immutable SQL against real Oracle and binds Review and Testing to current provenance before ordinary merge. Stale evidence, unauthorized publication, substituted peer evidence and interrupted cleanup were challenged with actual native and Oracle observations. All six gates passed: 1/1, 2/2, 1/1 new-code tests and 14/14, 16/16, 24/24 full regression tests.

The [walkthrough](progress/E.15/sprint_E.15_increment_demo.md), [implementation](progress/E.15/sprint_E.15_implementation.md), [tests](progress/E.15/sprint_E.15_tests.md), [design](progress/E.15/sprint_E.15_design.md) and [closure](progress/E.15/sprint_E.15_closure.md) preserve the demonstrated behavior, earlier failures and explicit limits. Native SQLcl release delivery, independent-host reproduction and capacity work remain assigned to E.16–E.18; no later sprint is activated.
### Sprint E.16 — native release provenance

PBI-084 is Done. The bounded native SQLcl PROJECT experiment verifies installation, additive upgrade and exact-archive repeat with retained data, reviewed-source-to-target provenance and refusal of substituted artifacts, mismatched evidence and incompatible tools before deployment. All six gates pass: new-code 1/1, 1/1, 1/1 and full regression 15/15, 17/17, 25/25.

The [walkthrough](progress/E.16/sprint_E.16_increment_demo.md), [presentation](progress/E.16/sprint_E.16_increment_demo.pptx), [operator reference](progress/E.16/user_manual.md), [verification](progress/E.16/sprint_E.16_tests.md), [source review](progress/E.16/sprint_E.16_source_review.md) and [closure](progress/E.16/sprint_E.16_closure.md) preserve operating steps, evidence and limits. Independent-host reproduction and capacity work retain their own lifecycle states in PLAN. This experiment does not claim complete APEX/ORDS or production qualification.

The verified [E.16 Actions correction](progress/E.16/sprint_E.16_actions_refactor.md) uses named GitHub Actions steps and small checks. Fresh gates pass 1/1, 1/1, 1/1 and 15/15, 17/17, 25/25. The [standing native technology rule](AGENTS.md#use-core-technologies-for-their-native-responsibilities) applies to this correction and every future sprint; an evidenced core-technology mismatch requires stopping for a Product Owner decision.

### Sprint E.17 — Independent clean-host reproduction verified

E.17 delivers PBI-085 under the authorized YOLO workflow. The [end-to-end walkthrough](progress/E.17/sprint_E.17_increment_demo.md), [manual](progress/E.17/user_manual.md) and [requirement ledger](progress/E.17/sprint_E.17_checklist.md) distinguish actual observations from pending qualification. The reviewed candidate/ordinary protected merge and stale-review refusal are verified in the dedicated E.17 repositories. Native Database/APEX/ORDS delivery and live demonstration both pass. All six gates pass, including full integration 26/26. The [handover](progress/E.17/sprint_E.17_handover.md), [presentation](progress/E.17/sprint_E.17_increment_demo.pptx) and [closure record](progress/E.17/sprint_E.17_closure.md) provide the final delivery decisions. The [offline screenshot gallery](progress/E.17/screenshots/index.html) provides captures and evidence navigation. Shared [architecture](docs/architecture.md#e17-clean-host-experiment), [requirements navigation](docs/srs.md#e17-validation-navigation) and [test profile](docs/test-profile.md#e17-independent-host-reproduction) link the experiment's scope and evidence.


The [E.17 acceptance amendment](progress/E.17/sprint_E.17_acceptance_amendment.md), explicitly approved by the Product Owner on 2026-11-26, accepts Codex-driven automated clean-host reproduction without a separate external operator. All sprint quality and closure gates were retained and verified; broader SRS independent-operator requirements retain their scope.

### Sprint E.18 — pipeline feedback and capacity

The [complete walkthrough](progress/E.18/sprint_E.18_increment_demo.md), [presentation](progress/E.18/sprint_E.18_increment_demo.pptx), [manual](progress/E.18/user_manual.md) and [handover](progress/E.18/sprint_E.18_handover.md) explain the verified experiment. Eight measured jobs preserve the complete native workload; all six gates pass, including full integration 27/27. The [capacity report](progress/E.18/capacity_report.md) recommends two isolated slots of the tested host shape and optional verified download caching, with explicit small-sample and hardware limits. The [requirement checklist](progress/E.18/sprint_E.18_checklist.md), [design](progress/E.18/sprint_E.18_design.md), [offline screenshot gallery](progress/E.18/screenshots/index.html) and [closure](progress/E.18/sprint_E.18_closure.md) provide scope, evidence and lifecycle decisions. E.19 status is recorded in PLAN.md.

### Sprint E.19 — JavaScript support actions

The [complete operator walkthrough](progress/E.19/sprint_E.19_increment_demo.md) explains five catalogued guard actions, actual hosted/native qualification, refusal recovery and the measured Python comparison. [Catalogue](sprint-work/E.19/CATALOGUE.md), [manual](progress/E.19/user_manual.md), [gallery](progress/E.19/screenshots/index.html), [checklist](progress/E.19/sprint_E.19_checklist.md) and [handover](progress/E.19/sprint_E.19_handover.md) retain scope, evidence and lifecycle authority.

### Sprint E.20 — Multiple native feature stages

Sprint E.20 is complete. Three independent APEX/database contributions pass their real feature pipelines. Native release 1.1.0 delivers A/C, preserves B and retains existing data through safe repeat. All six gates pass, including the full integration retry 29/29. The [complete walkthrough](progress/E.20/sprint_E.20_increment_demo.md), [PowerPoint](progress/E.20/sprint_E.20_increment_demo.pptx), [manual](progress/E.20/user_manual.md), [requirements checklist](progress/E.20/sprint_E.20_checklist.md), [test record](progress/E.20/sprint_E.20_tests.md), [offline screenshot gallery](progress/E.20/screenshots/index.html), [chat archive](progress/E.20/chat/index.html) and [handover](progress/E.20/sprint_E.20_handover.md) are the current entry points. The [architecture](docs/architecture.md#e20-multiple-native-staging-experiment) records the bounded technology responsibilities.

## E.26 native mixed-delivery investigation

Sprint E.26 and PBI-104 are closed as an accepted unsupported investigation outcome. Fresh independent stages verify; mixed composition fails native verification in both modes and after recovery attempts. The Product Owner explicitly accepted the answer “request not supported by Oracle”. The [closure](progress/E.26/sprint_E.26_closure.md), [walkthrough](progress/E.26/sprint_E.26_increment_demo.md), [handover](progress/E.26/sprint_E.26_handover.md), [historical requirement audit](progress/E.26/remaining-requirements.md), [gallery](progress/E.26/screenshots/index.html) and [chat archive](progress/E.26/chat/index.md) preserve evidence and limitations. No successful mixed deployment or newly found explicit Oracle impossibility proof is claimed. [Investigation context](docs/apexlang-investigation.md#combined-delivery-resolution--2026-12-03) retains related product guidance.

### Sprint E.27 — Foundation partner transfer guide

E.27 is closed in managed mode for PBI-127 and PBI-128. The [approved design](progress/E.27/sprint_E.27_design.md) covers SQL fixture baselines, main-to-main transfers and independent simulation releases. [Implementation progress](progress/E.27/sprint_E.27_implementation.md) records real Git/Oracle observations. The [team guide](progress/E.27/sprint_E.27_user_manual.md) and user manual are accepted, with passing [verification](progress/E.27/sprint_E.27_tests.md); E.28 owns receiving PRs, E.29 owns the APEX page/migration demonstration, and E.30 owns the full branch workflow. The Product Owner accepted E.27 handover and manual on 2026-12-07; [closure](progress/E.27/sprint_E.27_closure.md) is recorded.


### Sprint E.27.1 — Graphical Foundation transfers in VS Code

The [graphical manual](progress/E.27.1/user_manual.md) and [demonstration walkthrough](progress/E.27.1/sprint_E.27.1_increment_demo.md) replay E.27’s accepted SQL story in fresh VS Code training clones. The [offline screenshot gallery](progress/E.27.1/screenshots/index.html) records both directions and recovery, and [native Git observations](progress/E.27.1/tests/final-git-observation.log) confirm one forward fix, three ordered reverse commits, source attribution and diagnostics exclusion. [Handover](progress/E.27.1/sprint_E.27.1_handover.md), [requirement coverage](progress/E.27.1/requirements-evidence.md) and the [chat archive](progress/E.27.1/chat/index.md) own review state and limitations. The dedicated [sprint repository](https://github.com/rstyczynski/APEX_CICD_E.27.1) preserves the two training histories. This documentation replica runs no new test/regression gates and does not claim fresh Oracle qualification.

### Sprint E.28 — Receiving PR review

Both receiving PRs merged after native Oracle checks and receiving review, including a real blocked merge and recovery on the same forward PR. The [switchable CLI/VS Code manual](progress/E.28/sprint_E.28_user_manual.html?mode=cli), [presentation walkthrough](progress/E.28/sprint_E.28_increment_demo.md), [handover](progress/E.28/sprint_E.28_handover.md), [gallery](progress/E.28/screenshots/index.html) and [requirement checklist](progress/E.28/sprint_E.28_requirements_evidence.md) trace the selections and results. All four required gates pass. [Publication](progress/E.28/sprint_E.28_publication.md) links the live lesson; [chat](progress/E.28/chat/index.md) records accessible history. Lifecycle disposition is recorded in PLAN and the sprint wrap-up.

## Sprint E.32 — macOS tools and lesson readiness

Completed PBI-137/138. The [operating reference](progress/E.32/sprint_E.32_user_manual.md) explains native latest/explicit/retained tool selections, private home configuration and read-only lesson checks. Unit, native, hosted and actual UI acceptance pass; prerequisites2.1.0 is published and verified live. The Product Owner removed the separate clean macOS requirement. [Closure](progress/E.32/sprint_E.32_closure.md) · [Demonstration and slides](progress/E.32/sprint_E.32_increment_demo.md) · [Requirement evidence](progress/E.32/sprint_E.32_requirements_evidence.md) · [Handover](progress/E.32/sprint_E.32_handover.md) · [Actual screenshot gallery](progress/E.32/screenshots/index.html) · [Accessible chat archive with coverage limits](progress/E.32/chat/index.html). Windows/Linux and external-stack setup remain unscheduled.
