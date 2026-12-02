# E.24 observed failures and repairs

## Native config table display

SQLcl 26.3.2 config list returns a rendering error; debug stack traces ProjectUtils.printTable calling String.repeat with count -3. COLUMNS/LINES and set linesize do not resolve it. Native config set and generated metadata establish the setting. No custom configuration authority replaces PROJECT. Logs: tests/config-render-debug.log and config-render-verbose.log.

## Isolated installation storage

The first APEX installation failed on full Podman VM storage, leaving APEX LOADING. Native removal, VM disk/partition/filesystem growth and a clean native install resolve this. Retained APEX stays 24.2.0. See tests/storage-recovery.md and native original/retry/health logs.

## Native ORDS and utPLSQL prerequisites

The first ORDS invocation omitted the required proxied gateway user and failed with an explicit diagnostic. The next invocation exited 1 with no detailed error and did not create its config directory; provisioned an owned native configuration directory and repeated the same native install with APEX_PUBLIC_USER. The final install succeeds. The first utPLSQL install assumed a USERS tablespace absent from a seed PDB and failed before creating its user. The retry supplies E24_DATA and a generated redacted password to the native installer; it succeeds, then the framework account is locked. The temporary ORDS installer user is dropped. No password is stored in checkout scratch. Original/retry logs are retained with explicit redactions.

## Native verify on a slash branch

Stage on feature/qualification creates changes/feature/qualification/stage.changelog.xml and release.changelog includes that full path. Native `project verify` reports StageChangelogComplete ERROR looking for changes/feature/stage.changelog.xml, despite other source/payload checks passing. Native process returns zero. This is a genuine failed verification, not a pass. The narrow invocation adapter is corrected to recognize a nonzero Errors summary. Branch naming is an implementation choice, not a mandatory PBI criterion. Preserve the failed generated dist tree in disposable .local-apex/e24-stage-slash-failure-dist, rename the unpushed branch to e24-qualification and rerun native stage/verify from the same committed source. Do not repair generated changelog paths with custom lifecycle logic. No acceptance on slash branches is claimed.

## Native APEX import failure still records a successful changeset

First deployment deliberately maps source application 812103 to another workspace while the author copy still owns that instance-wide ID. Native APEX refuses deletion across workspaces with ORA-20987. Source application remains owned by E24_OWNER/E24_APP. Database migrations have already created target definitions. Native output then reports Liquibase Update successful and Operation completed successfully, although APEXlang Import Errors is present. The invocation guard rejects the output; no release acceptance is recorded. Inspect the target ledger and app state separately rather than trust the native success sentence.

This negative test detects a private mapping conflict required by PBI-098. The experiment must preserve its log and incomplete target state observation. Do not repair DATABASECHANGELOG by custom SQL or claim atomic rollback. Reset only the disposable target fixture through normal schema removal/recreation, remove only the owned author application through the documented native APEX API after its baseline is frozen, and attempt a fresh native deployment with an unambiguous same-ID target mapping. Resetting a disposable test fixture is not successful recovery of a production failed release. A broader retained-target repair remains unqualified; no custom lifecycle substitute is authorized.

## Native test harness API correction

The first fifteen-test invocation compiled all expected test packages and discovered fifteen tests, but failed before execution with PLS-00306 because the pinned utPLSQL version does not expose a_fail_on_errors. Its actual ut.pks confirms supported procedure/function overloads. The correction calls the native JUnit table-function reporter, parses its XML with Oracle XMLTABLE, and raises a native Oracle error if execution count differs from fifteen or any testcase has failure/error/skipped. The actual retry runs fifteen tests with zero failures/errors/skips. This is native utPLSQL execution and report checking, not an apxTest CLI or authenticated PR-verifier result. Original failure and corrected JUnit output remain separate logs.

## Reused destructive fixture clears synthetic retention rows

The direct fifteen native tests pass, but post-test retention fails with ORA-20001. Inspection of the unchanged historical E.6 test package shows %rollback(manual), unscoped deletes from greeting_requests/greeting_audit and commits in setup/cleanup. It therefore deliberately requires an empty disposable fixture and does not preserve unrelated greeting records. The twenty synthetic E.24 target pairs were cleared by this test fixture, after native repeat retention had passed. Source-author business data and all retained prior-sprint targets are untouched.

Correct Actions sequencing: run destructive historical test fixtures only on the fresh disposable target, clean test objects and temporary country permission, then seed twenty exact request/audit pairs and execute/check the identical native archive repeat. Preserve the failed retention observation and distinguish migration preservation from fixture destruction. Do not silently rewrite historical fixtures, blame PROJECT for the test deletes, claim those tests preserved the sentinels, or present reseeding synthetic data as recovery of user data. This supports P15 isolation/cleanup rather than expanding into a test-framework redesign.

## Hosted verification used the wrong lifecycle comparison

Hosted run 46934607870 at c7aef7e completes real Oracle/APEX/utPLSQL preparation and exact SQLcl version/pin checks, then fails native verify before packaging. The released Git tree omits the native-generated empty next folder, and comparing released source to the pre-source init branch incorrectly asks StageSourceDiff to find all released changes in next. Guard rejects its two native errors. Always cleanup removes private files/database; a test-object cleanup attempt also reports absent CALLER_MARKERS because tests never ran.

Correct comparison uses a local branch at immutable tag e24-native-0.1.0; restore only the native empty next directory that Git cannot retain. Application payload/source checks and release/changelog checks still execute; new unstaged source differences remain rejectable. A disconnected local probe then establishes ExportValidateFilters requires an active connection, so the complete native check remains connected after profile readiness. Do not waive that check or present the disconnected failure as passing. Gate test-object cleanup on actual test-step execution and allow only an absent known disposable helper table during partial cleanup. Fresh changed-candidate hosted execution is required.

## Native discovery and authenticity configuration refinements

The first prepared fixture layout omits the added page-process test from native discovery. Fifteen existing cases pass, but the unchanged verifier rejects the reduced approved inventory. A blank suite/hook annotation separator repairs discovery; sixteen cases execute in fresh local and hosted runs. The controlled no-op process then compiles/imports successfully yet fails the actual native assertion, authenticates and is rejected. Its correction passes through the same native signed PR gate. Original reports and signatures remain in hosted-red and hosted-green.

Native artifact attestation refuses the user-owned private plan. The authorized public nonsecret companion uses the same pinned native provider; the primary repository stays private. Local Sigstore initialization initially lacks normal cache access; an authorized same-command retry authenticates successfully and retains only the expected functional refusal. No signer replacement or skipped check is introduced.

The first final local capture re-export correctly refuses the uncommitted earlier capture. Committing that owned capture and repeating native export resolves it; all 23 corrected files match. Final audit strengthens retention from count/derived-value checks to a complete actual expected row-set comparison, then reruns the affected B3 gate. Every retained key and request/audit field matches.
