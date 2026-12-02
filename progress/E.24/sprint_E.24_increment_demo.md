# E.24 native APEXlang qualification walkthrough

The goal is to inspect a real native source-to-application round trip, understand what the new representation preserves and inspect actual behavioral and authenticated test evidence. Final acceptance follows the requirement checklist and recorded gates. [Slides](sprint_E.24_increment_demo.pptx), [manual](user_manual.md), [checklist](requirements-evidence.md), [gallery](screenshots/index.html) and [chat archive](chat/index.html) are the current entry points. Commands below use one Bash session in the progress checkout. Git, Node, npm, unzip, Python 3, GitHub CLI authentication and the prepared-host prerequisites in the manual are required for their respective stages. Read-only evidence inspection works without Oracle.

## 1. Establish source and responsibility — slides 1–4

Start inside APEX_CICD. The independent companion clone must exist at sprint-work/E.24 at the commit in source-state.json. If absent, clone https://github.com/rstyczynski/APEX_CICD_E.24 into that path using normal GitHub authentication, then check out the recorded companionHead commit. Do not replace an existing dirty clone. Current source-state.json distinguishes companion head, native controller, original frozen product release and the public shared qualifier.

### Explain frozen verifier preparation

Before the later contract/evidence invocations, reconstruct the approved existing verifier from its retained Git bundle if that disposable checkout is absent. Do not overwrite an existing dirty checkout. npm ci uses its committed lockfile. The source-check script validates independent Git identity, every tracked file hash, the bundle digest and required module availability. Scratch contains only reconstructible source/dependencies, never connection settings or credentials. Existing E.22 contract assets remain tracked in sprint-work/E.22 and retain their original explicit source pins.

```bash
cd "$(git rev-parse --show-toplevel)"
git -C sprint-work/E.24 status --short
cat progress/E.24/source-state.json
cat sprint-work/E.24/.dbtools/project.config.json
if test ! -d .local-apex/e24-approved-controller/.git; then
  git clone progress/E.24/artifacts/verifier-controller.bundle \
    .local-apex/e24-approved-controller
fi
npm ci --ignore-scripts --prefix .local-apex/e24-approved-controller
node tests/apexlang_source.cjs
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

The root runner calls the exact mirrored companion guard suite and eight native-input contracts. The latter uses actual captured APX/page/MMD/icon bytes in disposable Git repositories and the unchanged E.22 verifier/policy, pinned by hashes. Seven relevant mutations select both e5/e6 and reject prior local synthetic feedback; README-only preserves permitted local acceptance. Every synthetic record is refused by authenticated enforcement. Temporary repositories/reports are cleaned per case. Expected: three passing runner entries, six guard, eight native-input and nine prepared-context/refusal cases. Five inherited guard cases stay with the new refusal boundary. This contract stage alone supplies no Oracle or authenticated PR pass. Original red/green logs are retained. R97-2 / R101-1 contract coverage; PBI-097.1 / PBI-101.1.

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
gh run view 46941173445 --repo rstyczynski/APEX_CICD_E.24
cat progress/E.24/tests/hosted-native-46941173445/e24-native-46941173445/native-tests.log
cat progress/E.24/tests/hosted-native-46941173445/e24-native-46941173445/repeat.log
```

Expected: successful named controller at 48e1bab; fifteen real Oracle tests with zero failures/errors; 0 new / 21 previously executed changesets and preserved twenty pairs. The current controller a81d0d8 passes fresh run 46941173445; its downloaded evidence and all-member Git comparison are in tests/hosted-artifact-provenance.json. Each visible workflow step declares its actual setup and operation. Fifteen direct tests do not attest the PBI-101 CLI/authenticated PR verifier. R97-1, scoped integration regression.

## 7. Qualify actual CLI and authenticated PR outcomes — slides 19–23

### Explain the independent source preparation

The existing prepared-target ABI receives the candidate identity, actual build/context, native archive digest and independently frozen Oracle definition baseline. The Actions workflow calls native SQLcl on the complete committed DDL below in a separate E24_OWNER reference schema before target deployment. SQLcl PROJECT alone stages, verifies, releases, packages and deploys a separate Git checkout to E24_TARGET. Native PROJECT then exports the actual target; all 23 application files/assets must equal the committed candidate. The existing CLI installs only test fixtures and runs utPLSQL. This source is shown for the executed workflow, not for replay against the retained demonstration database.

```sql
set serveroutput on
@src/database/e24_owner/tables/country_permissions.sql
@src/database/e24_owner/tables/greeting_audit.sql
@src/database/e24_owner/tables/greeting_requests.sql
@src/database/e24_owner/tables/hello_entries.sql
@src/database/e24_owner/package_specs/greeting_contract.sql
@src/database/e24_owner/package_specs/hello_entry_api.sql
@src/database/e24_owner/package_specs/secure_greetings.sql
@src/database/e24_owner/package_bodies/greeting_contract.sql
@src/database/e24_owner/package_bodies/hello_entry_api.sql
@src/database/e24_owner/package_bodies/secure_greetings.sql
@src/database/e24_owner/ref_constraints/greeting_audit.e24_owner.greeting_requests.sql
select name,line,text from user_errors order by name,sequence;
declare n number; begin select count(*) into n from user_errors;if n<>0 then raise_application_error(-20001,'Independent committed-source reference did not compile');end if;end;
/
```

### Explain the real evidence checks before invoking them

