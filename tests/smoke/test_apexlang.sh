test_apexlang_source() {
  node --check progress/E.24/validation-source/qualification/native-selection.test.cjs
  node --check progress/E.24/validation-source/support/checks.cjs
  node --check progress/E.24/validation-source/support/checks.test.cjs
  python3 -m py_compile progress/E.24/native_sqlcl.py progress/E.24/prepare_owner.py progress/E.24/prepare_target.py progress/E.24/build_gallery.py
  actionlint progress/E.24/validation-source/.github/workflows/native.yml
}
