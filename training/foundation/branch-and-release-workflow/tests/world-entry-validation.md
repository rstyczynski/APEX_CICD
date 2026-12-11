# E.30 World entries validation

This replay covers PBI-130's reviewed partner transfer, native delivery and app behavior. FR-1 supplies the entry create/edit workflow, FR-6 the isolated target, and NFR-3 the separate database and browser checks.

[Partner PR #2](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Partner/pull/2) contains the exported policy table and World entries trigger. [Receiving PR #13](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/13) cherry-picks that source on the same baseline as the learner branches. Its [receiving-native check](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/actions/runs/48767231156/job/149921948495) passed. This isolated receiving PR was used to verify the changed source; the release-promotion mechanism is covered in the earlier [hosted replay](known-repositories-replay.md#hosted-practice-and-native-deployment).

SQLcl 25.4.1.022.0618 generated a 1.3.1 ZIP with the policy table before the trigger. An independent training app received the 36 baseline changesets and both update changesets. The SQL verified the default 80/81 boundary, accepted `World` with the five-character override, rejected `World!` on insert and rename, preserved the accepted entry after the refused rename, and rolled back the SQL fixtures.

In the isolated browser app, `LAB_USER` submitted a normal greeting. In **World entries**, the form rejected `World!` with `ORA-20305` and stayed open. After correcting the input to `World`, the form saved the new row. The report contained the accepted text and no `World!` entry. The [capture](../world-entry-rejected.png) shows the error in the creation form.
