# Advanced Foundation migration exercise design

Draft for [PBI-134](../../../BACKLOG.md#pbi-134-teach-the-staged-foundation-upgrade-as-an-advanced-exercise). The [exercise draft](exercise.md) carries forward the native steps and SQL from E.29 Chapters 5–8. The [E.29 design](../../../progress/E.29/sprint_E.29_design.md) and [test record](../../../progress/E.29/sprint_E.29_tests.md) document the original experiment. Apply the [tutorial quality guide](../../tutorial-quality-guide.md) when preparing this as a standalone release.

## Learner outcome and starting state

The learner has completed the [E.29 Home page update](https://rstyczynski.github.io/APEX_CICD/training/foundation/apex-page-transfer-and-migration/#confirm-the-home-page-update) in a disposable lab and kept app 829003, its saved SQLcl connection and the exercise checkouts. The Home page shows **Save partner greeting**. Foundation, Hello and World start at contract 1.1.0. Before changing the database, record the installed contract versions and take a snapshot of the existing greeting history and both saved configurations.

## Exercise flow

1. Deploy the verified Foundation 2.0.2 package with native SQLcl PROJECT. Verify that Foundation now exposes contract 2.0.0 and both consumers still use 1.1.0.
2. Move Hello to contract 2.0.0 with its 2.0.1 package. Exercise World reads and writes through its 1.1.0 contract while Hello is in maintenance. Observe the mixed-version state and recover from an interrupted uncommitted migration.
3. Move World to contract 2.0.0 with its 2.0.3 package. Exercise Hello reads and writes while World is in maintenance. Close the window only after validating the upgraded component.
4. Compare the final state with the snapshot. Confirm the original greeting text and both configurations are intact, each successful request maps to one greeting, and replaying a duplicate request adds no row.

The walkthrough should show how to open the needed checkouts in CLI and VS Code. Both modes use visible native SQLcl PROJECT commands for deployment. Validate the pinned SQLcl build, exact release tags and package contents before deployment. Keep the setup, checkpoints and cleanup scoped to the learner's lab.

## Acceptance and evidence

Replay both modes from the shortened E.29 on a clean learner lab. Record the installed contract versions before, between and after the windows. Capture exact readback for the unaffected component, the interruption and recovery result, and the final data comparison. Validate expected output, failure guidance and cleanup in both modes. Keep credentials and session identifiers out of published evidence.

The original E.29 tests provide reference results for this draft. The independent exercise still needs a fresh replay before publication.
