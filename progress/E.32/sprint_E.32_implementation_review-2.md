**Construction exit remains open on R1-M1.** The revised environment command detects stale selections, but the documented Bash command discards its failure status and continues with the previous environment. I reproduced this in a fresh shell. The other five round-one findings are resolved at construction scope.

**Round** E.32 construction review 2  
**Revision** `e8d5f96f933bb6c8e84c94dd22e2125246d2302d` plus the scoped working changes. The verified SHA-256 of `scripts/foundation.py` was `9c6728836709a664faab9010f54ebaa011a37f0e71426f246917998a7499080a`.  
**Reviewer** Independent Codex construction reviewer, gpt-6.2-astra, high.  
**Inputs** Round-one findings and response, revised implementation, shared prerequisites, `existing_target.py`, learner manual, focused tests, hosted-token assertion and delivery selector.

| Finding | Construction status | Recheck |
|---|---|---|
| R1-H1 | Verified in revised source | `validate_handoff` checks that each selected executable exists and resolves to the same file through PATH. The CLI refused the stale path in my check. |
| R1-H2 | Verified in revised source | An explicit E.27/E.28 database selection returns a failed route observation. The unsupported combination can no longer produce READY. |
| R1-M1 | **Open** | Both scratch exports were removed. The replacement commands still allow the lesson to proceed after the handoff fails. |
| R1-M2 | Verified in revised source | Field types and identities are validated before serialization. A valid HTTP endpoint is evaluated independently of missing credentials, while SQL stays blocked. |
| R1-M3 | Verified in revised source | The shared receipt assertion requires a successful API response for the intended repository, explicitly absent write authority and a passing Git transport observation. The native selector includes E.27, wrong PDB and the existing lesson’s wrong-Java case. |
| R1-M4 | Verified in revised source | The delivery selector checks local fragments and generated archive navigation. Focused cases remove a fragment and an archive destination. |

**R1-M1 — learner handoff still continues after refusal.** `docs/training/prerequisites.html:61` tells learners to use `$FOUNDATION_CHECKOUT` in every new terminal, although the variable was assigned in the earlier cloning session. In a clean Bash shell the command tried `/scripts/foundation.sh`. More importantly, `eval "$(… env)"` evaluates an empty string after the inner command fails. Bash returns success from `eval`. I also used the actual script with a stale selected Git path. It printed `FOUNDATION_REFUSED`, then an `&&`-guarded next command executed. The same pattern occurs at `docs/training/prerequisites.html:155` and `:187`, `progress/E.32/sprint_E.32_user_manual.md:75`, and `tests/foundation_readiness_live.py:130` and `:142`.

Define the checkout path in each standalone fresh-terminal handoff. Capture the generated exports in an assignment whose status is checked before evaluating them and invoking the dependent lesson command. Apply that sequence to the native selector. For closure, verify that a missing checkout and a stale selection both return nonzero and leave a next-command marker unexecuted. Verify the valid selection reaches the actual next check from an unrelated directory.

The shared `existing_target.py` change honors `FOUNDATION_SQLCL_BIN` on the existing configured-client route, retains its former fallback, and preserves its release/build check. I made no edits or external calls. Formal native, hosted-token, publication and UI acceptance remain pending.
