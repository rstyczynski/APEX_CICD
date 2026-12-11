# E.30 2.1.2 packaging recovery

The 2.1.1 ZIP block stopped at `fatal: invalid reference: v1.1.0-e30-YcKyvQ`. The learner’s feature and release PRs had merged, and the release-to-main PR had yet to be opened. The failed Git command stopped before SQLcl. Both modes shared the same two-step tag and package instructions.

The 2.1.2 block checks for the exact merged practice PR before attempting to tag or package. It checks the remote practice main against GitHub’s merge commit. It creates a missing local tag, accepts an existing tag at that merge, and refuses an existing tag at a different commit.

- Before merge, the displayed block reported the missing release-to-main PR and left the checkout without a new tag.
- [Practice PR #11](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/pull/11) passed its [receiving-native check](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay/actions/runs/48759839493/job/149896608376) and merged as `deb3a85764d34a495cea56d97154089e07c59ea2`.
- The corrected block created the missing tag in the learner’s checkout. SQLcl 25.4.1.022.0618 generated a ZIP whose 56 files match the tagged distribution. SHA-256 was `bbd03af84e02fc87361a246aa866756e2bb323d30edf219218430c4497b13cd3`.
- A separate checkout refused a deliberately mismatched tag and preserved its commit. The same block generated the ZIP when the existing tag matched the PR merge.

No ZIP was deployed by this recovery. The [earlier replay](known-repositories-replay.md#hosted-practice-and-native-deployment) records native deployment and boundary behavior.

## Matching the current main commit

For PBI-130's reviewed release and native packaging path, 2.1.3 fetches the practice main and selects a merged release-to-main PR whose merge commit equals the fetched tip. A read-only GitHub query against the restored baseline found only the older merged PR and no matching merge. The displayed Bash block was exercised in an isolated Git clone with controlled PR responses. It stopped before tagging when there was no matching PR, selected the matching merge when an older PR also existed, accepted a matching tag on retry, and preserved a tag at the wrong commit. The positive checks verified entry into the SQLcl command through a test stub. The native ZIP qualification above is from 2.1.2.
