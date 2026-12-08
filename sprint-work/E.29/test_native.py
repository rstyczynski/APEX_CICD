from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from assert_native import check
import native


class ProjectPreflight(unittest.TestCase):
 def test_invalid_project_metadata_refuses_before_tool_or_credentials(self):
  cases = (
   (None, 'Missing SQLcl project metadata'),
   ('{', 'Cannot read SQLcl project version'),
   ('{"sqlcl": {}}', 'Cannot read SQLcl project version'),
   ('{"sqlcl": {"version": "26.1.0.0"}}', 'SQLcl metadata mismatch'),
  )
  for contents, message in cases:
   with self.subTest(contents=contents), TemporaryDirectory() as directory:
    project = Path(directory)
    if contents is not None:
     config = project / '.dbtools' / 'project.config.json'
     config.parent.mkdir()
     config.write_text(contents)
    with patch.object(native.subprocess, 'run') as run, patch.dict(native.os.environ, clear=True):
     with self.assertRaisesRegex(RuntimeError, message):
      native.invoke(project, 'prompt TEST', project / 'native.log')
     run.assert_not_called()
     self.assertFalse((project / 'native.log').exists())

 def test_matching_metadata_still_requires_qualified_build(self):
  with TemporaryDirectory() as directory:
   project = Path(directory)
   config = project / '.dbtools' / 'project.config.json'
   config.parent.mkdir()
   config.write_text('{"sqlcl": {"version": "25.4.1.0"}}')
   with patch.object(native.subprocess, 'run') as run, patch.dict(native.os.environ, clear=True):
    run.return_value.stdout = 'SQLcl: Release 25.4.1.0 Build 25.4.1.000.0000'
    with self.assertRaisesRegex(RuntimeError, 'Unqualified client identity'):
     native.invoke(project, 'prompt TEST', project / 'native.log')
    self.assertEqual(run.call_args.args[0], [str(native.TOOL), '-version'])
    run.assert_called_once()


class NativeRefusal(unittest.TestCase):
 def test_colored_zero_exit_failures(self):
  for s in ['\x1b[0;31mErrors: 1\x1b[0m','ERROR: protected branch','ORA-20302: version','Error starting at line 3','Migration failed','APEXlang Import Errors']:
   with self.subTest(s=s),self.assertRaises(ValueError):check(s)
 def test_successful_summary_and_source(self):
  self.assertIn('Errors: 0',check('Errors: 0\nWarnings: 0\nAll Apex applications match\nProcess completed successfully'))
if __name__=='__main__':unittest.main()
