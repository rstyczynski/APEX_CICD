# E.30 standalone start

[FR-25](../../../docs/srs.md#fr-25--start-each-foundation-lesson-in-a-new-terminal) governs fresh-shell startup in both modes. E.30 continues the Hello/World learning path from E.29 and installs the same 1.1.4 baseline in its own schema and app. It requires the shared Foundation tools and a running training PDB and ORDS.

In a Bash process started without profiles, an empty temporary exercise directory, no E.29 or E.30 variables, and no inherited Java home, the displayed startup blocks restored the documented pinned tools and cloned the [standalone baseline](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/tree/training/e30/standalone-baseline) at `24ddf83`. The receiver checkout and app were created for this exercise. The hosted 1.1.4 ZIP installed all 36 changesets through SQLcl 25.4.1.022.0618. The saved connection verified the session user `E30_LEARNER` and the baseline history row `Hello World`. A browser signed in as `LAB_USER` on app 830016, saw the **Create greeting** button and found the original **Hello World** row in Greeting history. Cleanup then removed the E.30 schema and app. A second clean-shell execution completed the same setup and cleanup.

The new starting tag preserves the previous native project and distribution. The pinned partner commit cherry-picked onto it and changed exactly the World policy table and World entries trigger. The CLI and VS Code modes use the same startup commands. This check covers the local Podman route on a prepared Foundation platform. The earlier [World entries replay](world-entry-validation.md) covers the update release and browser behavior.

## Automatic SYS credential lookup

The [updated starting tag](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/tree/training/e30/standalone-baseline-v3) selects source `baf48a1`. The lookup selected the latest dated installation by directory timestamp, even when a test file in an older directory was created later. Tests also covered the undated default, a malformed latest file and the separate PDB operator route.

The exact setup, baseline and cleanup commands ran from a new Bash process with stdin closed. The local lab created `E30_LEARNER`, installed all 36 changesets, exposed the baseline greeting and removed the separate test schema and app. The run log contained neither a SYS prompt nor the password.
