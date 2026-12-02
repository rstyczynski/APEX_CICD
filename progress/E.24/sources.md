# E.24 source ledger

Read 2026-12-02. [BACKLOG](../../BACKLOG.md#pbi-097-qualify-apexlang-sources-in-the-existing-native-project-pipeline) and [PLAN](../../PLAN.md#sprint-e24---qualify-native-apexlang-processing-and-test-evidence) own acceptance and assignment. [E.23 report](../../docs/apexlang-investigation.md) is historical research requiring fresh runtime qualification. [Native test record](sprint_E.24_tests.md) owns observations. Download integrity proves input identity, not behavior.

## Oracle primary sources

[SQLcl 26.2 release notes](https://www.oracle.com/tools/sqlcl/sqlcl-relnotes-26.2.html), New Features, states native PROJECT APEXlang application support. Its Bugs Fixed and Java sections identify related import-offset and runtime boundaries. Native help from exact builds takes precedence over assumptions based on another version.

[SQLcl changelog](https://www.oracle.com/tools/sqlcl/sqlcl-changelog.html), 26.3.2 and 26.3.1 sections, documents security and APEXlang/export-layout fixes. [SQLcl downloads](https://www.oracle.com/database/sqldeveloper/technologies/sqlcl/download/) identifies 26.3.2.330.1443, date 2026-12-01, MD5 50274088a513933843310435a452bea2 and SHA1 15cfe66b48c58339f0d68d72112b2df84094973c. Actual downloaded bytes agree; computed SHA256 is retained in toolchain-candidate.json. No generic latest URL is used for automation.

[APEX downloads](https://www.oracle.com/tools/downloads/apex-downloads/) identifies the re-released 26.2 all-language archive, 2026-10-09, with SHA256 50e27e5451435aa79205acbcd22ee44353d36d96768634695eb01b93fa02d782. Downloaded bytes agree. The page lists patch bundle version 26.2.2 through My Oracle Support; base 26.2 is the accessible candidate, not an assertion that the patch is installed. [Installation guide](https://docs.oracle.com/en/database/oracle/apex/26.2/htmig/index.html) is the vendor reference. Installation uses the archive's native apexins.sql in an isolated PDB, never a custom installer.

[PROJECT 26.3 reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/26.3/sqcug/project.html) assigns native lifecycle responsibilities. Exact `apex.apexlang` property is established by actual native-generated metadata and native config set, not inferred from that generic documentation. Selected-build native help and debug logs preserve differences from the older reference.

## Existing executable baseline

The E.22 apxTest CLI, lib/core.cjs, lib/oracle.cjs, lib/prepared.cjs, policy/apxtest.json and actual current test files are inspected under sprint-work/E.22 and .local-apex/e22-repo. They implement fixture production execution and an older prepared-native adapter, not the broader Proposed PBI-093–095 work. The exact code observations are explained in setup and implementation. E.22's recorded passes remain historical.
