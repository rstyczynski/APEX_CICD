# E.31 publication preparation

## Current state

The revised Foundation prerequisites are **unpublished 1.3.0-draft**. GitHub Pages still serves its existing branch; no new edition is claimed released or live-verified. The source's version-only footer points to the matching [version history](../../docs/training/prerequisites-version-history.md). PBI-136 / FR-26 and the accepted design require the affected instructions to agree with the new installer and receive live publication verification.

## Prepared review copy

Read-only GitHub Pages configuration identifies branch gh-pages, path /, URL https://rstyczynski.github.io/APEX_CICD/. Fetched native branch baseline 7025ac7d95682087e917844d0013bbfd2bf897c3 (E.30 4.0.1 independent-target publication) into an isolated detached worktree at .local-apex/e31-pages. Copied only docs/training/prerequisites.html to training/foundation/prerequisites/index.html. Native git status shows exactly that modified file; git diff --check passes. No Pages commit or push was made. This scratch worktree is a reproducible publication preview, not authoritative configuration.

## Required release checks still pending

Open the local preview in the actual supported browser. Inspect desktop readability, destructive warning before initialization, selected/preserved endpoints, private-cache instructions, version footer/changelog, source acquisition and recovery/navigation. Record exact clipboard or manual command coverage, retaining the prepared-host/native-replay boundary rather than claiming a clean desktop. The browser access host is unavailable and the isolated-window request is pending. Structural checks cannot establish those rendered results. [Unfinished requirement audit](remaining-requirements.md)

After required review and corrections, set a release version/date and remove the explicit draft notice only when the edition is ready. Update the changelog/footer together. Recopy the exact reviewed HTML into a newly fetched clean Pages baseline, inspect the one-file scope, commit and push through native Git, wait for the Pages build and verify the actual served bytes/revision, index navigation and footer/changelog in the browser. Preserve concurrent Pages history. Do not publish this draft merely to complete a checklist.

The main APEX_CICD source/evidence commits and the private APEX_CICD_E.31 candidate repository are separate from releasing the Pages edition. A source push does not prove the revised tutorial is live.

## Coordinated-release decision

The actual Pages baseline still tells learners to rerun --install after registry login (line 86), describes hidden LAB_USER setup and platform.env (lines 87/97), and clones main. Publishing the new destructive initializer on main while leaving that page live would give learners incompatible retry and credential instructions. Therefore an incomplete checkpoint is published to origin/sprint-e31-delivery in the authorized APEX_CICD progress repository. Main and Pages remain a coordinated release after the pending rendered checks. This satisfies the authorized origin checkpoint push without claiming production release or weakening the required final publication. No force push or remote-history rewrite is selected.
