# Prepare the E.30 name-limit exercise

The standard lesson uses the [existing receiver](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Replay), [partner](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Partner), and [source PR](https://github.com/rstyczynski/APEX_CICD_E.30_Name_Limit_Partner/pull/1). Each learner starts practice branches from `training/e30/learner-baseline`. The table and package change are fixed at the partner tag `training/e30/name-limit`.

The following procedure is for maintainers preparing a separate pair for a protected release rehearsal.

## Seed both repositories from E.29

Create two empty GitHub repositories in your training account. Put the GitHub `owner/repository` for each one in the prompts, and use the checkout that contains this E.30 edition. The clone below selects the same E.29 corrected baseline used by the learner’s 1.1.4 ZIP. Only the GitHub Actions workflow changes in the seed commit. The APEX source, database source, native distribution and SQLcl metadata all stay at the E.29 baseline.

```bash
read -r -p "Receiving owner/repository: " E30_RECEIVER
read -r -p "Partner owner/repository: " E30_PARTNER
E30_PROGRESS=$(git rev-parse --show-toplevel)
E30_FIXTURE="$E30_PROGRESS/sprint-work/E.30/name-limit"
E30_SEED=$(mktemp -d "${TMPDIR:-/tmp}/e30-seed.XXXXXX") &&
  git clone --branch training-bug69-legacy \
    https://github.com/rstyczynski/APEX_CICD_E.29_Foundation_2x.git "$E30_SEED" &&
  cd "$E30_SEED"
```

Record the baseline and prepare the branches in the trainer clone. The receiving workflow builds on the native check from the original E.30 promotion exercise. GitHub Actions checks the proposed merge using an ephemeral Oracle service, selects and validates the pinned SQLcl build, stages the candidate on a disposable slashless branch, then runs SQLcl PROJECT verification. Its service password comes from the repository’s `E30_ORACLE_PASSWORD` secret.

```bash
git switch -c main &&
  git config user.name "Foundation Training" &&
  git config user.email foundation-training@example.invalid &&
  cp "$E30_FIXTURE/receiving.yml" .github/workflows/receiving.yml &&
  git add .github/workflows/receiving.yml &&
  git commit -m "Seed the E.30 native receiving check" &&
  git branch develop &&
  git branch release &&
  git tag -a v1.0.0 -m "E.30 baseline from E.29 package 1.1.4"
```

Push the baseline to both assigned remotes. Inspect the URLs and verify that both destinations are empty before running the push. In each repository select `main` as the default branch. Configure the `E30_ORACLE_PASSWORD` Actions secret in each repository before opening a PR. On the receiver, require PRs and the `receiving-native` check on `develop`, `release` and `main`. Apply the protections to trainers and learners, allow merge commits, and grant the learner access to push the feature branch and create the release. Keep automated deletion of merged head branches disabled for this exercise so promotion preserves the long-lived branches.

```bash
git remote add receiver "https://github.com/$E30_RECEIVER.git" &&
  git remote add partner "https://github.com/$E30_PARTNER.git" &&
  git remote -v &&
  test "$E30_RECEIVER" != "$E30_PARTNER" &&
  test -n "$E30_RECEIVER" && test -n "$E30_PARTNER" &&
  E30_RECEIVER_REFS=$(git ls-remote --heads --tags receiver) &&
  E30_PARTNER_REFS=$(git ls-remote --heads --tags partner) &&
  test -z "$E30_RECEIVER_REFS" && test -z "$E30_PARTNER_REFS" &&
  git push --atomic receiver main release develop refs/tags/v1.0.0 &&
  git push --atomic partner main release develop refs/tags/v1.0.0
```

## Publish the partner’s source change

Start at the common baseline. The fixture contains the exported `WORLD_NAME_POLICY` definition and `LAB_RUNTIME` body, including their SQLcl snapshot metadata. Copy both files into the partner source tree and publish them as one commit. The table can hold a single override. The package uses 80 when the table is empty and checks the limit immediately before saving a greeting.

```bash
git switch -c feature/name-limit v1.0.0 &&
  cp "$E30_FIXTURE/world_name_policy.sql" src/database/e29_author/tables/ &&
  cp "$E30_FIXTURE/lab_runtime.sql" src/database/e29_author/package_bodies/ &&
  git add src/database/e29_author &&
  git commit -m "Enforce the configured World name limit when saving a greeting" &&
  git push partner feature/name-limit
```

Open the source PR in the partner repository. Review both SQL files and leave the source branch reachable for the learner. Copy the URL to the handoff.

```bash
gh pr create --repo "$E30_PARTNER" --base develop --head feature/name-limit \
  --title "Add the configurable World name limit" \
  --body "Add WORLD_NAME_POLICY and enforce it when LAB_RUNTIME saves a greeting."
```

## Hand off the run

Before assigning the repositories, verify that the three receiver tips equal the baseline tag, the two remotes have the same baseline identity, and the partner branch has exactly one source commit ahead. Check the learner’s permissions and the effective required check for each receiving base branch. Give the learner the two GitHub repository names, the partner PR URL and the checkout path for this edition’s materials. Use the same PDB and app ownership rules as E.29. The local run owns its E.29 exercise folder and target.

```bash
git ls-remote receiver 'refs/heads/*' 'refs/tags/v1.0.0*'
git ls-remote partner 'refs/heads/feature/name-limit' 'refs/tags/v1.0.0*'
git --no-pager log --oneline v1.0.0..feature/name-limit
```

Before proceeding, check that GitHub has queued the required workflow on the pull request. Open the PR’s **Checks** tab and compare the candidate reported by the workflow with the current PR. A rerun on another branch does not qualify the PR. If a check is missing, keep the PR open and resolve the workflow event with the trainer before merging.

Keep the completed protected replay’s PRs, tags and release asset. Use the existing receiver and run-specific branches for the standard learner walkthrough.
