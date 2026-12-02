test_replay_existing_contracts() {
  node --test .local-apex/e25-approved-controller/test/core.test.cjs .local-apex/e25-approved-controller/test/definitions.test.cjs .local-apex/e25-approved-controller/test/version.test.cjs .local-apex/e25-approved-controller/test/prepared-context.test.cjs .local-apex/e25-approved-controller/support/checks.test.cjs
}
