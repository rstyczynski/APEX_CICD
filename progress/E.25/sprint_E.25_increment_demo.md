# E.25 end-to-end demonstration

The goal is to replay representative APEXlang developer/release/user stories, determine whether separate classic and APEXlang staging can safely reach one native release for one application, and compare actual observations with historical classic evidence. [PPTX](sprint_E.25_increment_demo.pptx) follows the slide map below. [Requirements](requirements-evidence.md) own acceptance, [story selection](story-selection.md) explains original actor goals/exclusions, [manual](user_manual.md) owns operating prerequisites, [test record](sprint_E.25_tests.md) owns results, and [handover](sprint_E.25_handover.md) owns the review decision. [Gallery](screenshots/index.html) and [chat archive](chat/index.html) preserve navigable original evidence.

This is the bounded synthetic E.24/E.6 request application. E24 object/workspace names identify that qualified fixture. Production toolchain adoption, broader independent-operator NFR-4 and full product UC coverage are separate. Mixed staging uses the explicit limitation outcome, without accepting or deploying a mixed release.

## 1. Establish source and preparation — slides 1–7

### What the preparation commands do

Git reconstructs the exact independently approved controller from the retained bundle. npm installs only committed lockfile dependencies with scripts disabled. The controller's core/auth/CLI/action algorithms match E.24's shared 0.3.0 source. The existing prepared checkout may be reused only after exact identity inspection. Both branches below describe this same prepared environment; do not clone over an existing directory. An unavailable directory means run the acquisition block once, then the inspection block.

Acquisition, executed during this sprint from the repository root:

```bash
cd "$(git rev-parse --show-toplevel)"
git clone --branch main progress/E.25/artifacts/verifier-controller-final.bundle .local-apex/e25-approved-controller
npm ci --ignore-scripts --prefix .local-apex/e25-approved-controller
```

Expected: checkout 5ec1dc60f830630f73bf911a3abd1d0506647fd5 and ten pinned packages. The directory is disposable source/build input, never a credential store. This archived acquisition command is not part of the read-only rehearsal and must not be rerun over the existing checkout.

### Inspect prepared source and evidence

The commands below read Git identities and files. VS Code's code command must be on PATH for optional viewing commands in the manual. No personal home path or private connection record is required to inspect evidence.

```bash
cd "$(git rev-parse --show-toplevel)"
git -C .local-apex/e25-approved-controller rev-parse HEAD
cat progress/E.25/tests/executions.json
cat progress/E.25/story-selection.md
```

Expected controller 5ec1dc6, proposed candidate d74403d, integrated candidate 585645d and explicit fault/clean/release run IDs and five selected stories. Native prepared-host receipts identify E25PDB, E24_TARGET_APP and app 812103. The original E24PDB remains intact. HTTP 571 from the new pool was repaired through native ORDS secret configuration. Screenshots 1–3 show failure/recovery, and screenshots 4–8 show actual private developer login and a saved Builder edit. R102/S5 proves this bounded reconstruction, not independent human provisioning.

## 2. Author, capture and inspect the native stages — slides 8–10

Classic Hello-facing authoring occurred in real App Builder: sign into E24_TARGET_APP as the privately provisioned E25_DEV, open app 812103, page 1, Identification, Title, change it to E25 Hello classic contribution and Save. The actual Changes saved notification appears in capture 8. The native classic PROJECT export retains f812103.sql plus readable APX sidecars. Independent World authoring starts from the same Git baseline and renames the World LOV in APX. Its compiler validation and stage/verify pass separately.

### What the mixed evidence consumer checks

The reader reconstructs the retained Git bundle in its own temporary directory, verifies exact source/config identities and both independent native stage results, then inspects native combined-mode and stale-source refusals. It removes only its owned temporary checkout. It never stages, installs or modifies the target.

```bash
node tests/apexlang_replay.cjs mixed
```

Expected: PASS independently staged sources and combined/stale refusals, explicitly no coexistence/protection claim. [Mixed result](mixed-staging-result.md) explains the standard include-index conflict resolution, exact native diagnostics and supported alternatives. R99/R100 have the expressly allowed limitation outcome. Source inspection shows each whole-app snapshot omits the other's new definition; no actual overwrite is asserted.

