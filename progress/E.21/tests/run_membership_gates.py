"""Frozen-source ordered acceptance and complete regression for final membership fix."""
from pathlib import Path
import os,subprocess
root=Path(__file__).resolve().parents[3];env=os.environ.copy();env.update({'APXTEST_FIXTURE_REPO':str(root/'.local-apex/e21-membership-final'),'APXTEST_POLICY_COMMIT':'02f944c84562abd83023b600605015e2bcfaa91a','APXTEST_MATRIX_OUT':str(root/'progress/E.21/tests/membership-final-matrix'),'APXTEST_ADMIN_COMMAND':'["podman","--connection","apex-cicd","exec","-i","apex-db","sqlplus","-s","/ as sysdba"]','E16_RUN_ID':'45810907563','E17_RUN_ID':'45828709006','E18_RUN_IDS':'45846143379 45846150456 45848134832 45848140354','E19_NATIVE_RUN':'45874462191','E19_MATRIX_RUN':'45874631585','E19_TIMING_RUN':'45874775525','HOSTED_ORACLE_REPO':'rstyczynski/APEX_CICD_E.21_regression'})
started=False
for name,level,new in [('A1','smoke',True),('A2','unit',True),('A3','integration',True),('B1','smoke',False),('B2','unit',False),('B3','integration',False)]:
 if name==os.environ.get('E21_GATE_START','A1'):started=True
 if not started:continue
 args=['python3','progress/E.21/run_gate.py',name+'_'+level+'_membership_final','--'+level]
 if new:args+=['--new-only','progress/E.21/new_tests.manifest']
 subprocess.run(args,cwd=root,env=env,check=True)
