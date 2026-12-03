# Oracle source review — 2026-12-03

> Current disposition — 2026-12-03: Sprint E.26 and PBI-104 are Done by explicit Product Owner acceptance of the answer “request not supported by Oracle”. See the [closure decision](sprint_E.26_closure.md). The record below preserves the earlier criterion, findings and then-current unresolved status. Native failures and unverified functional capabilities remain unchanged; no Oracle documentation proof or delivery pass is invented.

[Requirements](requirements-evidence.md) distinguish mandatory R7 from this investigation. No source below establishes technical impossibility for independently staged mixed formats in one same-application SQLcl 26.3.2 release. These observations cannot complete PBI-104.

## Native PROJECT lifecycle

[Oracle SQLcl 26.3 PROJECT reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.3/sqcug/project.html) documents export, stage, verify, release, packaging and deployment. The stage command generates change records from source and supports custom SQL additions. Its documented options do not define a per-stage representation override or semantic merge of independent full application snapshots. A custom-SQL extension alone supplies no qualification of the requested mixed native APEX staging.

[Oracle SQLcl 26.3 introduction](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.3/sqcug/introduction.html) describes ordered installation and aggregation of branches into a release. This general lifecycle capability does not establish mixed representation composition or preservation of application intentions. The online command reference remains less detailed than the installed build help preserved in [native help](tests/native-inspect.log).

## APEXlang and selected-file import

[Oracle APEX 26.2 SQLcl guide](https://docs.oracle.com/en/database/oracle/apex/26.2/apxdc/using-sqlcl-apexlang.html) documents full import and selected-file import using `-files`, with compiler validation before import. Compiler validation checks definitions and references, not combined business intent, retained data or PROJECT release acceptance. Installed 26.3.2 help confirms selected-file support on APEX 26.2. The [26.2 new features](https://docs.oracle.com/en/database/oracle/apex/26.2/htmrn/new-features.html) state: “For production environments, always use a full application import.” This is a restriction on selected-file use, not an explicit impossibility statement about the exact PBI-104 scenario.

Native selected-file imports can support development, but invoking them via custom installation logic would take over the native APEX staging/controller responsibility and would not make the two existing independent PROJECT stages pass verification. No substitute was implemented. A common development database followed by a full export would converge both intentions into one representation before staging, expressly excluded by PBI-104.

## Source layout and versions

[Oracle SQLcl 26.2 APEXlang structure](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.2/sqcug/apexlang-project-structure-apexlang.html) describes SQL plus an alias subtree. That layout statement does not promise that two independently modified snapshots form a valid mixed release. The corresponding guessed 26.3 APEXlang chapter URLs were inaccessible through web retrieval, while the actual 26.3 PROJECT reference was accessible. Do not infer a 26.3 restriction from older directory examples.

[Oracle SQLcl changelog](https://www.oracle.com/tools/sqlcl/sqlcl-changelog.html) identifies 26.3.2 as current with security fixes, and APEXlang PROJECT support starting in 26.2. The current build is already pinned and available. No newer documented fix was found. An older build cannot be silently selected against project release 26.3.2.0; a version change requires reviewed metadata/pins and fresh native preservation qualification under NFR-5.

[Oracle APEX source upgrade guide](https://docs.oracle.com/en/database/oracle/apex/26.2/apxdc/upgrading-apexlang-source-with-new-apex-release.html) warns that importing the same ID overwrites server application changes. It supports the risk model for independent snapshots but makes no exact mixed PROJECT impossibility claim.

## Secondary lead and retrieval limits

A community article linked to an [Oracle forum discussion](https://forums.oracle.com/ords/apexds/post/bug-sqlcl-26-2-2-project-export-apexlang-structure-is-incon-9777) about intended project modes. The forum was inaccessible to the web reader and a direct HTTP/2 request failed with an INTERNAL_ERROR. An HTTP/1.1 bounded retry is separately recorded in the chat tool timeline. No secondhand quotation is accepted as Oracle documentation or as proof of this exact build/scenario. Native logs and current published manuals retain primary-evidence authority.

The bounded HTTP/1.1 retry also timed out with zero bytes, including the required outside-sandbox retry. This is an access limitation for the forum lead, not evidence of its contents or acceptance of technical impossibility.

## Continuation: installed Oracle setting descriptions

Read the non-class projectDefaultSettings.json, configuration README and verify README resources shipped in the pinned Oracle dbtools-project.jar. [Resource hashes and exact selected public descriptions](tests/bundled-setting-descriptions.json) preserve provenance. apex.apexlang selects the source of truth for export/stage/deploy/verify. stage.generatedFormat selects SQL or Liquibase changelog output. stage.softObjectIsolation selects placement of soft objects, not a per-APEX representation switch. No class decompilation or implementation substitution was performed. These resources contain no explicit exact-scenario impossibility statement and do not satisfy R7. The newly tried SQL output-mode native executions and their recoveries are in the [test record](sprint_E.26_tests.md#additional-native-sql-output-mode-experiment).
