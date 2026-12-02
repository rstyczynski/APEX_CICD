# E.24 native APEXlang qualification walkthrough

The goal is to inspect a real native source-to-application round trip, understand what the new representation preserves and review remaining test-evidence work. This is a checkpoint demonstration, not final sprint acceptance. [Slides](sprint_E.24_increment_demo.pptx), [manual](user_manual.md), [checklist](requirements-evidence.md), [gallery](screenshots/index.html) and [chat archive](chat/index.html) are the current entry points. Commands below use one Bash session in the progress checkout. Git, Node, Python 3, GitHub CLI authentication and the prepared-host prerequisites in the manual are required for their respective stages. Read-only evidence inspection works without Oracle.

## 1. Establish source and responsibility — slides 1–4

Start inside APEX_CICD. The independent companion clone must exist at sprint-work/E.24 at the commit in source-state.json. If absent, clone https://github.com/rstyczynski/APEX_CICD_E.24 into that path using normal GitHub authentication, then check out that recorded commit. Do not replace an existing dirty clone. Current source-state.json gives the exact controller and frozen product release.

```bash
cd "$(git rev-parse --show-toplevel)"
git -C sprint-work/E.24 status --short
cat progress/E.24/source-state.json
cat sprint-work/E.24/.dbtools/project.config.json
```

Expected: clean companion state, native sqlcl.version 26.3.2.0 and apex.apexlang true. Read support/checks.cjs to see the shared narrow output guard. Git holds source/history; Actions exposes sequencing; PROJECT owns lifecycle operations; APEXlang/APEX compile and run definitions; utPLSQL asserts behavior. These are mandatory native responsibilities, not a second framework. R97-1/2.

## 2. Inspect the captured source and native lifecycle — slides 5–9

```bash
cat progress/E.24/tests/native-first-export.log
cat progress/E.24/tests/native-verify-simple-branch.log
cat progress/E.24/tests/native-release-0.1.0.log
cat progress/E.24/tests/native-artifact-provenance.json
```

Expected: actual source capture; native verification with zero errors/warnings; release 0.1.0; all 43 archive files equal frozen Git dist files. The archive has .apx, MMD, assets, native changesets and a runApexScript controller invoking apex import during deployment. It is not precompiled classic SQL. Inspect the native operations in execution order in the retained scripts capture-native.sql, stage-native.sql, verify-native.sql, release-native.sql, package-native.sql and deploy-native.sql. These are historical executed inputs, not commands to restage an already released tree. Workspace/schema/app/alias mappings are private deployment inputs, separate from source authority. R97-1/2.

## 3. Check native output and selection contracts — slide 10

```bash
bash tests/run.sh --unit --new-only progress/E.24/new_tests.manifest
```

The root runner calls the exact mirrored companion guard suite and eight native-input contracts. The latter uses actual captured APX/page/MMD/icon bytes in disposable Git repositories and the unchanged E.22 verifier/policy, pinned by hashes. Seven relevant mutations select both e5/e6 and reject prior local synthetic feedback; README-only preserves permitted local acceptance. Every synthetic record is refused by authenticated enforcement. Temporary repositories/reports are cleaned per case. Expected: two passing runner entries, six guard and eight native-input tests; no Oracle or authenticated PR pass. Original red/green logs are retained. R97-2 / R101-1 partial; PBI-097.1 / PBI-101.1.

## 4. Inspect the fidelity mutations and restoration — slides 11–12

```bash
git bundle verify progress/E.24/tests/fidelity-capture-history.bundle
cat progress/E.24/tests/native-fidelity-rename-capture-complete.diff
cat progress/E.24/tests/native-fidelity-delete-capture.diff
cat progress/E.24/tests/native-restored-baseline.json
```

Expected: complete captured Git history; old rename path deleted/new path added; page 10 and probe binary deleted without orphans; all 23 restored baseline files exactly equal the frozen application. The original five icons and added 1,045-byte binary were checked against actual Oracle BLOB bytes. Add/edit/shared substitution, rename and deletion used native imports/capture. Seven applicable THEME$ template components are included; no translations are present. Internal numeric-ID and ZIP deployment-context differences are stated in the test report. R98-1/2.

## 5. Follow the real application journey — slides 13–17

Open screenshots/index.html directly in a browser. Use Next/Previous, select reconstructed success, and open the full-resolution image. Captures 01–05 show the baseline; 06–12 show reconstructed runtime. Captions link exact SQL checks and acceptance. The gallery needs no server/external assets.

