test_apexlang_source() {
  node --check sprint-work/E.24/support/checks.cjs
  node --check sprint-work/E.24/support/checks.test.cjs
  python3 -m py_compile progress/E.24/native_sqlcl.py progress/E.24/prepare_owner.py progress/E.24/prepare_target.py progress/E.24/build_gallery.py
  actionlint sprint-work/E.24/.github/workflows/native.yml
}
