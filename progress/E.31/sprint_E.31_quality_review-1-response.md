# E.31 quality round 1 engineering response

Round: E.31 Phase 4, round 1, response. Revision: e4037de7bda69e289300291a3f959e01fee013eb plus current runtime-account correction. Reviewer: manager. Scope: R1-H1/R1-M1. Inputs: [independent review](sprint_E.31_quality_review-1.md), [immutable qualification record](tests/qualification-e4037de7.json), [native CLI contract](tests/ords-native-install-help.log).

| Finding | Engineering status | Closing evidence |
|---|---|---|
| R1-H1 | agreed; correction selected within PBI-136 | Independent construction recheck, fresh A2 and complete A3 including listener-only rotation and runtime negative/recovery. |
| R1-M1 | agreed; working records reconciled | Original pass preserved separately; current candidate and remaining requirements distinguish that result from the correction’s pending qualification. |

The full prior A3 passed 2/2 in 1371.34 seconds on the exact e4037de7 native source, but that cannot close an omitted R8 account check. The runtime pool account was explicitly supplied the generated default by native --proxy-user. Add ORDS_PUBLIC_USER_PASSWORD, native identity authentication, independent cache updates and old-layout migration with a prior-rotation uncertainty notice. Retain native ORDS wallet responsibility; cache editing still changes no server/wallet. The private probe after final cleanup failed because its disposable target had been removed and supplies no authentication claim. Do not treat it as a product authentication failure or pass.

Updated the live preservation branch to change listener/server/cache independently, verify unchanged runtime authentication, deliberately reject a wrong runtime cache value, correct it and reverify. Source maps named SYS/runtime/REST inputs explicitly with low-level legacy fallbacks. Focused units pass after these fixes. New formal source hashes/gates and construction review follow; no final PBI or sprint acceptance is claimed.

Checks performed: Python compilation, Bash parsing and all three focused unit groups pass. Prior native A3 full pass retained; corrected native sequence, UI rendering, publication and final handover remain pending.
