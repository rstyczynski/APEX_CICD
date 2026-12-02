# Bug register

Defects found after sprint closure are registered here under [local RUP policy P16](RUPStrikesBack.patch/RUP_patch.md#p16-register-defects-discovered-after-sprint-closure). Each entry links to its sprint and evidence.

## BUG-1 — Platform cleanup failure can leave PR Testing green

- **Originating sprint** [E.24](PLAN.md#sprint-e24---qualify-native-apexlang-processing-and-test-evidence)
- **Fix sprint** [E.25](PLAN.md#sprint-e25---replay-apexlang-stories-and-qualify-mixed-format-staging)
- **Item** PBI-101, E.24 verifier workflow
- **Severity** medium
- **Status** fixed
- **Discovered** 2026-12-02, post-closure review

- **Symptom.** The PR can show `Testing: success` if database or temporary SQLcl connection-file cleanup fails after a passing `apxTest` report is uploaded. Source inspection established this path. The recorded green run completed platform cleanup successfully. [Green run](https://github.com/rstyczynski/APEX_CICD_E.24-verifier/actions/runs/46956295774) · [Cleanup receipt](progress/E.24/tests/hosted-green/native-e24-46956295774/platform-cleanup.txt)
- **Root cause.** The Oracle job uploads the report before platform cleanup. The downstream Testing job runs regardless of the Oracle job's result and can publish success based on the authenticated report alone. The report's cleanup field covers work inside `apxTest`. [Artifact upload and platform cleanup](https://github.com/rstyczynski/APEX_CICD_E.24-verifier/blob/a0299d6e825ae7ffb81b408cad1e501eb7663064/.github/workflows/testing.yml#L298-L325) · [PR status publication](https://github.com/rstyczynski/APEX_CICD_E.24-verifier/blob/a0299d6e825ae7ffb81b408cad1e501eb7663064/.github/workflows/testing.yml#L396-L420)
- **Fix.** E.25 controller `5ec1dc60f830630f73bf911a3abd1d0506647fd5` preserves raw/authenticated reports and adds a visible native workflow condition requiring `needs.oracle.result == success` before publishing `Testing: success`. A dispatch-only fault after actual cleanup validates failure propagation without retaining private material. [E.25 workflow](https://github.com/rstyczynski/APEX_CICD_E.25-verifier/blob/5ec1dc60f830630f73bf911a3abd1d0506647fd5/.github/workflows/testing.yml) · [Test record](progress/E.25/sprint_E.25_tests.md#bug-1-actual-hosted-fault)
- **Verification.** [Fault run 46970171898](https://github.com/rstyczynski/APEX_CICD_E.25-verifier/actions/runs/46970171898) passes all sixteen real Oracle cases and native authenticated report verification, retains raw/authenticated/native artifacts, then fails the platform cleanup step and downstream result guard, publishing `Testing: failure`; ordinary protected merge is refused. [Fresh clean run 46972369559](https://github.com/rstyczynski/APEX_CICD_E.25-verifier/actions/runs/46972369559) repeats complete native setup/tests, removes private files/database successfully and publishes `Testing: success`. [Failure state](progress/E.25/tests/hosted-cleanup-failure-state.json), [clean state](progress/E.25/tests/hosted-cleanup-success-state.json), [failure PR status](progress/E.25/tests/cleanup-failure-pr-status.json), [clean PR status](progress/E.25/tests/cleanup-success-pr-status.json), [protected merge refusal](progress/E.25/tests/cleanup-failure-merge-refused.log).

## Sprint bug logs

[E.1](progress/E.1/sprint_E.1_bugs.md) · [E.3](progress/E.3/sprint_E.3_bugs.md) · [E.6](progress/E.6/sprint_E.6_bugs.md) · [E.12](progress/E.12/sprint_E.12_bugs.md) · [E.13](progress/E.13/sprint_E.13_bugs.md) · [E.14](progress/E.14/sprint_E.14_bugs.md) · [E.15](progress/E.15/sprint_E.15_bugs.md) · [E.16](progress/E.16/sprint_E.16_bugs.md) · [E.17](progress/E.17/sprint_E.17_bugs.md) · [E.18](progress/E.18/sprint_E.18_bugs.md) · [E.19](progress/E.19/sprint_E.19_bugs.md) · [E.20](progress/E.20/sprint_E.20_bugs.md) · [E.21](progress/E.21/sprint_E.21_bugs.md) · [E.22](progress/E.22/sprint_E.22_bugs.md) · [E.24](progress/E.24/sprint_E.24_bugs.md)
