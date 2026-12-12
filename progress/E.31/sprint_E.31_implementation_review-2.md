# E.31 construction review, round 2

**Round:** E.31 Phase 3, round 2, independent recheck  
**Revision:** `ec5356ae909bbbd2c6c95e6c6856e53ab4a4fe4b` plus the revised working implementation, tests, design and instructions  
**Reviewer:** Independent Codex, gpt-6.2-astra high, read-only  
**Scope:** Prior findings and readiness for formal quality gates  
**Inputs:** [Round 2 prompt](sprint_E.31_implementation_review-2-prompt.md), [round 1 findings](sprint_E.31_implementation_review-1.md), [engineering response](sprint_E.31_implementation_review-1-response.md), [design](sprint_E.31_design.md), revised adapter, wrapper, tests, prerequisites and manual.

**Phase 3 remains open.** Three corrections are needed before the formal gates. A clean default initialization can reject a directory it just created. A selective retry can discard another cleanup's recovery evidence and deactivate a surviving stack. The existing-database instructions also invoke a tools command the revised wrapper rejects.

| Finding | Construction status | Recheck |
|---|---|---|
| R1-H1 | Verified in working source | With an external target selected, `--check` reaches its checker and local `--install` refuses before delegation. The separate `--tools` regression is R2-M1. |
| R1-H2 | Verified in working source | The documented retirement of `--rebuild` removes the dangerous initializer dispatch and the protected-file write. The ordinary route reports migration guidance and exits. |
| R1-H3 | Verified in working source | Legacy adoption rejects the foreign non-container label and additional bind mount from round 1. The focused tests retain a positive canonical-layout case. |
| R1-H4 | Verified in working source | The engine/lab lock is independent of the selected cache filename and covers inventory through mutation. The focused test exercises contention across processes. |
| R1-M1 | Open | Python, engine bootstrap, workspace verification and readiness-marker corrections are in place. First-use directory creation can still prevent the documented default route from reaching installation. |
| R1-M2 | Open | Same-selection recovery checks surviving native identities. A different selective retry can erase the pending receipt while original resources remain. |
| R1-M3 | Verified in test source | The live sequence now includes consumer refusal, identity and sentinel checks, diagnostic-specific failures, rotation redaction, and standalone `--all` against two populated stacks. Formal execution is pending. |
| R1-M4 | Verified in working source | Inventory and preservation omit deletion-only consumer checks. Removal still checks untargeted consumers. |
| R1-M5 | Open | Complete record fields and normal successful deactivation are implemented. The R1-M2 retry can still deactivate a surviving stack. The receipt is also cleared before the cache write succeeds. |
| R2-M1 | Open, medium | The documented existing-database route cannot run its tools-only prerequisite with its target variable set. |

**R1-M1 — Fresh default cache parent.** `scripts/apex-lab.py:87–90,250,419–420` takes the lifecycle lock before the credential-cache lock. The first lock creates `~/.config/apex-cicd/lifecycle` with `mkdir(parents=True, mode=0o700)`. Python applies that mode to the final directory. With a normal `022` umask, the newly created intermediate `~/.config/apex-cicd` can therefore be `0755`. The default password cache immediately rejects that directory because it requires `0700`. The Foundation wrapper's private umask avoids this on its own first call, but direct initialization and the recommended first `list` run outside that wrapper. Create the shared private parent at `0700` before creating its children. Continue to refuse an unsafe pre-existing directory. Check both direct default init and `list` followed by wrapper init using a fresh synthetic home and umask `022`.

**R1-M2 / R1-M5 — Receipt selection and completion.** `scripts/apex-lab.py:208–213,262–268,443–451` checks whether discovered selected objects are in the receipt. An empty selection passes. I reproduced an interrupted default legacy cleanup after ORDS removal, then selected an unrelated stack. The retry selected zero objects, left all six surviving resources in place, and cleared the original receipt. The caller also collects every stack named in the old receipt for deactivation. A later retry of the original stack then encounters an ambiguous partial legacy topology. Separately, a cache-write failure after native removal loses the receipt before the cache update succeeds. Preserve the full pending selection and original identities through retry, reject incompatible selections before writing, and clear the receipt only after removal and cache bookkeeping are durable. Exercise the mismatched retry, a cache-write failure, and a correct retry through the command path. Require the original receipt and active surviving records to remain intact until the correct operation completes.

**R2-M1 — Tools-only route with an existing target.** `docs/training/scripts/setup-apex-lab.sh:10–12` allows only `--check` when `APEX_TRAINING_TARGET` is set. The existing-database instructions export that variable and subsequently call `--tools` to install the pinned clients. That command now exits immediately. Allow client-only setup with the target variable set while retaining the local `--install` refusal. Exercise the actual wrapper with intercepted tool downloads and require client setup with zero Podman or stack-lifecycle calls. [Published prerequisite source](../../docs/training/prerequisites.html#existing-oracle-database)

**Verification limits.** I inspected the revised source and reproduced the receipt-loss case with the in-memory Podman fixture. I did not read private credentials, operate the live engine, execute the formal gates or verify publication. The corrected test scenarios and native acceptance outcomes remain distinct.
