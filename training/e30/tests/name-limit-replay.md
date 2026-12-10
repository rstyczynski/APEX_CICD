# E.30 name-limit edition validation

The December 10, 2026 replay covered [PBI-130](../../../BACKLOG.md#pbi-130-demonstrate-the-partner-repository-branch-and-release-workflow), [FR-5, FR-7, FR-8 and FR-11](../../../docs/srs.md#functional-requirements), and NFR-2, NFR-3 and NFR-5 for the new native path. The local manual candidate is edition 2.0.0. The replay used throwaway Git repositories and the E.29 prepared Oracle/APEX lab. The target was schema `E30_NAME_LIMIT`, app `830003` and workspace `E1_DEV_C`. The manual uses the E.29 Chapter 1 provisioning interface for its own fresh exercise target.

## Git and package

**Passed locally.** Fresh partner and receiver repos started at `7fc6de845b1c618c090cda9b82c3b2fe373ca7e1` under `v1.0.0`. The seed reused the project from the E.29 `training-bug69-legacy` release at `cbca1452d3fb58f43bb0435e6cacc82d4f2c4f11` and installed the receiving workflow. The partner commit was `2324d5213b99d055d99c7e07d90712f0efdfbaae`. The receiver cloned without a global identity, configured its local identity, fetched the named branch and cherry-picked it to `fc129e4ca51bf236b8f9247660318a098f17b6a2` with `-x`. The complete source diff contained exactly `tables/world_name_policy.sql` and `package_bodies/lab_runtime.sql`.

SQLcl PROJECT 25.4.1.0, build 25.4.1.022.0618, staged the committed export and verified it with zero errors and warnings. Its changelog put the policy table before the package body. PROJECT froze 1.3.0 at `ed893558c5a673d2d3106192a203f041e318439e`. Merge commits advanced `develop`, `release` and `main`; the local `v1.1.0` tag selected `71286ae56d07bf1b513d6b4b67c8432e36e44b64`. Returned `develop` at `0472676b458d48e18599c80ac6713a5672606396` contains that tag in its ancestry. The no-source-change return produced zero native verification errors and the expected warning about the empty soft-object stage.

PROJECT generated `e30-name-limit-1.3.0.zip` from the tag. All 56 archive members matched the tagged distribution byte for byte. SHA-256 was `84e1a44e07eb1cbc1863bc5a5fef5f6705c4de8a8569c4030886a8984649f2cb`. The baseline ZIP matched the [E.29 baseline receipt](../../E.29/tests/bug69-release-verification.json).

## Oracle, APEX and cleanup

**Passed on the prepared lab.** The baseline installed 36 changesets. The 1.3.0 ZIP applied two changesets in the planned order. [Verification SQL](../../../sprint-work/E.30/name-limit/check-release.sql) found the original greeting, verified the exact row created for 80 characters, observed `-20305` for 81 characters, and confirmed that the 79-character override affects the saved-greeting procedure. The boundary rows and override were rolled back. Independent readback matched the original greeting and both configurations before and after the update. A repeat deployment ran zero changesets.

The authenticated browser submitted **Create greeting** as the ordinary lab user. The read-only return to the report verified the new row alongside the original. The first automated navigation attempt stopped at locating the report; SQL confirmed the submission, and the second read-only check opened the report within the authenticated app and confirmed both rows without resubmitting. [Captured synthetic report](../name-limit-greeting-history.png)

Guarded cleanup verified that the owned app and schema were removed. The lab workspace and account were reused by the replay.

The earlier in-place `WORLD_CONFIG` variant failed at deployment with ORA-02250 in generated constraint DDL. It was retired in favor of a separate additive table. The successful replay above started on a freshly rebuilt baseline after cleaning the failed target.

## Manual and publication

The edition source SHA-256 is `c20acac8d8cc8ead821d97023809b4f732b4e4c27ba9eab7c65464612e20ddbd`. The local rendered HTML SHA-256 is `aad5aaed4b243092529f40263d2bfd5968bcea64fa3f4518c50a6d8b7fe1fb27`.

**Passed locally.** The E.29-style CLI and VS Code HTML modes were exercised in Chrome at widths of 1280 and 390 pixels. The run checked the version footer, legacy anchor, mode switch, chapter and terminal clipboard content, new-tab behavior, readable diagram and image zoom. Both Pages routes were generated in a scratch clone. The authored and rendered sources are checked by the [document verification](document-static-check.json), with the full executed SQL matched to its source.

## Protected hosted replay on December 11

**Passed.** The trainer prepared two dedicated synthetic GitHub repositories with the common baseline and a required `receiving-native` check on all three receiving bases, including for administrators. The [partner source PR](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Partner/pull/1) contains the original two SQL objects. The receiving commit records that source with `-x`. GitHub refused the feature merge while its required check was missing. A diagnostic manually queued check passed SQLcl verification on the merge revision but did not satisfy GitHub’s PR requirement. The automatic PR run subsequently passed. No branch protection was bypassed.

- [Feature to develop](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/1) passed [Actions run 48667660585](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/actions/runs/48667660585) and merged as `3066718a4baa95b607a68aa4cbc753fb936da73e`.
- [Develop to release](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/2) passed [Actions run 48668105064](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/actions/runs/48668105064) and merged as `ec95a99f6b67d80bd2c629dac04af6f80cf69045`.
- [Release to main](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/3) passed [Actions run 48668418471](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/actions/runs/48668418471) and merged as tagged commit `1a51a02b2d2dcc7ebb2aacb4850e3f4cc79d4ccc`.
- [Main to develop](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/4) passed [Actions run 48669007293](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/actions/runs/48669007293) and merged as `62adac48842ce3fccd18f9be279e4e71d0d61bf8`. A fresh fetch confirmed that the released tag is an ancestor of `origin/develop`.

The four GitHub merge candidates each contained the exact base and head for their PR. All four delivered the same tested tree `19597cae01803aef51f4cc3b5a55f84cd4a7372d`. The shipped trainer workflow uses the automatic event exercised by these PRs.

## Released archive and VS Code replay

**Passed.** SQLcl built 1.3.0 from the tagged `main` merge. The downloaded [GitHub Release asset](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/releases/tag/v1.1.0) matched the uploaded ZIP. Its SHA-256 is `9ce5169f6d06b5f8deaa81184e117f7f1d5ab8a7e4cdb433dc5e799efc784ac1`. All 56 archive members matched the tag and the native payload from the earlier authenticated browser run. The browser receipt is reused for this identical payload and app mapping.

The VS Code replay used temporary Dark Modern profiles, fresh Git clones and integrated Bash. It selected both receiving source objects, verified their provenance, staged and froze the candidate, inspected the hosted PR and its check, generated the tagged ZIP, downloaded and deployed that release, and checked the returned ancestry. Cleanup removed the replay-owned app and schema. [Transfer capture](../name-limit-vscode-receive.png) · [Editor capture](../name-limit-vscode-source.png) · [Hosted PR capture](../name-limit-hosted-pr-review.jpg) · [Delivery capture](../name-limit-vscode-delivery.png) · [Return and cleanup capture](../name-limit-vscode-return.png)

The initial accessibility selection returned a different workspace. Capture stopped, and a temporary training profile was selected before any screenshot was saved. No frame from the other workspace was retained in the tutorial.

## Existing-database route

**Passed on the Product Owner’s selected local E.29 PDB.** The second client shell had no Podman on PATH. It passed the tool check using the published E.29 3.2.0 setup, the pinned Java and SQLcl builds and explicit Oracle and ORDS URLs. The shared E.29 target was already occupied. Its setup refused with ORA-20401 and preserved it. The replay provisioned a distinct owned app and schema on the same PDB, then installed the 36 baseline changesets and the two changesets from the downloaded hosted asset. It passed the 80/81 and override assertions, matched the original greeting and configuration in a separate readback, and removed only the E.30 target. A separately hosted PDB was outside this same-lab run.

## Pages publication

Both Pages routes were staged from the same rendered HTML. The live deployment and browser checks are recorded in the [publication record](../sprint_E.30_manual_publication.md).
