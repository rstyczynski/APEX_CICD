# E.31 documentation review, round 2

**Round:** E.31 Phase 5, documentation round 2, independent recheck  
**Revision:** Native baseline `039605493c3614f089c338c2602a81589952825f`, matching the isolated publication checkout HEAD, plus the working documentation corrections  
**Reviewer:** Independent Codex, gpt-6.2-astra high, read-only  
**Scope:** All five round 1 findings and content readiness for coordinated main and Pages publication  
**Inputs:** [Round 2 prompt](sprint_E.31_documentation_review-2-prompt.md), [original findings](sprint_E.31_documentation_review-1.md), [engineering response](sprint_E.31_documentation_review-1-response.md), corrected operating documents, release-ready prerequisite source, deck, inspection receipt and backlog symlinks.

| Finding | Severity | Independent status | Verification |
|---|---|---|---|
| R1-H1 | High | Verified in working documentation | The manual gives selected deletion and whole-Foundation deletion separate command blocks. The rendered slide 15 makes the choice visible. Both handover commands explicitly select `e31lab` and its matching private cache. |
| R1-M1 | Medium | Verified in working documentation | The recovery instructions inventory native machines, distinguish absent, stopped and running states, and start only the named stopped machine with `--update-connection=false`. Stack inspection follows engine startup. |
| R1-M2 | Medium | Verified in working documentation | The manual, walkthrough and prerequisite page identify the qualified APEX 26.1/ORDS 26.1.1 pair. The prerequisite page identifies the catalog and explains that setup generates and privately caches the ordinary user’s password. |
| R1-M3 | Medium | Verified in both working trees | All five PBI-136 symlinks resolve in each checkout. The analysis link opens `sprint_E.31_setup.md`, which contains the sprint analysis. |
| R1-L1 | Low | Verified in working documentation | The walkthrough describes slide 13’s textual evidence reference accurately. The inspection receipt identifies the actual screenshot and matches the delivered deck and all 21 rendered slides by SHA-256. |

**The corrected content is ready for coordinated main and Pages publication. No new findings.** I visually inspected the revised slide 15 and compared the material corrected files between the primary and publication checkouts. The prerequisite HTML and version history, manual, walkthrough, handover, deck, inspection receipt and sync helper matched byte for byte.

This was a local, read-only recheck. Repairing a broken Podman distribution, replaying on a clean desktop, and modifying retained resources were outside its scope. The served edition, navigation, version footer and changelog still require the planned post-publication verification before final closure.
