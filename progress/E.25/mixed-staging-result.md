# Native same-application mixed staging result

## Interpretation correction — 2026-12-03

**This experiment failed combined verification and did not deliver the requested mixed release.** Passing the experiment's evidence checks and closing PBI-099/PBI-100 under their original limitation alternatives does not qualify combined delivery. The evidence below shows failure of the tested composition on SQLcl 26.3.2.330.1443, not technical impossibility across regular Oracle paths. No explicit Oracle documentation claim establishing that impossibility is supplied here. The proposed alternatives below were not qualified or selected as replacements.

The [corrected E.25 completion report](sprint_E.25_completion_report.md#reporting-correction--2026-12-03) owns the reporting correction. [PBI-104](../../BACKLOG.md#pbi-104-resolve-combined-classicapexlang-delivery-for-the-same-app) now requires successful combined deployment and safe repeat preserving both changes and data, or explicit applicable Oracle documentation substantiating impossibility with reproducible evidence. Only regular Oracle-documented paths are allowed; no bypasses, generated-payload patches or custom delivery substitutes. The following experiment and its raw evidence remain historical, without a fresh execution claim.

## Historical E.25 experiment result

The exact SQLcl 26.3.2.330.1443 build stages and verifies each representation independently but refuses their combined distribution under either global apex.apexlang mode. PBI-099 and PBI-100 therefore take their expressly permitted evidenced-limitation outcome. Coexistence and cross-format conflict protection remain unqualified. No mixed release/archive was accepted or deployed. [Checklist](requirements-evidence.md), [native receipt](tests/mixed-native-limitation.json) and [frozen Git bundle](tests/mixed-native-history.bundle) retain reproducible source identities.

## Experiment and observed boundary

The owned E25PDB clone contains the same logical application 812103 in E24_TARGET_APP/E24_TARGET. Original E24PDB remains untouched. Native PROJECT creates/exported baseline 50dc0f5. A developer signs into real App Builder, edits page 1 title to E25 Hello classic contribution and saves it; [captures](screenshots/index.html) and native classic export preserve that interaction. hello-classic b714a54 uses apex.apexlang=false, retains native classic f812103.sql and generated INSTALL_812103. Native [stage/verify](tests/mixed-classic-stage-verify.log) reports zero errors.

world-apexlang cb2575f starts from the same baseline, renames the separately scoped World LOV to WORLD_ENTRIES.E25_WORLD in APEXlang, and passes native compiler validation and [stage/verify](tests/mixed-apexlang-stage-verify.log), zero errors. It retains generated INSTALL_e24-qualify and the complete native APX/MMD/assets payload. These are independently attributable native stages in the same repository/session, not conversion of both contributions into a common format or two different applications.

Ordinary Git merge conflicts only in the generated apex.changelog.xml include index. The reviewer preserves both independently generated include lines verbatim, resolving their add/add conflict, and changes no generated install implementation. Each complete snapshot still has the other's baseline definition: the APX page title lacks the classic Hello edit, and the classic SQL lacks the World rename. This is direct source evidence of stale independent application states, not a claim that an actual target overwrite occurred.

With classic mode, native [combined verify](tests/mixed-combined-classic-mode-verify.log) reports one error, ApexChangelogFilesValid: Apex file missing: e24-qualify.sql. With APEXlang mode, native [combined verify](tests/mixed-combined-apexlang-mode-verify.log) reports one error, Apex file missing: f812103/. The native global mode interprets all application payloads in the selected representation. [Native restaging](tests/mixed-native-restage-verify.log) does not remove that failure. No fake file, format conversion or custom changeset is added to satisfy the check.

An additional overlapping page-title edit passes compiler validation, while [native verification](tests/mixed-overlap-verify.log) adds an APEXlang source/staged payload-hash error. That establishes native same-format stale payload detection only. It does not establish semantic cross-format conflict protection, a corrected mixed deployment, or preservation of both intentions after two installs. Existing ownership/current-candidate review requirements are retained; this isolated unaccepted native composition diagnostic grants no operational merge/release status and introduces no replacement reservation system.

## Historical alternatives proposed for Product Owner decision

Retain one agreed representation per accepted release, integrate both intentions into that source and freshly validate the assembled application through native PROJECT. This is a candidate mixed-authoring alternative requiring verification against Oracle documentation, not the requested separate mixed staging result, and has not been implemented as a substitute. It cannot satisfy PBI-104's independently staged mixed-format requirement.

Alternatively keep classic and APEXlang delivery experiments separate until Oracle supports and documents per-application/per-stage representation composition and preservation under the exact qualified build. Seek vendor clarification/fix with the retained reproducer. Two applications or separate releases would change the accepted same-application/one-release goal and need Product Owner scope selection. A custom stage/deployment framework would replace native PROJECT and remains outside authorization under architecture policy.

The limitation closes the allowed experimental question only. Real APEXlang story replay and historical comparison remain separate mandatory acceptance outcomes. No production adoption, protection waiver or new backlog assignment follows.
