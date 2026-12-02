# E.24 verification record

## Current execution state

Feasibility and environment preparation are in progress. No A/B quality gate has been passed or waived. [Design](sprint_E.24_design.md) owns intended checks; [checklist](requirements-evidence.md) tracks mandatory acceptance. Setup uses disposable E24PDB in the existing Oracle container, with an unused generated administrative password discarded and account locked; no credentials enter scratch or evidence. Retained FREEPDB1 and its APEX 24.2 have not been upgraded.

## Observations

Prepared database inventory reports APEX 24.2.0. Installed SQLcl clients report exact builds 25.4.1.022.0618 and 26.3.0.260.1620. Fresh SQLcl 26.3.2.330.1443 publisher MD5/SHA1 agree with the downloaded archive; its computed SHA256 is retained in toolchain-candidate.json. APEX 26.2 archive agrees with Oracle's published SHA256. These prove integrity/availability only, not qualification.

Native PROJECT init creates sqlcl.version 26.3.2.0 and apex.apexlang false by default. Native `project config set -name apex.apexlang -value true` reports success and changes that property to true. Thus the exact enabling property is observed rather than invented. `project config -list`, both whole and filtered, reports a table-rendering error in this unattended invocation. The helper treats that diagnostic as nonzero despite native process success. Inspecting generated metadata supplies the value; this is not yet a claim that export/stage work. Old 26.3.0 has no standalone apexlang help topic; its apex export supports APEXLANG. Use actual selected-build help rather than assume E.23's versioned reference applies verbatim.

## Artifacts

[Prepared inventory](tests/prepared-database-inventory.log), [older native help](tests/native-help-26.3.log), [selected-build help](tests/native-help-26.3.2.log), [native init](tests/native-project-init.log), [native APEXlang config](tests/native-project-apexlang-config.log), [PDB initialization](tests/isolated-pdb-create.log), [APEX installation](tests/isolated-apex-install.log) and [candidate tool pins](toolchain-candidate.json).

## Native preparation and baseline results

APEX retry install exits zero, registry APEX 26.2.0 VALID and zero invalid APEX objects. utPLSQL pinned at commit 072dfbc1d0ed37f8da9c0ff87823906483ea3887 installs with E24_DATA and reports v3.1.14.4197-develop. Temporary ORDS installer is dropped and framework account locked. Isolated ORDS 25.3.0.r2671248 serves port 8184. Earlier ORDS/utPLSQL prerequisite errors and repairs remain in the bug record. New credentials use ephemeral private native profiles and managed native ORDS wallet, never checkout scratch.

Native export captures one app, three package specs, three bodies, four tables and a foreign-key definition. .apx/MMD/native assets are actual output. Native apex validate succeeds. All five exported and staged icon byte hashes agree with database BLOB SHA256. Native stage/verify on e24-qualification reports Errors 0, Warnings 0, Info 17. Native release 0.1.0 is frozen at 071fe7c859a8f96d97536da76c8024222637ebe0, tag e24-native-0.1.0. All 43 ZIP member bytes match that Git state's dist paths. The artifact has staged .apx and target-time native import, not precompiled classic SQL. Archive provenance is retained in native-artifact-provenance.json.

The original slash-branch native verify is a FAIL (one error), despite process zero. A narrow branch-choice recovery yields native zero errors without editing generated changelogs. The first target deployment is a deliberate conflict FAIL: native APEX refuses application 812103 in another workspace, while Liquibase erroneously records EXECUTED and reports success. Output rejection prevents acceptance. Target-state observation and disposable reset are retained, never claimed as successful failed-release recovery. The author app is subsequently removed through documented APEX_APPLICATION_INSTALL in its own workspace, preserving its original business row; source and baseline evidence are frozen. Fresh target deployment is now underway.

Actual baseline Chrome sign-in, request input, success and duplicate refusal are captured in the gallery. Independent SQL assertions establish exactly one complete request/audit pair. Browser connector unavailable was resolved by native Chrome access. Terminal access remains unavailable by tool policy; logs preserve native CLI actions.

## Native mutation, restoration and real runtime observations

