test_apexlang_output_contracts() {
  node --test progress/E.24/validation-source/support/checks.test.cjs
}

test_apexlang_selection_contracts() {
  APXTEST_CORE_ROOT="$PWD/sprint-work/E.22" node --test progress/E.24/validation-source/qualification/native-selection.test.cjs
}
