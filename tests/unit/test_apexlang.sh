test_apexlang_output_contracts() {
  node --test progress/E.24/validation-source/support/checks.test.cjs
}

test_apexlang_selection_contracts() {
  APXTEST_CORE_ROOT="$PWD/sprint-work/E.22" node --test progress/E.24/validation-source/qualification/native-selection.test.cjs
}

test_apexlang_prepared_contracts() {
  local controller
  controller=$(node tests/apexlang_source.cjs)
  node --test "$controller/test/prepared-context.test.cjs"
}

test_apexlang_existing_contracts() {
  local controller
  controller=$(node tests/apexlang_source.cjs)
  node --test "$controller/test/core.test.cjs" "$controller/test/definitions.test.cjs" "$controller/test/version.test.cjs"
}
