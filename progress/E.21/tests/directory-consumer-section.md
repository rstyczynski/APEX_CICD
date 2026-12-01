## Current release evidence replay — slides 37–40

Continue in the same Bash session after the first walkthrough. This uses the retained proposed-merge candidate and the authenticated reports shipped in this progress checkout. Expected origin values below were independently recorded from PR10 and the current main workflow before publication. The approved controller and signer workflow are different recorded Git states; neither is inferred from an untrusted manifest. The expected visible result is ACCEPT for complete authenticated e5/e6 evidence. An authenticated developer-only bulk dispatch has a different scope and does not authorize this PR.

```bash
E21_RELEASE_WORK=$(mktemp -d "${TMPDIR:-/tmp}/e21-release-consumer.XXXXXXXX")
git clone --quiet https://github.com/rstyczynski/APEX_CICD_E.21.git "$E21_RELEASE_WORK/candidate"
git -C "$E21_RELEASE_WORK/candidate" fetch origin refs/tags/e21-evidence-release-5bc61d27
git -C "$E21_RELEASE_WORK/candidate" switch --detach 5bc61d27fbcd86c56b000db6ed609a5441b6d026
export APXTEST_ROOT="$E21_RELEASE_WORK/candidate"
export APXTEST_POLICY_COMMIT=e79a355e42352f3b9a98b3a161ba5ebd96b4388b
export APXTEST_TRUST="$E21_PROGRESS_ROOT/progress/E.21/tests/directory-trust.json"
export APXTEST_EXPECTED_ORIGIN='{
 "repository":"rstyczynski/APEX_CICD_E.21",
 "workflow":".github/workflows/testing.yml",
 "controller":"e79a355e42352f3b9a98b3a161ba5ebd96b4388b",
 "run":"46755497213",
 "candidate":"5bc61d27fbcd86c56b000db6ed609a5441b6d026",
 "workflowSha":"3ddf56dc5fdcaae364d2732b42a3db4d9150ff33"
}'
node "$E21_CORRECTION_WORK/candidate/bin/apxTest.cjs" verify \
  --evidence "$E21_PROGRESS_ROOT/progress/E.21/tests/directory-release-authenticated/evidence.json" \
  --enforce --required e5,e6
```

The supported developer workflow was also exercised at this exact source:

```bash
gh workflow run testing.yml -R rstyczynski/APEX_CICD_E.21 \
  --ref fix/scoped-directory-inputs \
  -f candidate=e79a355e42352f3b9a98b3a161ba5ebd96b4388b \
  -f base=e79a355e42352f3b9a98b3a161ba5ebd96b4388b \
  -f mode=bulk -f correlation=e21-directory-manual-bulk
```

[Actual developer dispatch46753183637](https://github.com/rstyczynski/APEX_CICD_E.21/actions/runs/46753183637) passes native candidate and Testing; PR-only migration qualification is correctly skipped. The [current test record](sprint_E.21_tests.md) owns the final release outcome and command rehearsal receipt.

