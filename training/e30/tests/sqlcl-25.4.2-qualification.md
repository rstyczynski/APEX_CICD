# Qualify SQLcl 25.4.2 for the E.30 training receiver

On 2026-12-11, the Product Owner approved upgrading E.30 from SQLcl 25.4.1.0 build 25.4.1.022.0618 to 25.4.2. The old build was the client qualified for the v3 receiver baseline and its receiving workflow. PBI-130 and SRS NFR-5 require the selected Git state and actual client to agree. The earlier tags retain the build they were qualified with.

Oracle SQL Developer for VS Code 25.4.1 supplies SQLcl release **25.4.2.0**, build **25.4.2.37.1654**, in its Apple Silicon and Linux x86-64 packages. The receiver uses this build for local native operations and in the receiving workflow. The installer checks the full Oracle archive SHA-256 before extraction. It can reuse a previously extracted install, and a corrupt archive leaves no installed executable. The Oracle Linux standalone RPM also reports release 25.4.2.0, with build 25.4.2.044.1837. The receiver guard refused it, as well as the old client and a checkout with the old project metadata. [Oracle 25.4.2 release notes](https://www.oracle.com/tools/sqlcl/sqlcl-relnotes-25.4.2.html)

- macOS ARM64 extension SHA-256 `3e56441f4565ea4215edf549dad1d3c1976ea6b48785c750648d846da66690e0`.
- Linux x86-64 extension SHA-256 `58565f5e00eb56bfff268c8f9ca6bad92c43ccd77104dc7d7db6120336b251c7`.

## Native Oracle replay

The maintainer replay started from v3 at `baf48a1afdafd0073ae08167e44582c5b28a9bfa`. Its local qualification base `295211cc8cbdeeda214d85dc235d1c9a21175734` carried the new metadata and guards. The tested freeze was `54699f85f7f111f7197d4156b24991bf0eea5e6c`. The replay used Java 21.0.12.1+1, the extracted Apple Silicon SQLcl client and the disposable E29_VISUAL/829004 target on the loopback Podman lab.

- The original E.29 1.1.4 archive applied 36 changesets. SQLcl staged and verified the received E.30 partner change with zero errors. The generated changelog lists the policy table before the trigger.
- SQLcl froze 1.3.1 and built a 56-member ZIP whose two release source entries matched the frozen distribution byte for byte. The replay ZIP SHA-256 was `15751d408324febd954441c6dddc2327abda58a8fa48f559b82fc5e288cf8e44`.
- The update applied two changesets. The SQL verified the 80/81 and five-character boundaries and rolled its test rows back. The exact deployed ZIP applied zero changesets on repeat. Greeting-history and original World-entry rows matched before the upgrade, after it and after the repeat.
- A separate fresh target accepted the same cumulative ZIP and applied 38 changesets. A disposable native PROJECT initialized with 25.4.2 then exported the policy table, trigger and APEX application source. Each replay’s cleanup removed only E29_VISUAL/829004.

The Linux package was hash-checked and its bundled SQLcl launcher reported the same build.

## Hosted CI and Oracle SQL Developer replay

The published [v4 receiver tag](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/tree/training/e30/standalone-baseline-v4) points to `d875cb61d11f80fff38330f9c7d56a5e1861bdfd`. The [practice PR](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/33) cherry-picked the partner change as `2da1a2aeed5b4ea36b80848b80a8672704090bfd`. [GitHub receiving-native](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/actions/runs/48861305535/job/150252637880) checked merge candidate `674d66c880b66f77625d2a886338ea2825129bf3` with SQLcl 25.4.2.0 build 25.4.2.37.1654 and zero PROJECT verify errors.

In an isolated VS Code profile, Oracle SQL Developer 25.4.1 opened the exercise’s existing saved connection using its private Home Folder. **Open SQLcl** reported the same build and the disposable schema `E29_VISUAL`. It deployed the original baseline with 36 changesets, staged and verified the partner changes with zero errors, and froze version 1.3.1 at `6682e52`. The native ZIP had SHA-256 `36aadf1caf1cf0febac19057666e82e093a22c6c60a48e057fd77056efe75310`. Applying it to the baseline ran two changesets. Redeploying those bytes ran zero.

**Open SQL Worksheet** used the same saved connection. **Run Statement** returned the original Hello World row and **Run Script (F5)** confirmed the 80/81 boundary, the five-character override, and rollback of test rows. The new illustrations come from this VS Code session. The guide retains the existing authenticated APEX screenshots from the [World entries replay](world-entry-validation.md).

Cleanup confirmed `TUTORIAL_TARGET_REMOVED E29_VISUAL 829004` after closing the disposable connection’s remaining inactive extension sessions. The learner cleanup now calls out disconnecting the worksheet and SQLcl session first.

## Local delivery checks

A fresh local clone of `training/e30/standalone-baseline-v4` resolved to receiver commit `d875cb61d11f80fff38330f9c7d56a5e1861bdfd`. Its guard accepted the extracted client. The documentation verifier checked 6,663 local links, and all 43 displayed Bash blocks parsed. Chrome verified both modes locally and on both staged Pages paths, including the version footer, legacy packaging anchor, copy control and 47 VS Code captures.
