# E.31 construction review, round 4

**Round:** E.31 Phase 3, round 4, independent recheck  
**Revision:** `ec5356ae909bbbd2c6c95e6c6856e53ab4a4fe4b` plus the current working source, tests and documentation  
**Reviewer:** Independent Codex, gpt-6.2-astra high, read-only  
**Scope:** Remaining construction findings and readiness for formal quality gates  
**Inputs:** [Round 4 prompt](sprint_E.31_implementation_review-4-prompt.md), [round 3 findings](sprint_E.31_implementation_review-3.md), [engineering response](sprint_E.31_implementation_review-3-response.md), [lifecycle adapter](../../scripts/apex-lab.py), [focused tests](../../tests/apex_lab.py), [implementation record](sprint_E.31_implementation.md).

**Phase 3 is ready to exit.** All construction findings are verified against the working revision. No new construction findings.

| Finding | Status | Independent recheck |
|---|---|---|
| R3-H1 | Verified in working source | With conflicting inherited database and ORDS image settings, I passed each catalog selection through the adapter environment and sourced the native shell defaults. Both resulting digest pairs matched those selected for preflight. |
| R1-M2 | Verified in working source | Recovery directly inspects every original receipt name before label-filtered discovery. I changed only a volume's ownership labels in the interrupted-cleanup fixture. The planner detected the identity change and issued zero mutations. The command-path test also covers receipt persistence through a cache-write failure and an incompatible retry. |
| R3-M1 | Verified in test source | The tools-only test starts with an empty temporary checkout. Its synthetic download and extraction commands create the archive and client fixtures there. The test checks those outputs, and unexpected Podman or lifecycle delegation fails the test. |
| R1-H1, R1-H2, R2-M1 | Previously verified | External-target checks, tools-only dispatch, local install refusal and rebuild retirement remain consistent with the earlier corrections. |
| R1-H3, R1-H4, R1-M1, R1-M3, R1-M4, R1-M5 | Previously verified | The reviewed changes preserve initial ownership checks, lifecycle locking, private directory creation, live-test coverage, preservation behavior and cache bookkeeping. |

The implementation record now identifies APEX 24.1 as a failed, superseded candidate. **APEX 26.1 with ORDS 26.1.1 remains pending native qualification.** The formal lifecycle gate must demonstrate the installed versions, working credentials, ORDS/APEX access, preservation and cleanup outcomes.

**Verification limits.** I independently ran the synthetic image-boundary and changed-label recovery checks and inspected the isolated wrapper test. I did not read private credentials, operate the native engine, execute the formal gates or verify the gallery, deck or publication.
