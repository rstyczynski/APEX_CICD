# E.32 increment demonstration and slide walkthrough

Scope update: [the PO removed the separate clean macOS requirement](sprint_E.32_scope_change_clean_macos.md). Existing-host native/UI verification is accepted; historical blocker sections below are superseded for that requirement.

This is the delivered demonstration and handover pair. It distinguishes verified existing-host native/UI execution, actual published2.1.0 verification and the final documentation/closure decision. [Editable 25-slide deck](sprint_E.32_increment_demo.pptx), [complete learner commands and SQL explanation](sprint_E.32_user_manual.md), [gallery](screenshots/index.html), [tests](sprint_E.32_tests.md), [handover](sprint_E.32_handover.md), [chat archive](chat/index.html).

## Goal and native responsibilities — slides 1–5

The cover and agenda introduce PBI-137 tool installation/selection and PBI-138 lesson readiness. Homebrew/vendor installers own installations; Git/GitHub own source/access; SQLcl PROJECT retains export/stage/verification/package/deploy. Readiness is an adapter with read-only native observations, not another lifecycle or pipeline. Windows/Linux and hosted-stack setup remain outside assigned scope.

## Start a fresh shell and select tools — slides 6–10

Follow the learner manual from acquisition, native prerequisites and setup, then explicitly select the source-qualified Java/SQLcl build. The manual explains the installer and environment adapter before invocation; use its full executable sequence. Slide 7 includes the actual minimal-PATH Bash starting state; slide 9 lists observed native latest-stable versions. E.29 and E.30 keep distinct qualified SQLcl builds. The standard and retained-compatible commands and visible outcomes are now recorded in the UI execution record and gallery captures13–22. These actual existing-host interactions are accepted under the PO scope decision; no clean-OS execution is claimed.

Before the dependent lesson command, use checked assignment followed by evaluation. A failed/missing provider must prevent the next command. Never use an unchecked `eval "$(...)"` sequence. The negative native handoff tests inspect exit codes and absence of the next-step marker.

## Check source, access and target — slides 11–15

Use the manual’s read/review and explicit receiver/write routes. The hosted token test checks actual GitHub permission denial alongside successful Git HTTPS, so an outage cannot satisfy that case. Acquire the released baseline and create the private descriptor before running database readiness. The complete SQL source and connection context are shown in the manual before invocation. Identity guards, registry/workspace checks and native ORDS/pool binding matter independently; a running container or HTTP200 is insufficient.

For refusal/recovery, select an incompatible installed Java/SQLcl, observe the nonzero result and blocked SQL, restore the qualified selection, reapply env and rerun. Actual Code UI replay now records wrong-SQLcl refusal, blocked Oracle, exit1 and corrected readiness in captures20–21. Slide15 shows the genuine refusal detail; the formal native harness separately covers the Java mismatch. Do not reset or replace the lab to repair tool selection.

## Keep reports and recover from refusal — slides 16–20

The manual explains the safe snapshot and HTML regeneration adapter before the commands. A normal completed run emits terminal, JSON and offline HTML; `--no-html` suppresses new HTML, and `report` renders the saved timestamped observation without probing the lab. Actual report/historical-snapshot rendering and browser Print / Save PDF now pass the linked observations. Slide 19 explains the reproduced token/role defect BUG-200, its native correction and read-only positive/negative outcomes. Slide 18 records BUG-199 and the independent Homebrew helper conflict without claiming a VM-creation check. Slide20 shows the actual compatible-report capture03, with print-preview04 and the genuine six-page saved PDF referenced in its notes.

## Timings, reviews and remaining acceptance — slides 21–25

Phase timings are UTC; the source record retains precise timestamps. Independent setup/design/construction rounds and responses are preserved. Quality3 accepts Phase4. Phase5 final release/live verification passes; independent documentation11 accepts Phase5 and [closure](sprint_E.32_closure.md) records completion. End with the dedicated Q&A slide25 and record actual PO feedback when available; no reaction or satisfaction is inferred from YOLO authority.

## Ordered executable rehearsal

These stages rehearse PBI-137/R1–R3 and PBI-138/R4–R8 on the prepared Mac. The native harness runs equivalent commands using unique private configuration/output paths and the fixed lesson refs; actual Code GUI inspection now passes with explicit maintainer test paths, while the current acquisition/bootstrap now passes the actual final learner-entry replay on the accepted existing host; no separate clean macOS desktop is required. Run from a fresh Bash with an unused setup checkout. Keep commands in this order; E.30 has its own independent selection below. Do not copy test-maintainer temporary paths from evidence.

### Stage A — acquire and install, slides 6–9

