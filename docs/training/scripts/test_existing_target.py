import json
import os
from pathlib import Path
from subprocess import CompletedProcess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import existing_fixture
import existing_target


TARGET = {
    'service': '//127.0.0.1:11521/labpdb',
    'database': 'TRAININGDB',
    'pdb': 'LABPDB',
    'ords': 'http://127.0.0.1:18080/ords/',
}


class ExistingTargetTests(unittest.TestCase):
    def test_explicit_config_fails_closed(self):
        with TemporaryDirectory() as work:
            path = Path(work) / 'target.json'
            with patch.dict(os.environ, APEX_TRAINING_TARGET=str(path)):
                with self.assertRaises(SystemExit):
                    existing_target.configured_target()
                for target in (
                    {**TARGET, 'service': '//database.example:1521/labpdb'},
                    {**TARGET, 'pdb': 'CDB$ROOT'},
                    {**TARGET, 'ords': 'http://127.0.0.1:65536/ords/'},
                    {**TARGET, 'password': 'unexpected'},
                ):
                    path.write_text(json.dumps(target))
                    with self.subTest(target=target), self.assertRaises(SystemExit):
                        existing_target.configured_target()
                path.write_text(json.dumps(TARGET))
                self.assertEqual(existing_target.configured_target(), TARGET)

    def test_role_cannot_cross_between_targets_or_into_the_podman_route(self):
        existing_target.verify_binding(TARGET, {'existing_target': TARGET})
        existing_target.verify_binding(None, {})
        for selected, private in ((None, TARGET), (TARGET, None), ({**TARGET, 'pdb': 'OTHER'}, TARGET)):
            with self.subTest(selected=selected), self.assertRaises(SystemExit):
                existing_target.verify_binding(selected, {'existing_target': private})

    def test_identity_checks_precede_sql_and_errors_hide_passwords(self):
        account = {'user': 'EXERCISE', 'password': 'mock-secret'}

        def fake_sqlcl(args, **kwargs):
            script = Path(args[-1][1:])
            sql = script.read_text()
            self.assertEqual(script.stat().st_mode & 0o777, 0o600)
            self.assertNotIn(account['password'], ' '.join(args))
            self.assertIn('connect EXERCISE/"mock-secret"@//127.0.0.1:11521/labpdb', sql)
            for value in ('TRAININGDB', 'LABPDB', 'SESSION_USER'):
                self.assertLess(sql.index(value), sql.index('create table'))
            return CompletedProcess(args, 0, 'ORA-20440: wrong PDB mock-secret\nDONE\n', '')

        with patch.object(existing_target.subprocess, 'run', side_effect=fake_sqlcl):
            with self.assertRaises(SystemExit) as failure:
                existing_target.run_sql(('sql', {}), TARGET, account, 'create table sample(id number);', 'DONE')
        self.assertIn('ORA-20440', str(failure.exception))
        self.assertNotIn(account['password'], str(failure.exception))

    def test_fixture_refusal_still_cleans_its_own_schema(self):
        with TemporaryDirectory() as work:
            repo = Path(work)
            (repo / 'sql').mkdir()
            (repo / 'tests').mkdir()
            for name in ('sql/install.sql', 'tests/common.sql', 'tests/contract.sql', 'tests/transfer.sql'):
                (repo / name).touch()
            admin = {'user': 'SYS', 'password': 'example-only'}
            with (
                patch.object(existing_fixture, 'configured_target', return_value=TARGET),
                patch.object(existing_fixture, 'administrator', return_value=admin),
                patch.object(existing_fixture, 'qualified_sqlcl', return_value=('sql', {})),
                patch.object(existing_fixture.secrets, 'token_hex', return_value='012345abcdef'),
                patch.object(existing_fixture, 'run_sql', side_effect=['', '', SystemExit('fixture refused'), '']) as sql,
            ):
                with self.assertRaisesRegex(SystemExit, 'fixture refused'):
                    existing_fixture.main([str(repo), '--lesson', 'e28'])
            self.assertEqual(sql.call_args_list[2].args[2]['user'], 'FOUNDATION_FIX_012345ABCDEF')
            self.assertEqual(sql.call_args.args[3], 'drop user FOUNDATION_FIX_012345ABCDEF cascade;')

    def test_only_the_exercise_account_can_be_saved(self):
        account = {'user': 'EXERCISE', 'password': 'mock-secret'}
        connection = existing_target.connection_sql(TARGET, account, save_as='e29_target')
        self.assertIn('connect -save e29_target -savepwd EXERCISE/', connection)
        self.assertIn(TARGET['service'], connection)
        with self.assertRaises(SystemExit):
            existing_target.connection_sql(TARGET, {'user': 'SYS', 'password': 'mock-secret'},
                                           sysdba=True, save_as='e29_target')


if __name__ == '__main__':
    unittest.main()
