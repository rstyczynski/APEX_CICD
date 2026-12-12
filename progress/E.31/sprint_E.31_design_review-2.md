# E.31 design review, round 2

**Round:** E.31 Phase 2, round 2, independent recheck  
**Revision:** `ec5356ae909bbbd2c6c95e6c6856e53ab4a4fe4b`, matching local HEAD, plus the revised working design and test skeletons  
**Reviewer:** Independent Codex, gpt-6.2-astra high, read-only  
**Scope:** Recheck of the four design findings and Phase 2 exit criteria  
**Inputs:** [Round 2 prompt](sprint_E.31_design_review-2-prompt.md), [round 1 report](sprint_E.31_design_review-1.md), [engineering response](sprint_E.31_design_review-1-response.md), [revised design and test specification](sprint_E.31_design.md).

| Finding | Design status | Evidence |
|---|---|---|
| R1-H1 | Verified in working design | The selected connection, container, endpoint and version reach workspace provisioning and checks. UT-1 covers routing. IT-1 checks the selected workspace and retained-target fingerprint. Apply the specified before-and-after inventory starting before the first wrapper invocation so that the comparison covers both installs. |
| R1-H2 | Verified in working design | The delivery section requires the deletion scope before the first installation command, preservation and inspection options for retries, current cache instructions, sparse-checkout coverage and live verification of the published prerequisites. |
| R1-H3 | Verified in working design | Legacy adoption requires the expected containers, pinned images, mounts, network and secret. Ambiguous sets and unrelated consumers require refusal before removal. UT-3 includes both recognized and foreign layouts and checks for zero mutations on refusal. |
| R1-M1 | Verified in working design | The verifier receives the expected release and obtains the actual registered APEX schema for its invalid-object check. IT-1 requires both proposed releases to pass and a deliberately wrong expected release to fail. |

**Phase 2 is ready to exit. No new design findings.** The sprint and component manifests select the same three unit and two integration functions. The red log records the three unit skeleton failures. This recheck verified the design corrections against the installer, provisioning and verification source and the published prerequisite source. Implementation, native cleanup, private authentication, installed versions and live publication remain pending their specified checks.
