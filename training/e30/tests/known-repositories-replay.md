# E.30 2.1.0 learner setup replay

E.30 2.0.0 asked learners to enter repositories and paths already known to the lesson. Its startup check also expected the receiver's shared branches to still be at the baseline after the example release had advanced them. Edition 2.1.0 follows E.29's pattern. The Bash blocks supply the known repositories and source PR, fetch the fixed inputs and use a suffix from the exercise folder for the learner's GitHub branches.

The clean replay could clone both repositories and verify the source diff with no global Git identity. Its first push exposed a dependency on a configured Git credential helper. The instructions now configure the existing GitHub CLI sign-in as the helper for this receiver clone. No credential value is part of an instruction.

The learner baseline tag resolves to `0e4e66a9e258b75b40ff3dfbb3fafed700239661`. Its GitHub Actions workflow listens to the practice base branches. Its native project and distribution match the shared `v1.0.0` baseline. The pinned source tag resolves to `2324d5213b99d055d99c7e07d90712f0efdfbaae`. The materials tag supplies the same verification SQL displayed in the lesson.

## Hosted practice and native deployment

The rehearsal used the shared Bash commands from a new exercise folder and the selected local E.29 PDB. The automation collected the PR URL in place of automatically opening a browser and waited for GitHub to schedule each check. A second clean clone selected the same change with a different suffix.

- [Feature to develop](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/5) merged as `451db6003804439d6dc4ef1a8fe15aa82cbc1efe` after its [receiving-native check](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/actions/runs/48753557677/job/149875124079) passed.
- [Develop to release](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/6) merged as `ab68eff7d2cc1e26d0c79077b89739f73ba6f903` after its [receiving-native check](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/actions/runs/48753828267/job/149876032671) passed.
- [Release to main](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/7) merged as `69048e4c94a03bf8cd74b6a5ce0d9ebd3fca4f7f` after its [receiving-native check](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/actions/runs/48754100083/job/149876962947) passed.
- [Main back to develop](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/8) merged as `4f61411e6f5de40c6fbc9637ff6513bfac5d3da8` after its [receiving-native check](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/actions/runs/48754411860/job/149878054229) passed.

The four merge trees matched. The return merge includes the local practice tag `v1.1.0-e30-MG3Oy4`. The shared main, release and develop refs retained their recorded values.

SQLcl 25.4.1.022.0618 generated the ZIP from the actual merged practice main. All 56 archive members matched the tagged distribution. SHA-256 was `374e20d9a538dacc20b696ab089c8f3055c0a3af16cd31a389d2bf0bb332e9db`. It applied two changesets after the 36-change baseline. SQL verified the 80/81-character boundary, and independent readback matched the original greeting, both configurations and the app mapping. Cleanup removed the replay-owned app and schema.

The staged CLI and VS Code pages rendered the fixed clone block, showed copy confirmation, and kept the clone chapter on a mode switch. The live result is recorded in the [publication record](../sprint_E.30_manual_publication.md#known-repositories-edition-210).
