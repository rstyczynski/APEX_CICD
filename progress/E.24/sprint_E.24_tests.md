# E.24 verification record

## Current execution state

Feasibility and environment preparation are in progress. No A/B quality gate has been passed or waived. [Design](sprint_E.24_design.md) owns intended checks; [checklist](requirements-evidence.md) tracks mandatory acceptance. Setup uses disposable E24PDB in the existing Oracle container, with an unused generated administrative password discarded and account locked; no credentials enter scratch or evidence. Retained FREEPDB1 and its APEX 24.2 have not been upgraded.

## Observations

Prepared database inventory reports APEX 24.2.0. Installed SQLcl clients report exact builds 25.4.1.022.0618 and 26.3.0.260.1620. Fresh SQLcl 26.3.2.330.1443 publisher MD5/SHA1 agree with the downloaded archive; its computed SHA256 is retained in toolchain-candidate.json. APEX 26.2 archive agrees with Oracle's published SHA256. These prove integrity/availability only, not qualification.

Native PROJECT init creates sqlcl.version 26.3.2.0 and apex.apexlang false by default. Native `project config set -name apex.apexlang -value true` reports success and changes that property to true. Thus the exact enabling property is observed rather than invented. `project config -list`, both whole and filtered, reports a table-rendering error in this unattended invocation. The helper treats that diagnostic as nonzero despite native process success. Inspecting generated metadata supplies the value; this is not yet a claim that export/stage work. Old 26.3.0 has no standalone apexlang help topic; its apex export supports APEXLANG. Use actual selected-build help rather than assume E.23's versioned reference applies verbatim.

## Artifacts

[Prepared inventory](tests/prepared-database-inventory.log), [older native help](tests/native-help-26.3.log), [selected-build help](tests/native-help-26.3.2.log), [native init](tests/native-project-init.log), [native APEXlang config](tests/native-project-apexlang-config.log), [PDB initialization](tests/isolated-pdb-create.log), [APEX installation](tests/isolated-apex-install.log) and [candidate tool pins](toolchain-candidate.json).