The read-only behavior consumer reconstructs each actual proposed merge from its retained native Git bundle and checks immutable head/base parents. It invokes the existing CLI with native GitHub/Sigstore enforcement, independent trust and exact repository/workflow/controller/run/candidate expectations. The compiler-valid no-op run has one real page-process failure and must authenticate yet reject; the correction must authenticate and accept all sixteen cases. Actual GitHub workflow and PR Testing statuses are also checked. The public companion carries nonsecret synthetic/already-public qualification input, while the primary remains private.

The freshness consumer clones only disposable test copies. It changes real APX code, a captured added page, deletion, rename, shared definition, binary bytes and MMD. Dirty and committed mutations must refuse the unchanged real report and select e5/e6. A README-only commit must retain permitted local acceptance and original evidence bytes/run ID/time. This local reuse does not replace the current complete authenticated PR gate. The native consumer independently compares every archive member with its native Git distribution, verifies independent source/capture/definition bindings and actual twenty-pair upgrade/repeat/cleanup receipts. Temporary clones are cleaned. These commands do not execute destructive Oracle fixtures or alter the PR.

```bash
node tests/apexlang_real.cjs behavior
node tests/apexlang_real.cjs stale
node tests/apexlang_real.cjs native
```

Expected: genuine signed red refusal and green acceptance, seven relevant mutation refusals, one README-only local reuse, all 44 native archive member hashes equal Git, all 23 application files match and twenty retained pairs preserve every checked field. Red run 46954064248 tests proposed merge cbaa75e; green run 46956295774 tests proposed merge 0b42212. The qualified shared controller is a0299d6 and executing version is 0.3.0. The primary original product remains frozen at 071fe7c/native release 0.1.0; these controlled PR candidates do not claim an ordinary merge or production rollout. R101-1/2, R97-1 and current native regression.

## 8. Review failure/recovery and historical comparison — slides 24–36

Read the failure slides alongside sprint_E.24_bugs.md. Installation exhausted VM storage and required native removal/reinstall after volume growth. Native config printing failed; generated metadata/native set supplied the narrow supported alternative. Slash-branch verification failed and a simple branch passed. Workspace conflict gave false native success/ledger state; the guard refused it and only a fresh disposable target was qualified. Dirty-source partial export is refused by the updated shared guard. An unsupported utPLSQL overload was corrected from pinned native APIs; destructive fixture cleanup was moved before retained-data seeding. Hosted released-state verification was corrected to compare the frozen release; the original failure remains. Browser-host/native-window issues later recovered. None of these recoveries authorize hidden ledger repair or custom PROJECT replacement.

Historical classic evidence comes from E.19 native lifecycle and E.22 application/source/test records, including the exact E.6 classic input captured there. The new stack uses SQLcl 26.3.2/APEX 26.2 versus historical 25.4.1/APEX 24.2, and hosted/local OS, architecture, Java builds and setup differ. The app snapshot/test fixture is shared where attributable. No controlled paired timing, review-effort or performance-benefit measurement exists; no causal speedup is claimed. E.25 comparison/replay remains separately planned. R97-2/R98-2.


The added fixture initially omitted its new test from utPLSQL discovery despite fifteen other passes. The unchanged verifier rejected the reduced inventory. A blank suite/hook annotation separator fixes discovery, after which all sixteen tests execute. Native private attestation also fails on the user-owned private plan. The authorized public nonsecret companion uses the same native provider and retains the private primary repository. Local native Sigstore verification needs normal authorized cache/network access. These failures and repairs preserve original receipts and do not weaken authenticity.

## 9. Review delivery and closure — slides 37–41

PBI-097 delivers native lifecycle/pins/artifact authority and required refusals. PBI-098 delivers supported reconstruction fidelity, actual mutations/assets/private mappings, real behavior, clean repeat and explicit comparison gaps. PBI-101 delivers real source-aware selection/freshness, permitted local reuse and actual failed/corrected Oracle outcomes through the same CLI and authenticated PR action. Children PBI-097.1/.2 and PBI-101.1/.2 refine those delivered outcomes. No broader PBI-093–095 completion is claimed.

All required A2/A3/B1/B2/B3 gates pass in order. New and existing manifests are disjoint and their complete union is the registered apexlang component. The [test record](sprint_E.24_tests.md) owns exact logs/counts and limits, the [requirement checklist](requirements-evidence.md) owns acceptance tracing, and the [handover](sprint_E.24_handover.md) owns documentation review and closure. E.25 remains Planned. Production adoption, full story replay, native mixed staging and retained failed-import recovery remain separately bounded. No causal speedup or new classic full replay is claimed.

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

Slide 19: Prepare the frozen shared verifier.

Slide 20: Bind independent source and actual native target.

Slide 21: Reject a compiler-valid broken process.

Slide 22: Accept the fresh correction through the same gate.

Slide 23: Challenge the real report freshness.

Slide 24: Failures and recovery remain visible.

Slide 25: Storage exhaustion interrupted native installation.

Slide 26: Native config printing failed unattended.

Slide 27: Slash-branch native verification failed.

Slide 28: Mapping conflict exposed misleading native success.

Slide 29: Dirty source caused partial native capture.

Slide 30: Pinned utPLSQL API rejected an assumed overload.

Slide 31: Discovery exposed an omitted native test.

Slide 32: Legacy fixture cleanup erased retention sentinels.

Slide 33: Hosted released-state verification needed correction.

Slide 34: Evidence access recovered without fabricated UI.

Slide 35: Private attestations required a supported repository.

Slide 36: Classic comparison has defined limits.

Slide 37: Review delivery and the next sprint.

Slide 38: Assigned outcomes and supporting increments.

Slide 39: The existing ABI resolves the narrow execution path.

Slide 40: E.25 follows the qualified foundation.

Slide 41: Questions and next steps.