Add/edit import and native capture preserve the 1,045-byte binary asset with SHA256 a955720d90f770126e21020bec326beffd85d5b891941be41ff7858786d38b29, added page 10, page title edit and shared APP_NAME substitution. Initial capture refused dirty source; committing the authored input and retrying succeeds. Native canonical defaults are exposed in the retained diff. A repeat export is clean. Rename capture starts from the clean pre-rename source while Oracle already contains the renamed page: the old path is deleted and new path added. Full native ZIP import deleting page 10 and the binary file followed by capture removes both paths and their declaration. See native-fidelity-* logs/diffs and fidelity-capture-history.bundle, verified with git bundle verify. ZIP import changed a deployment-context field; no claim that every import form preserves checksumSalt is made.

Restoring the original native application with its frozen deployment context succeeds. Native re-export has a clean Git status and all 23 application files exactly match the frozen source, with no normalization (tests/native-restored-baseline.json). Independent SQL finds page 10 and fidelity-probe.bin absent. Tests/native-browser-database-check.log proves the mapped app/workspace/schema/alias, zero invalid production packages and all fields of twenty retained pairs still intact.

Actual authenticated HTTP form posts reach the reconstructed app, submit a successful PL greeting, reject the duplicate with ORA-20403 and reject DE with ORA-20402. The HTTP receipt retains no HTML, session or CSRF tokens. Native SQL separately proves exactly one Hello APEXlang round trip request/audit pair and zero denied rows. Native Chrome access later recovered; the same journey with distinct UI request key is visibly exercised and captured in screenshots 06–12. Native SQL proves exactly one Hello APEXlang reconstructed UI pair, no duplicate and zero denied rows. These prove actual runtime behavior; compiler validation is separately recorded and supplies no behavioral pass.

The offline gallery opens directly through file: in native Chrome. Next changes baseline capture 1 to 2; Previous returns to 1; thumbnail 9 selects reconstructed success; full-resolution opens 09-target-success.png. Actual AX states and returned screenshot verify navigation/rendering. All local links receive a separate structural check before handover. Direct Terminal UI access remains denied; CLI evidence is exact logs, without recreated terminal images.

## Hosted native attempt 2 and current-controller retry

Run 46937693953 at 48e1bab4d17cfbf75320a83ed61e1f4010ae4ecc passes on a fresh hosted Oracle/APEX installation: exact tools, native verify/package/deploy, fifteen actual native behavioral tests, test-object cleanup, twenty retained pairs and identical-archive repeat. Downloaded evidence is in tests/hosted-native-46937693953/. This fixes the retained attempt-1 released-state verification and absent fixture cleanup failures. The output guard/controller changed subsequently; run 46941173445 at a81d0d8d5f3555698871005a0448c06c42d8eb90 is required for that candidate and is currently pending. Neither run implements PBI-101's CLI/authenticated PR verifier acceptance.

## Focused shared-verifier regression

`node --test sprint-work/E.22/test/core.test.cjs sprint-work/E.22/test/definitions.test.cjs` passes 40/40 contracts in 56.3 seconds on the unchanged E.22 implementation. These synthetic verifier/definition contracts protect existing stale-input, trust, path/mode, native-definition and CLI/action consistency boundaries. Mocked-provider cases do not prove authenticated GitHub or new APEXlang behavior. Actual command/results are retained in the timestamped chat tool timeline; this is focused regression, not a full sprint gate.

## Current hosted source and artifact qualification

Run 46941173445 completes successfully at actual controller a81d0d8d5f3555698871005a0448c06c42d8eb90 on 2026-12-02T18:43:08Z. Downloaded exact artifacts in tests/hosted-native-46941173445/ contain fifteen real Oracle cases with zero failures/errors/disabled, successful native repeat, exact target identity, all fields of twenty retained pairs and explicit private-profile/database removal. All 43 ZIP files equal Git dist at the run head. Both successful runs' complete member/hash comparisons are in tests/hosted-artifact-provenance.json. The raw final run/job APIs report global completed/success but retain inconsistent pending/in_progress individual step fields; those original responses are preserved rather than rewritten. Downloaded stage logs, full run log and artifact receipts corroborate the executed stages; no uncompleted per-step API field is fabricated as success.

All six Bash blocks from the current walkthrough execute successfully in tests/walkthrough-rehearsal.log. Actual native Chrome gallery render/navigation and application actions are separately observed. All 1,044 then-current local navigation/asset/evidence links resolve; later archive refresh requires renewed link validation. All 33 slides are rendered and visually inspected at 1280 × 720, with four image slides enlarged/rechecked; deck-validation-4.json passes structural/layout/import checks. None of these checkpoint results supplies PBI-101's unimplemented acceptance.
