# E.31 construction re-entry review, round 7

**Round:** E.31 Phase 3 re-entry, round 7, independent review  
**Revision:** `e4037de7bda69e289300291a3f959e01fee013eb` plus the current ORDS runtime-account correction  
**Reviewer:** Independent Codex, gpt-6.2-astra high, read-only  
**Scope:** Quality R1-H1 and requirement R8, including native installer inputs, cache migration, private account verification and recovery-test design  
**Inputs:** [Round 7 prompt](sprint_E.31_implementation_review-7-prompt.md), [quality finding](sprint_E.31_quality_review-1.md), [engineering response](sprint_E.31_quality_review-1-response.md), [pinned ORDS install help](tests/ords-native-install-help.log#L128).

**Construction re-entry is ready to exit.** The working correction addresses the omitted `ORDS_PUBLIC_USER` account. No new construction findings.

| Finding | Construction status | Quality status |
|---|---|---|
| Quality R1-H1, ORDS runtime-account credential | Verified in working source and synthetic checks | Open pending fresh A2 and complete native A3 on the corrected candidate |

The pinned ORDS help identifies `ORDS_PUBLIC_USER` as the account supplied through `--proxy-user`. The installer now passes `SYS_PASSWORD` and `ORDS_PUBLIC_USER_PASSWORD` to their corresponding native inputs. APEX configuration independently supplies the listener and REST-public-user fields. New stacks retain the initial shared value in separate account fields. Verification connects as `ORDS_PUBLIC_USER` through the selected published database port and requires the exact account identity returned by `select user from dual`. I independently checked exact-identity success, wrong-identity refusal and native-error classification using synthetic responses. [ORDS installer](../../scripts/apex-ords-install.sh#L13) · [APEX configuration](../../scripts/apex-configure.sh#L12) · [Private verifier](../../scripts/apex-lab.py#L413)

Ten in-memory migration cases covered active and historical four-, five- and six-field records. Each retained its account availability and active state. Updating the listener afterward preserved the independent runtime entry. Migration records uncertainty when a previous listener rotation might have broken the original shared-value assumption. [Cache migration](../../scripts/apex-lab.py#L123)

The revised native fixture changes only the listener’s server password, corrects its cache entry, and verifies that the retained runtime value authenticates. It then changes only the runtime cache entry, requires `ORA-01017`, restores the entry and requires successful verification. This tests the distinction that the previous A3 omitted. [Native recovery fixture](../../tests/apex_lab_live.py#L149)

**Verification limits.** I inspected source and sanitized evidence and ran synthetic checks. I did not read private credentials or operate the live engine. The previous A3 pass applies to its recorded revision. R8 and quality R1-H1 still require the corrected candidate’s native qualification.
