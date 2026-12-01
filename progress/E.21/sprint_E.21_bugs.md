# E.21 defects and corrections

## BUG-1 — Fixture privileges

PBI-089, high, fixed. Real isolated installation failed ORA-01031 on identity-column fixture creation. Added CREATE SEQUENCE to owned disposable users; subsequent 14-test native runs passed. Earlier generated schemas were removed by the cleanup path.

## BUG-2 — Native annotation grouping

PBI-089, high, fixed. Initial native inventory found five E5 tests and no E6 suite because package annotations were contiguous with procedure annotations. Added the required separation. Native discovery then reported six E5/eight E6 tests. The verifier's approved inventory floor would refuse the earlier incomplete inventory.

## BUG-3 — APEX cleanup identity

PBI-089, high, fixed for current execution. SYS session deletion raised ORA-06598. Cleanup now authenticates as the isolated fixture user for public APEX session deletion, then removes only its workspace mapping/schema. Valid local matrix reports record successful cleanup. An earlier diagnostic's residual fixture must be reconciled before final handover; no cleanup success is retroactively claimed for it.

## BUG-4 — XML dependency pin

PBI-089, high, fixed. npm audit identified known defects in the initial fast-xml-parser pin. Updated to 5.12.1, with zero npm-audit vulnerabilities reported. DTD/entity declarations are also refused. No vulnerable-pin completion is claimed.
