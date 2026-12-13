## E.31 Phase 4 independent quality recheck, round 2

**Disposition. Native quality execution may exit.** Both round 1 findings are resolved. No new phase-exit findings. The corrected candidate passed all three unit groups and both integration groups. The full integration run completed in 1,592.25 seconds with exit code zero. [A2 log](test_run_A2_unit_20261212_230815.log), [A3 log](test_run_A3_integration_20261212_230956.log), [exit receipt](tests/A3-03960549.json).

**Revision** `039605493c3614f089c338c2602a81589952825f`  
**Reviewer** Independent Codex, gpt-6.2-astra high, read-only  
**Scope** Recheck of R1-H1 and R1-M1 against immutable source, native qualification evidence, and current quality records.  
**Inputs** [Round 2 prompt](sprint_E.31_quality_review-2-prompt.md), [round 1 response](sprint_E.31_quality_review-1-response.md), [construction recheck](sprint_E.31_implementation_review-7.md), [qualification manifest](tests/qualification-03960549.json).

| Finding | Severity | Independent disposition |
|---|---|---|
| R1-H1 | High | Resolved. Native authentication, independent listener rotation, wrong-runtime-cache refusal, and recovery passed. |
| R1-M1 | Medium | Resolved. Current evidence identifies the corrected run and preserves the earlier pass under its own revision. |

**R1-H1.** The verifier connects through the selected database port and requires the exact `ORDS_PUBLIC_USER` identity. During preservation, A3 changed only the listener’s server password, observed `ORA-01017`, corrected the listener cache, and verified that the unchanged runtime credential still authenticated. It then deliberately changed only the runtime cache entry. Verification rejected it with `ORA-01017` and succeeded after restoration. The fixture also checked mode `0600`. This directly exercises the account omitted by the earlier pass. [Private verifier](../../scripts/apex-lab.py#L413), [native fixture](../../tests/apex_lab_live.py#L149), [listener and runtime results](test_run_A3_integration_20261212_230956.log#L667).

**R1-M1.** I independently matched all 16 recorded SHA-256 digests to both the immutable Git objects and the corresponding working files. The test record, checklist, and remaining-work record identify the corrected candidate and its completed gates. The earlier `e4037de7` pass retains its own identity and receipt. The test record’s command section still describes fresh gates as a requirement in the present tense. Its opening outcome and linked receipts establish that the requirement was met. [Current test record](sprint_E.31_tests.md#current-outcome), [checklist](sprint_E.31_requirements_evidence.md), [remaining work](remaining-requirements.md), [prior qualification](tests/qualification-e4037de7.json).

**Native sequence.** All five phase receipts identify a full run and record an unchanged original-workspace fingerprint. The fixture verified separate connections and SQL sentinels, selected beta removal, default replacement of two populated stacks, and standalone removal of the final two populated stacks. The unrelated workload retained its marker through the final removal, after which the fixture removed its container and volume. [Complete A3 results](test_run_A3_integration_20261212_230956.log#L1642).

**Verification limits.** This recheck used source and sanitized records. I did not read credentials, operate the engine, or conduct a browser session. IT-2 checked 1,536 local links and anchors. Separate handover records document the isolated Chrome viewport capture and initial gallery rendering. Authenticated browser interaction, remaining rendered gallery/archive navigation, affected-edition publication and live verification, and sprint closure remain outside this quality exit. [Handover status](remaining-requirements.md#application-and-local-html-browser-inspection).
