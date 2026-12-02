test_apexlang_real_behavior() {
  node tests/apexlang_real.cjs behavior
}

test_apexlang_real_freshness() {
  node tests/apexlang_real.cjs stale
}

test_apexlang_native_provenance() {
  node tests/apexlang_real.cjs native
}
