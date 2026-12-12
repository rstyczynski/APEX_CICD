# E.31 construction review, round 3

**Round:** E.31 Phase 3, round 3, independent recheck  
**Revision:** `ec5356ae909bbbd2c6c95e6c6856e53ab4a4fe4b` plus the current working source, tests and documentation  
**Reviewer:** Independent Codex, gpt-6.2-astra high, read-only  
**Scope:** Remaining findings, catalog revision and readiness for formal quality gates  
**Inputs:** [Round 3 prompt](sprint_E.31_implementation_review-3-prompt.md), [round 2 report](sprint_E.31_implementation_review-2.md), [engineering response](sprint_E.31_implementation_review-2-response.md), [native failure record](tests/apex-24.1-compatibility-failure.md), revised adapter, shell scripts, tests and operating instructions.

**Phase 3 remains open.** Three issues affect the planned gates. An inherited environment variable can override the database image after preflight, interrupted cleanup can miss a replacement bearing different labels, and one focused unit test depends on files in the prepared host’s download cache.

| Finding | Construction status | Recheck |
|---|---|---|
| R1-H1 | Verified in working source | External checks and local installation refusal retain their separate paths. |
| R1-H2 | Verified in working source | Retired rebuild exits before accessing the retained credential record. |
| R1-H3 | Verified in working source | Initial legacy adoption still rejects foreign ownership metadata and extra bind mounts. |
| R1-H4 | Verified in working source | The canonical engine/lab lock remains independent of the selected password cache. |
| R1-M1 | Verified in working source | Missing parent directories are created individually with mode `0700`. The synthetic-home test covers initial lock acquisition under umask `022`. |
| R1-M2 | Open | Mismatched retry selections now refuse and the receipt survives bookkeeping failures. Recovery still overlooks a differently labelled replacement of a previously selected object. |
| R1-M3 | Verified in test source | The live sequence selects the revised candidate and retains the diagnostic, consumer and multi-stack assertions. |
| R1-M4 | Verified in working source | Inventory and preservation continue to omit deletion-only consumer checks. |
| R1-M5 | Verified for the round-2 bookkeeping case | Native removal precedes cache deactivation, and successful cache persistence precedes receipt clearing. The command-path test injects a cache-write failure and retries. |
| R2-M1 | Verified in working source | An external target permits client-only `--tools`, delegates `--check`, and blocks local `--install`. The portability issue in its test is R3-M1. |
| R3-H1 | Open, high | An inherited `DB_IMAGE` bypasses the selected digest during native installation. |
| R3-M1 | Open, medium | The focused wrapper test relies on ignored files in the actual checkout. |

**R3-H1 — The database image installed can differ from the image validated.** `scripts/apex-lab.py:48–56,335–338,486` pulls the pinned `DB_IMAGE` and passes the selected ORDS digest to the installer, but its copied process environment retains any caller-supplied `DB_IMAGE`. The revised `scripts/apex-images.env:3` preserves that value. I confirmed with a synthetic environment value that sourcing this file leaves the override intact. After cleanup, `apex-db-start.sh` can therefore use a different database image, or fail because that image is unavailable. Set both selected image digests explicitly in the native installer environment. Exercise the normal adapter-to-shell boundary with conflicting inherited values and assert that both images used by native commands match preflight.

**R1-M2 — Retry must check the names in the original receipt.** `scripts/apex-lab.py:198–224` verifies identities only for currently discovered objects. In an in-memory non-Foundation fixture, I replaced the selected database volume with a different native identity and a foreign owner label after simulating an interrupted removal. The planner omitted that volume and accepted the remaining five objects for deletion. This allows another mutation and eventually a successful completion claim despite a same-name replacement. Inspect each original receipt name directly. Accept confirmed absence or the original identity and refuse a replacement before any removal. Test the changed-label case and require zero mutations, an unchanged receipt and unchanged cache metadata.

**R3-M1 — The new tools-only unit test depends on prepared-host cache contents.** `tests/apex_lab.py:100–106` runs the actual wrapper from the project checkout and makes `curl`, `tar` and `unzip` fail whenever invoked. The wrapper only succeeds when both archives and extracted clients already exist in `.local-apex/tools`. A fresh checkout therefore fails UT-1 even when dispatch is correct. Isolate that test in a disposable checkout with synthetic client artifacts or stubs that create the expected fixture files. Run it with an empty tool cache and confirm the real project cache is untouched and no Podman operation occurs.

**Catalog decision.** The failure record identifies the native APEX 24.1 registry error and records the installation as failed. The revised adapter selects pinned APEX 26.1 and ORDS 26.1.1 through the existing native installers, and the live gate exercises that pairing. The working implementation record still calls 24.1 “qualified” in its earlier implementation paragraph. Mark that paragraph as the superseded candidate decision when updating the evidence. Qualification of 26.1 remains pending the complete native sequence. [Implementation record](sprint_E.31_implementation.md)

**Verification limits.** I inspected the revised code, tests, instructions and failure record. I reproduced the image override using a synthetic shell environment and the receipt omission using an in-memory fixture. I did not read private credentials, operate the engine, execute formal gates or verify publication.
