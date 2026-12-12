# E.31 defects folded into PBI-136

No post-closure root defect is registered: E.31 is active and these corrections remain within its assigned lifecycle/cache scope. Finding IDs stay authoritative in the original review records.

Construction rounds [1](sprint_E.31_implementation_review-1.md)–[4](sprint_E.31_implementation_review-4.md) identified and rechecked external-target dispatch, protected historical rebuild behavior, ownership/consumer boundaries, legacy topology, stable locking, interrupted-cleanup identity checks, native secret discovery and cache state/schema issues. The corresponding engineering responses record each correction. Round 4 found no remaining construction exit findings.

The initial native APEX 24.1 candidate failed with a missing SYS.RESOLVE_SYNONYM grant and INVALID registry. The adapter stopped rather than applying an undocumented grant. Selected failed-stack cleanup passed, and the catalog now offers the native 26.1/ORDS 26.1.1 replacement. This is a rejected implementation candidate, not an accepted version requirement removed from scope. [Exact assessment](tests/apex-24.1-compatibility-failure.md)

The first formal A3 failed in a test fixture: a common SYSTEM password change from FREEPDB1 returned ORA-65066. The corrected native fixture uses CDB$ROOT with CONTAINER=ALL. A second failure was a missing chat/export-method.md link. Both failures are retained in the [original gate log](test_run_A3_integration_20261212_120802.log); focused native recovery and the full repeated gate are tracked in the [test record](sprint_E.31_tests.md).

Round [5](sprint_E.31_implementation_review-5.md) found R5-H1 (unsafe diagnostic substitution), R5-H2 (checkpoint cache schema incompatibility), and R5-M1 (unprovisioned LAB_USER default). Round [6](sprint_E.31_implementation_review-6.md) independently verified all fixes with no new findings. Native account rotations with special characters and safe-only verification passed; the fresh formal replay remains the acceptance authority.

Presentation export first refused to overwrite its existing finalization receipt (EEXIST). The builder now uses unique timestamped receipts, retains the old result, and copies the current validated receipt to sprint evidence. All 21 exported slides were inspected; a rasterizer marker omission on the adjacent-proposals slide was fixed by rewording item starts, then re-exported and re-inspected. The other 20 PNG hashes were unchanged. [Inspection receipt](tests/slide-inspection.json)

The browser access host failure is an external environment limitation, not evidence that APEX failed. See the [unfinished requirement audit](remaining-requirements.md) for exact attempts, supported alternatives and required access recovery. No mock UI or fabricated screenshot is used.