The hosted replay workflow independently binds source, materializes committed SQL DDL in E24_OWNER, records DBMS_METADATA, and runs native PROJECT stage, verify, release, packaging, deployment and target capture as separate Actions steps. It checks SQLcl Release 26.3.2.0 Build 26.3.2.330.1443 against the candidate metadata before processing. Native source and capture equality precede behavioral execution. The readable native commands in slide 10 are the actually executed workflow sequence, not a local pipeline hidden in a helper.

## 3. Observe failed cleanup, retained reports and fresh recovery — slides 11–12

### What the cleanup consumer checks

The reader obtains actual GitHub job/status records and verifies both native-attested reports using the unchanged shared CLI/action trust logic. It checks all sixteen Oracle cases, unchanged raw/authenticated report bytes, actual cleanup step conclusions and attributable PR status history. A passing behavioral report remains independently verifiable when platform cleanup fails, but that failed workflow cannot publish Testing success. The exact controller/workflow trust is external to candidate code. The function reconstructs native bundle source in owned temporary directories and cleans them.

```bash
node tests/apexlang_replay.cjs cleanup
```

Expected: fault run 46970171898 has passing real Oracle/report verification, failed cleanup/result guard and Testing failure. Branch protection refuses its ordinary merge. Fresh run 46972369559 passes complete setup/tests/cleanup and publishes success; ordinary protected merge produces 585645d. Run 46974665639 freshly validates that actual integrated source. The automatic PR run 46970178270 is a separately recorded additional fresh execution. Historical green reports cannot accept a new candidate. R102/S4 and BUG-1 retain exact provenance.

## 4. Use the actual reconstructed form — slides 13–15

Open http://127.0.0.1:8185/ords/r/e24_target_app/e24-qualify/ on the prepared host. Sign in with the operator-supplied E24_USER password, without saving it. The page title is E25 replay — secure greetings and its button is Save E25 greeting. Credentials and session tokens are excluded from captures. If native deployment invalidates a prior session, open the base URL and sign in again rather than relying on an old browser tab.

Enter PL, a distinct new request key and APEXlang replay, then press Save E25 greeting. Expect Greeting request saved. Repeating that key reports ORA-20403. Change country to DE and use a distinct denied key; expect ORA-20402. The recorded key E25-UI-01 is retained evidence and should report duplicate if repeated. A new success changes synthetic target data; use an owned disposable target if rehearsing a fresh saved case. Captures 9–16 show actual login, inputs and outcomes in order. A previous notification can remain visible during input changes until the next submit, as capture 14 discloses.

### Independent Oracle checks

This complete SQL checks target identity, exact allowed request/audit contents, absent denied request/audit and the deployed page title. UNISTR avoids the demonstrated piped client literal issue while preserving the exact expected em dash. It performs no business mutation. The helper supplies one native SQLcl invocation, checks exact project/tool release/build before lifecycle operations, uses an outside-checkout saved profile, and retains guarded output. It does not sequence a pipeline.

```sql
set serveroutput on
select user as target_schema,sys_context('USERENV','CON_NAME') as target_pdb from dual;
declare n number;
begin
 select count(*) into n from greeting_requests r join greeting_audit a on a.country_code=r.country_code and a.request_key=r.request_key and a.actor=r.actor where r.country_code='PL' and r.request_key='E25-UI-01' and r.greeting_text='Hello APEXlang replay' and r.actor='E24_USER';
 if n<>1 then raise_application_error(-20901,'Expected exactly one correct browser request/audit pair');end if;
 select count(*) into n from greeting_requests where request_key='E25-UI-DENIED';
 if n<>0 then raise_application_error(-20902,'Denied browser request persisted');end if;
 select count(*) into n from greeting_audit where request_key='E25-UI-DENIED';
 if n<>0 then raise_application_error(-20903,'Denied browser audit persisted');end if;
 select count(*) into n from apex_application_pages where application_id=812103 and page_id=1 and page_title='E25 replay '||unistr('\2014')||' secure greetings';
 if n<>1 then raise_application_error(-20904,'Expected replay page identity/title');end if;
 dbms_output.put_line('PASS exact allowed browser pair, no duplicate pair, no denied request/audit, replay page identity');
end;
/
```

On the prepared host, with e25-target in the operator-owned E25_CONNECTIONS profile directory:

```bash
python3 progress/E.25/native_sqlcl.py progress/E.25/tests/browser-assertions.sql /private/tmp/e25-demo-browser-check.log --connection e25-target
```

