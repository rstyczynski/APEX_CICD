import unittest
from assert_native import check
class NativeRefusal(unittest.TestCase):
 def test_colored_zero_exit_failures(self):
  for s in ['\x1b[0;31mErrors: 1\x1b[0m','ERROR: protected branch','ORA-20302: version','Error starting at line 3','Migration failed','APEXlang Import Errors']:
   with self.subTest(s=s),self.assertRaises(ValueError):check(s)
 def test_successful_summary_and_source(self):
  self.assertIn('Errors: 0',check('Errors: 0\nWarnings: 0\nAll Apex applications match\nProcess completed successfully'))
if __name__=='__main__':unittest.main()