Use [the exact candidate acquisition and bootstrap subsection](sprint_E.32_user_manual.md#acquire-the-setup-checkout), including its native prerequisites and GitHub sign-in instructions. It explains native Homebrew installation and supported platform constraints before the script runs. From that acquired checkout, setup resolves native stable clients and saves private selections; it does not create/start a database.

```bash
cd "$HOME/foundation-setup" &&
  cd "$(git rev-parse --show-toplevel)" &&
  bash scripts/foundation.sh setup &&
  FOUNDATION_ENV=$(bash scripts/foundation.sh env) &&
  eval "$FOUNDATION_ENV"
```

Expect the seven actual executable paths/builds, safe JSON/HTML locations and FOUNDATION_READY for tool setup. Record the latest installed clients before selecting the lesson-qualified clients; these absolute executable paths are used only by the negative check below.

```bash
FOUNDATION_LATEST_JAVA=$(command -v java)
FOUNDATION_LATEST_SQLCL=$(command -v sql)
```

### Stage B — independently select the lesson builds, slide 10

The adapter uses the checksum-pinned vendor installers and retains other tools. For E.29, select both required clients and apply the checked environment in the current terminal.

```bash
bash scripts/foundation.sh setup --tools java,sqlcl \
  --select java=21.0.12.1+1 --select sqlcl=25.4.1.022.0618 &&
  FOUNDATION_ENV=$(bash scripts/foundation.sh env) &&
  eval "$FOUNDATION_ENV"
```

Expect Java21.0.12.1+1 (the observed vendor suffix may be -LTS) and SQLcl25.4.1.022.0618. For the independent E.30 branch, start from Stage A and select both clients here instead; do not borrow E.29 Java selection.

```bash
bash scripts/foundation.sh setup --tools java,sqlcl \
  --select java=21.0.12.1+1 --select sqlcl=25.4.2.37.1654 &&
  FOUNDATION_ENV=$(bash scripts/foundation.sh env) &&
  eval "$FOUNDATION_ENV"
```

### Stage C — retain compatible tools, slides 8–10

This explicit setup keeps the already selected qualified executables. It probes their actual identities and saves those same paths; it does not replace them with newest versions. Run after the corresponding Stage B branch.

```bash
bash scripts/foundation.sh setup \
  --use bash="$(command -v bash)" --use git="$(command -v git)" \
  --use gh="$(command -v gh)" --use python="$(command -v python3)" \
  --use java="$(command -v java)" --use sqlcl="$(command -v sql)" \
  --use podman="$(command -v podman)"
```

Expect the retained executable identities and builds, not a substituted release. The native acceptance repeats database readiness with this compatible selection.

### Stage D — acquire source, select the target and understand SQL, slides 11–14

First follow [the native connection inspection](sprint_E.32_user_manual.md#inspect-the-selected-native-connection), [no-clobber target creation](sprint_E.32_user_manual.md#describe-the-intended-target) and [exact E.29/E.30 acquisition](sprint_E.32_user_manual.md#acquire-the-exact-lesson-source) blocks. They identify the existing owned stack, Oracle Net versus HTTP, private record and required source; they create no database. Git-only review/publish commands and expected authority are in [the operation subsection](sprint_E.32_user_manual.md#check-the-selected-git-operation). The E.32 companion is the explicit permissions fixture for those examples, not the database source repository.


Before the readiness invocation below, the adapter validates the selected tools, Git metadata and local instance binding. Only then does it read the existing private SYS credential and connect to the selected PDB as SYSDBA. It writes a mode0600 temporary SQLcl script, disables history/updates and removes that script afterward. No DDL, DML, commit, installation or PROJECT operation occurs. Both invocations use the following wrapper. Angle-bracket fields below are runtime substitutions, never literal credentials: the service/database/PDB come from the validated descriptor; the password stays private; the body and marker are shown immediately afterward.

```sql
set echo off verify off define off
whenever sqlerror exit failure rollback
whenever oserror exit failure rollback
connect SYS/"<private-password>"@<selected-service> as sysdba
begin
  if nvl(upper(sys_context('USERENV','DB_UNIQUE_NAME')), '-') <> '<expected-database>'
    or nvl(upper(sys_context('USERENV','CON_NAME')), '-') <> '<expected-pdb>'
    or nvl(sys_context('USERENV','SESSION_USER'), '-') <> 'SYS'
  then raise_application_error(-20440, 'Unexpected training database, PDB or user'); end if;
end;
/
<body-below>
prompt <marker-below>
exit success
```

The first body records the native database release and actual identity, and requires one VALID APEX24.2 registry entry. Its marker is `FOUNDATION_NATIVE_READY`.

```sql
set heading off feedback off pages 0 serveroutput on
select 'FOUNDATION_DATABASE_RELEASE=' || version_full from v$instance;
select 'FOUNDATION_DB=' || upper(sys_context('USERENV','DB_UNIQUE_NAME')) || '/' || upper(sys_context('USERENV','CON_NAME')) from dual;
declare n number; begin
  select count(*) into n from dba_registry where comp_id='APEX' and status='VALID' and version like '24.2.%';
  if n <> 1 then raise_application_error(-20441,'Expected APEX24.2 VALID'); end if;
end;
/
```

The second complete body confirms the selected APEX release and exactly one unlocked ordinary LAB_USER in E1_DEV_C. Its marker is `APEX_TRAINING_WORKSPACE_READY`. Any SQL/native error, missing marker or timeout fails the check; private diagnostics are reduced to safe native error codes in the report. Independent HTTP checks still report their own observations.

```sql
declare
  matches number;
begin
  select count(*) into matches from apex_release where version_no like '24.2.%';
  if matches <> 1 then raise_application_error(-20441, 'Expected APEX 24.2'); end if;
  select count(*) into matches from apex_workspace_apex_users
    where workspace_name = 'E1_DEV_C' and user_name = 'LAB_USER'
    and is_admin = 'No' and is_application_developer = 'No' and account_locked = 'No';
  if matches <> 1 then raise_application_error(-20442, 'Expected an unlocked ordinary LAB_USER'); end if;
end;
/
```

Source: `scripts/foundation.py` queries and `docs/training/scripts/existing_target.py` connection_sql, identity_sql, run_sql and check_apex_with. The fenced bodies reproduce those sources; the wrapper explicitly shows every runtime substitution rather than exposing the generated credential file.

Now run the E.29 read-only readiness operation against the same source repository that was cloned. The adapter checks current repository read authority independently from selected Git HTTPS and reads current committed project metadata before native SQL.

```bash
bash scripts/foundation.sh check --lesson E29 --operation database \
  --repo rstyczynski/APEX_CICD_E.29_Foundation_2x:read \
  --project "$HOME/foundation-e29-receiver" \
  --target "$HOME/.config/apex-cicd/foundation-target-e32.json"
```

Expect FOUNDATION_READY, matching SQLcl/Java, actual FREE/FREEPDB1 and APEX24.2 ordinary account checks, selected native VM/container/port/network/pool and ORDS/static observations. For E.30 after its own Stage B/source acquisition, the complete command is:

```bash
bash scripts/foundation.sh check --lesson E30 --operation database \
  --repo rstyczynski/APEX_CICD_E.30_Name_Limit_Replay:read \
  --project "$HOME/foundation-e30-receiver" \
  --target "$HOME/.config/apex-cicd/foundation-target-e32.json"
```

### Stage E — refuse and recover before dependent work, slide 15

For the E.29 route, reuse Stage A’s actual latest SQLcl path as a temporary check override. This does not save that override. The compatibility check must refuse and block SQL; the marker stands for entering a dependent operation and must not print. No push/reset/deploy is performed.

```bash
bash scripts/foundation.sh check --lesson E29 --operation database \
  --repo rstyczynski/APEX_CICD_E.29_Foundation_2x:read \
  --project "$HOME/foundation-e29-receiver" \
  --target "$HOME/.config/apex-cicd/foundation-target-e32.json" \
  --use sqlcl="$FOUNDATION_LATEST_SQLCL" && printf 'NEXT_DEPENDENT_STEP\n'
FOUNDATION_REFUSAL_STATUS=$?
printf 'Readiness exit: %s\n' "$FOUNDATION_REFUSAL_STATUS"
```

Expect exit1, FOUNDATION_ACTION_REQUIRED and SQLcl mismatch with blocked Oracle; no next-step marker. The native harness separately substitutes actual latest Java and expects the Java handoff refusal. Recover by rerunning E.29 Stage B to select/reapply the qualified builds, then rerun the unchanged E.29 Stage D check and require FOUNDATION_READY. If a target mismatch remains, inspect the intended descriptor/private instance with its owner; do not replace the stack.

### Stage F — retain and inspect reports, slides 16–20

Follow the exact [disable/regenerate subsection](sprint_E.32_user_manual.md#keep-print-disable-or-regenerate-the-report). It explains that the regeneration command reads a safe historical JSON snapshot without probing or mutating the stack. Expect no HTML for the no-html run, then a new historical standalone HTML file. Open the real page, inspect current tools/results/next actions, activate Print / Save PDF and verify readable content. Actual compatible-report rendering, native six-page print preview and saved PDF inspection now pass; [UI execution record](tests/ui-execution-20261213.md). Standard/compatible/refusal-recovery integrated-terminal replay now passes on the prepared Mac; the clean macOS gate has been removed and final live release verification now passes.

## Presentation verification

The deck is generated with editable text/native bullets and embedded real captures. Package integrity, geometry, font policy (Arial prose/Courier code), bullet geometry and artifact-tool reimport are checked by the recorded validator. Every rendered slide is inspected at 1280×720; corrected slides are rendered and inspected again. This offline artifact inspection does not establish PowerPoint application behavior or completion of the live handover. The runtime uses the already installed bundled artifact tool because the dependency-loader tool is absent; no substitute package was installed. See [validation receipt](tests/presentation-validation.json).


## Latest actual UI results — seventh continuation, 13 December 2026

Native Safari rendered the actual compatible E.29 report and its six-page A4 print preview. Native Chrome then recovered independently. Its report Print / Save PDF action produced a genuine six-page PDF in the previous default E.31 screenshots folder; that newly created file was moved to [E.32 evidence](tests/e32-compatible-report.pdf), preserving unrelated E.31 files. All six pages were rendered with native Poppler26.12.0 and visually inspected at1100px: report identity/timestamp/READY, selected clients, all nineteen outcomes, private-location-only guidance and wrapped long paths remain legible. No physical printing or fresh database probe is claimed by this rendering check.

Chrome also exercised the updated gallery thumbnail, Next, Previous and Full resolution routes, and the actual conversation → separate expanded tool activity → index journey. Captures03–07 and [execution record](tests/ui-execution-20261213.md) preserve observed outcomes. These results supersede the earlier blanket browser/print/navigation outage descriptions; historical failure records remain dated evidence.

VS Code still fails its initial accessibility read after30 seconds. A supported Chrome `vscode://file/...` launch of the isolated training README was accepted, but the subsequent VS Code state read again timed out. Native Terminal remains tool-disallowed and is not retried. Standard/compatible/refusal-recovery integrated-terminal UI replay and its major captures remain unverified. The connected IAB host still reports unavailable; native Chrome is a working browser alternative. No inference is made from the unanswered Safari-availability question.

The tutorial fresh learner checklist also still lacks a desktop with no prepared tools, credentials or running services. Existing native minimal-PATH/isolated-config checks prove only the explicitly recorded prepared-host boundary. This sprint has not been given access to a separate clean macOS desktop; deleting or replacing the user's prepared host or private configuration is outside its scope. A clean supported macOS test desktop and restored supported VS Code control are required for that remaining replay. Browser and static evidence do not replace these criteria. Publication, final dependent phase exits and closure remain pending.

## Recovered Code and actual terminal journeys — 13 December 2026

Code is now visibly responsive. The [startup investigation](tests/code-startup-investigation-20261213.md) established a live main process with no editor renderer; Finder Open created a renderer and supported attachment later recovered. The PO independently confirmed responsiveness. No reinstall, broad process termination, profile deletion or lab reset occurred. The reason the earlier window disappeared remains unknown.

The manager executed latest-stable setup, explicit qualified Java/SQLcl selection, live standard E.29 readiness, explicit compatible path retention, live compatible readiness, wrong-build refusal and corrected readiness in the recovered Code Bash terminal. Standard, compatible and corrected checks each pass all19 actual checks against source HEADf9692bf561ee2c9865efe8b939861a1beeb71741 and the existing selected stack. Wrong SQLcl26.3.2.330.1443 refuses the required25.4.1.022.0618, blocks Oracle and returns exit1; the dependent-step marker is not executed. Default reports are produced; --no-html absence and historical regeneration pass visibly. [Actual execution and limits](tests/ui-execution-20261213.md), [gallery captures13–22](screenshots/index.html) and source JSONs preserve this new evidence.

This closes the prepared-host integrated-terminal access/replay gap. It does not qualify the guide's separate clean-desktop learner release checklist. The exact displayed acquisition/bootstrap instructions still require a macOS desktop with no prepared tools, credentials or running services. Existing native/GUI replays reused the prepared host, installed vendor distributions, authenticated account, acquired source and selected private target. No such separate clean macOS desktop is supplied or identified. Publishing prerequisites2.1.0, final dependent phase acceptance and sprint closure remain pending on that replay and live release verification; no lifecycle or backlog completion is claimed. Historical access-failure sections remain dated observations, superseded by this current result.

## Delivered release and closing discussion — slides22–25

[Actual2.1.0 publication](sprint_E.32_publication.md) verifies served/source equality, footer/changelog and live index keyboard roundtrip. [Current handover](sprint_E.32_handover.md) records the actual same-chat demonstration and PO feedback without inventing satisfaction. The final gallery contains36 actual captures. Slide24 summarizes delivered outcomes and unscheduled follow-on scope; slide25 opens Q&A. Native PowerPoint playback is not claimed; edited deck package/render/import inspection is separately recorded. Independent documentation11 accepted this material before the [canonical closure transition](sprint_E.32_closure.md).