On the prepared host open http://127.0.0.1:8184/ords/r/e24_target_app/e24-qualify/. Sign in as E24_USER using its privately supplied credential. The recorded journey entered PL, E24-ROUNDTRIP-UI-01 and APEXlang reconstructed UI, clicked Submit greeting and saw Greeting request saved. A second click produced ORA-20403. Changing country to DE and request key to E24-ROUNDTRIP-UI-DENIED produced ORA-20402. Those keys are now retained evidence: repeating the success key correctly reports duplicate. To demonstrate another success choose a new unique key, then repeat it for refusal; this adds synthetic business data. Keep passwords/session data out of captures and decline browser password saving.

Read-only native verification input tests/browser-database-check.sql is listed completely below before invocation. It verifies the recorded UI journey, absent deleted page/asset, all fields of twenty retained pairs, target identity and invalid objects. It never runs the destructive legacy test fixture.

```sql
set serveroutput on
DECLARE n number; a number; denied number; BEGIN
select count(*) into n from greeting_requests where request_key='E24-ROUNDTRIP-UI-01' and country_code='PL' and greeting_text='Hello APEXlang reconstructed UI' and actor='E24_USER';
select count(*) into a from greeting_audit where request_key='E24-ROUNDTRIP-UI-01' and country_code='PL' and actor='E24_USER';
select (select count(*) from greeting_requests where request_key='E24-ROUNDTRIP-UI-DENIED')+(select count(*) from greeting_audit where request_key='E24-ROUNDTRIP-UI-DENIED') into denied from dual;
if n<>1 or a<>1 or denied<>0 then raise_application_error(-20001,'browser exact pair / denied-row assertion failed');end if;
dbms_output.put_line('PASS exact browser success pair, duplicate remains one pair, country denial has zero rows');
END;
/
select count(*) deleted_page_count from apex_application_pages where application_id=812103 and page_id=10;
select count(*) deleted_asset_count from apex_application_static_files where application_id=812103 and file_name='fidelity-probe.bin';

set serveroutput on
set pagesize 100 linesize 200
declare n number; a number; bad number; begin
 select count(*),sum(case when country_code='PL' and greeting_text='Retained greeting '||to_number(substr(request_key,-2)) and actor='E24_USER' then 0 else 1 end) into n,bad from greeting_requests where request_key like 'E24-RETAIN-%';
 select count(*) into a from greeting_audit where request_key like 'E24-RETAIN-%' and country_code='PL' and actor='E24_USER';
 if n<>20 or a<>20 or nvl(bad,0)<>0 then raise_application_error(-20001,'Retained request/audit fields changed');end if;
 dbms_output.put_line('PASS all fields of twenty retained request/audit pairs');
end;
/
select application_id,workspace,owner,alias from apex_applications where application_id=812103;
select count(*) invalid_production_objects from user_objects where status='INVALID' and object_name in ('GREETING_CONTRACT','HELLO_ENTRY_API','SECURE_GREETINGS');
```

```bash
python3 progress/E.24/native_sqlcl.py --connection e24-target progress/E.24/tests/browser-database-check.sql /private/tmp/e24-demo-browser-check.log
cat /private/tmp/e24-demo-browser-check.log
```

Expected: PASS exact browser pair/denied-row assertions; zero deleted-page/asset counts; PASS twenty retained pairs; app 812103 / E24_TARGET_APP / E24_TARGET / E24-QUALIFY; zero invalid production objects. The helper checks exact build/project release before lifecycle operations and uses the existing native saved profile outside the checkout. See the separate HTTP receipt and SQL checks for the independently executed headless form journey. R98-1/2.

## 6. Inspect hosted Oracle evidence — slide 18

```bash
gh run view 46937693953 --repo rstyczynski/APEX_CICD_E.24
cat progress/E.24/tests/hosted-native-46937693953/e24-native-46937693953/native-tests.log
cat progress/E.24/tests/hosted-native-46937693953/e24-native-46937693953/repeat.log
```

Expected: successful named controller at 48e1bab; fifteen real Oracle tests with zero failures/errors; 0 new / 21 previously executed changesets and preserved twenty pairs. The current controller a81d0d8 passes fresh run 46941173445; its downloaded evidence and all-member Git comparison are in tests/hosted-artifact-provenance.json. Each visible workflow step declares its actual setup and operation. Fifteen direct tests do not attest the PBI-101 CLI/authenticated PR verifier. R97-1, scoped integration regression.