Expected: E24_TARGET/E25PDB and PASS exact browser pair, no duplicate/denied rows and page identity. The archived original assertion failure and diagnostic remain linked from the test record. R102/S1/S2 combines actual browser observations with independent SQL and the sixteen-case native suite.

## 5. Verify native artifact, upgrade and repeat — slide 16

### What the native regression consumer checks

The reader compares every ZIP member and its bytes with the native release commit, checks the release descends directly from the tested candidate without source changes, and binds all 23 captured application files plus independent source definitions to actual Oracle outcomes. A separate read-only post-repeat Oracle observation compares every field/key in twenty expected request/audit pairs and the browser pair. The exact final archive undergoes native deployment and zero-change repeat in E25PDB. The diagnostic mixed stages do not authorize deployment.

```bash
node tests/apexlang_replay.cjs native
```

Expected: all archive bytes/source/definitions match and exact retained rows survive native zero-change repeat. The hosted job establishes fresh empty-target installation; the owned clone establishes the app upgrade/repeat boundary. No recovery from a misleading failed-import EXECUTED ledger is claimed. R102/S3 and B3 share immutable receipt inputs for separate assertions, not a cached acceptance authority.

## 6. Challenge freshness and review the comparison — slides 17–22

### What the story consumer checks

The reader runs the existing authentic CLI verifier against the final genuine merged-source report and exact integrated source. An actual pending relevant APX edit in its owned temporary checkout must reject that prior evidence. It also checks browser/retention receipts and hashes the historical records used by the five-story inventory. The temporary source is removed after checking. It never changes the original candidate or report.

```bash
node tests/apexlang_replay.cjs stories
cat progress/E.25/comparison.md
```

Expected: real current-candidate acceptance, relevant-edit stale refusal, exact browser/retention checks and explicit historical limitations. E.5/E.6 classic page/authentication evidence and E.21 native release evidence use different application shapes, versions, hosts and workloads. Classic 25.4.1/APEX 24.2 and new 26.3.2/APEX 26.2 observations are not controlled paired benchmark samples. Comparable effort, no-op churn and isolated speedup remain Unknown. Do not infer savings or full product acceptance from these observations. R103 consumes this same execution evidence without another classic campaign.

## 7. Review evidence, quality and decision — slides 23–26

Current statuses after verified manager closure: PBI-099, PBI-100, PBI-102 and PBI-103 are Done; BUG-1 is fixed. PBI-054 and PBI-093–095 remain Proposed. No sprint children or new proposals were registered. The four assigned PBIs retain individual criteria: PBI-099/100 accept only the documented permitted limitation outcome, PBI-102 requires real bounded replay, and PBI-103 requires the qualified comparison. BUG-1 additionally requires real fault/clean hosted status evidence. No new backlog item or implicit assignment arises. Broader PBI-093–095, NFR-4 and production/Lifecycle Architecture acceptance retain separate owners. The [handover](sprint_E.25_handover.md) records actual completed review/gates and truthful lifecycle decision.

### Offline navigation and provenance

Open screenshots/index.html directly from the checkout. Use the thumbnail overview, Next/Previous and full-resolution links. Each caption connects observed UI, requirement/story and execution record. Chat index links timestamp/thread snapshots to actual readable conversation, separate tools and structured source. Unavailable/buffered/truncated/later history remains explicit. The final response can only appear in a later continuation snapshot. No reconstruction or completeness claim.

## Slide map

1. APEXlang story replay
2. Agenda
3. Scope and user goals
4. Native responsibilities
5. Developer and user journey
6. Select five unique story boundaries
7. Prepare the owned target
8. Capture a real Builder contribution
9. Submit the APEXlang replay candidate
10. Inspect native processing in Actions
11. Retain reports when platform cleanup fails
12. Require fresh successful cleanup
13. Verify the actual reconstructed application
14. Reject a duplicate request
15. Reject a denied country
16. Preserve exact data through native repeat
17. Mixed staging and historical comparison
18. Independent stages each pass
19. Combined native verification refuses both modes
20. Keep the limitation outcome explicit
21. Compare correctness at the actual story boundary
22. Separate measurements from unknowns
23. Review outcomes and next decisions
24. Assigned outcomes and remaining product scope
25. Use the delivered evidence package
26. Questions and next steps
