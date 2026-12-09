"""Run one explicitly expected interrupted transaction and require its refusal receipt."""
import argparse,sys
from pathlib import Path
from native import invoke
p=argparse.ArgumentParser();p.add_argument('component',choices=['hello','world']);p.add_argument('--log',type=Path);a=p.parse_args()
root=Path(__file__).resolve().parents[2];log=a.log or root/f'progress/E.30/tests/migration-{a.component}-interruption.log'
try:invoke(root/'.local-apex/e30/regression-foundation',(root/f'progress/E.29/tests/{a.component}-interrupt.sql').read_text(),log,'e30_migration')
except RuntimeError:
 s=log.read_text();assert 'E29_EXPECTED_'+a.component.upper()+'_INTERRUPTION' in s and 'ORA-' not in s
 print('PASS: expected interrupted transaction refused completion; rollback assertion remains separate')
else:raise RuntimeError('Expected interruption did not refuse completion')
