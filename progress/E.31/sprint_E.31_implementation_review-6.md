# E.31 quality-fix construction review, round 6

**Round:** E.31 Phase 3 re-entry, round 6, independent recheck  
**Revision:** Checkpoint `21ff5048b6415b05b79d6e622e769d23fcb1833a` plus the current working source and tests  
**Reviewer:** Independent Codex, gpt-6.2-astra high, read-only  
**Scope:** Private diagnostic handling, checkpoint-cache migration and account availability  
**Inputs:** [Round 6 prompt](sprint_E.31_implementation_review-6-prompt.md), [round 5 findings](sprint_E.31_implementation_review-5.md), [engineering response](sprint_E.31_implementation_review-5-response.md), [adapter](../../scripts/apex-lab.py), [focused tests](../../tests/apex_lab.py), [live fixture](../../tests/apex_lab_live.py).

**Phase 3 re-entry is ready to exit.** All three round 5 findings are verified in the working source. No new construction findings.

| Finding | Status | Independent recheck |
|---|---|---|
| R5-H1 | Verified in working source | `private_run` classifies native return status, error codes and exact expected lines before filtering output. I repeated the escaped-apostrophe, overlapping-password, success-marker and error-prefix cases with synthetic native responses. Errors retained their diagnostic code and omitted the echoed text. A separate exact private query result produced only its confirmation marker. [Diagnostic handling](../../scripts/apex-lab.py#L353) |
| R5-H2 | Verified in working source | I passed a mixed active and historical four-field fixture through the reader in memory. Migration preserved the original values and initialized the independent SYS and REST fields. The historical stack retained its unprovisioned LAB_USER placeholder outside the available accounts. CLI dispatch persists migration atomically while holding the cache lock and tells the operator to verify sibling accounts after any earlier rotation. [Migration](../../scripts/apex-lab.py#L107) · [Locked persistence](../../scripts/apex-lab.py#L469) |
| R5-M1 | Verified in working source | Direct initialization omits LAB_USER. Retrieval and update check account availability before accessing a value. The Foundation wrapper still requests the workspace, provisions its ordinary user and verifies the account privately. The live fixture now requires direct gamma initialization to refuse both LAB_USER retrieval and the Foundation workspace check. [Account creation](../../scripts/apex-lab.py#L536) · [Live assertions](../../tests/apex_lab_live.py#L151) |

**Verification limits.** I inspected the revised source and ran in-memory synthetic checks. I did not read private credentials, operate the native engine, execute formal gates or verify browser rendering. The complete affected native replay and outstanding browser checks remain pending.