## 7. Review failure/recovery and historical comparison — slides 19–29

Read the failure slides alongside sprint_E.24_bugs.md. Installation exhausted VM storage and required native removal/reinstall after volume growth. Native config printing failed; generated metadata/native set supplied the narrow supported alternative. Slash-branch verification failed and a simple branch passed. Workspace conflict gave false native success/ledger state; the guard refused it and only a fresh disposable target was qualified. Dirty-source partial export is refused by the updated shared guard. An unsupported utPLSQL overload was corrected from pinned native APIs; destructive fixture cleanup was moved before retained-data seeding. Hosted released-state verification was corrected to compare the frozen release; the original failure remains. Browser-host/native-window issues later recovered. None of these recoveries authorize hidden ledger repair or custom PROJECT replacement.

Historical classic evidence comes from E.19 native lifecycle and E.22 application/source/test records, including the exact E.6 classic input captured there. The new stack uses SQLcl 26.3.2/APEX 26.2 versus historical 25.4.1/APEX 24.2, and hosted/local OS, architecture, Java builds and setup differ. The app snapshot/test fixture is shared where attributable. No controlled paired timing, review-effort or performance-benefit measurement exists; no causal speedup is claimed. E.25 comparison/replay remains separately planned. R97-2/R98-2.

## 8. Assess unfinished work and next decision — slides 30–34

PBI-097 and PBI-098 have substantial observed native evidence, with final parent gates/status review pending. PBI-097.1 is tested and supplies six output contracts; PBI-097.2 covers native local/hosted qualification. PBI-101 is under construction: eight native-input selection/freshness contracts are verified, including permitted unrelated local reuse and rejection of synthetic enforced evidence. Real exported-source Oracle execution/reuse and failing/corrected CLI/authenticated PR propagation remain unimplemented/unverified. The PLAN explicitly requires Product Owner disposition for missing broader PBI-093–095 prerequisite behavior. The pending question asks for only the minimum prerequisite, not assignment of those entire PBIs. See remaining-work.md for exact interfaces, attempted probe, alternatives and required decision. Direct native tests, fixture fallback, simulated attestations and falsified older-build metadata cannot satisfy that criterion.

Full sprint A/B gates, P15 exact scope reconciliation, final audit, acceptance and closure remain pending. The [handover record](sprint_E.24_handover.md) identifies checks actually performed and unresolved work. Discuss the scoped prerequisite disposition, then finish PBI-101 with fresh affected gates. Keep lifecycle Progress until all accepted outcomes are verified; no closure is inferred from this demonstration.

## Complete slide map

Slide 1: Native APEXlang qualification.

Slide 2: Agenda.

Slide 3: Qualify representation and trustworthy behavior.

Slide 4: Native components retain delivery ownership.

Slide 5: Follow the actual native journey.

Slide 6: Start from the pinned companion checkout.

Slide 7: Resolve configuration and compiler placement.

Slide 8: Inspect capture through native release.

Slide 9: Attribute every file in the native archive.

Slide 10: Check native output and selection contracts.

Slide 11: Follow add, edit, rename and deletion.

Slide 12: Restore and compare the accepted baseline.

Slide 13: Inspect the pre-round-trip application baseline.

Slide 14: Submit in the reconstructed native application.

Slide 15: Repeat the request and verify refusal.

Slide 16: Check country authorization after reconstruction.

Slide 17: Run the recorded read-only Oracle assertions.

Slide 18: Inspect the isolated hosted native execution.

Slide 19: Failures and recovery remain visible.

Slide 20: Storage exhaustion interrupted native installation.

Slide 21: Native config printing failed unattended.

Slide 22: Slash-branch native verification failed.

Slide 23: Mapping conflict exposed misleading native success.

Slide 24: Dirty source caused partial native capture.

Slide 25: Pinned utPLSQL API rejected an assumed overload.

Slide 26: Legacy fixture cleanup erased retention sentinels.

Slide 27: Hosted released-state verification needed correction.

Slide 28: Evidence access recovered without fabricated UI.

Slide 29: Classic comparison has defined limits.

Slide 30: Assess remaining work and decide the prerequisite.

Slide 31: Assigned items and scoped supporting increments.

Slide 32: The missing prerequisite needs the PLAN decision.

Slide 33: Next decision and completion conditions.

Slide 34: Questions and next decision.
