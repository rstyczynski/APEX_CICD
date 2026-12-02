"""Actual runner refusal/forwarding and local policy contracts; no database setup."""
import json,os,shutil,subprocess,tempfile,unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from validation_manifest import validate,ROOT
class ManifestBoundary(unittest.TestCase):
 def test_entire_manifest_before_first_side_effect(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td);(root/'tests/unit').mkdir(parents=True);(root/'tests/manifests').mkdir()
   for name in ['run.sh','validation_manifest.py']:shutil.copy2(ROOT/'tests'/name,root/'tests'/name)
   marker=root/'side-effect';(root/'tests/unit/test_probe.sh').write_text('test_probe() { touch "'+str(marker)+'"; }\n')
   good='unit:test_probe.sh:test_probe\n'
   for bad in ['bad:entry','unit:../../evil.sh:test_x','unit:test_probe.sh:test_nope','unit:test_absent.sh:test_x','other:test_probe.sh:test_probe',good.strip()]:
    m=root/'tests/manifests/component_delivery.manifest';m.write_text(good+bad+'\n')
    r=subprocess.run(['bash','tests/run.sh','--unit'],cwd=root,text=True,capture_output=True)
    self.assertEqual(r.returncode,2,r.stdout+r.stderr);self.assertFalse(marker.exists());self.assertNotIn('RUN ',r.stdout)
   m.write_text(good)
   r=subprocess.run(['bash','tests/run.sh','--unit','--list'],cwd=root,text=True,capture_output=True);self.assertEqual(r.returncode,0,r.stderr);self.assertEqual(r.stdout,good);self.assertFalse(marker.exists())
   r=subprocess.run(['bash','tests/run.sh','--unit'],cwd=root,text=True,capture_output=True);self.assertEqual(r.returncode,0,r.stderr);self.assertTrue(marker.exists())
 def test_preflight_before_legacy_fixture(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td);(root/'tests/integration').mkdir(parents=True);(root/'tests/manifests').mkdir()
   for name in ['run.sh','validation_manifest.py']:shutil.copy2(ROOT/'tests'/name,root/'tests'/name)
   (root/'tests/integration/test_development.sh').write_text('test_IT11_isolation() { :; }\n')
   marker=root/'fixture-started';(root/'tests/legacy_regression.py').write_text('from pathlib import Path\nPath('+repr(str(marker))+').touch()\n')
   m=root/'tests/manifests/component_delivery.manifest';m.write_text('integration:test_development.sh:test_IT11_isolation\nintegration:INVALID:test_x\n')
   r=subprocess.run(['bash','tests/run.sh','--integration'],cwd=root,text=True,capture_output=True);self.assertEqual(r.returncode,2,r.stderr);self.assertFalse(marker.exists())
   m.write_text('integration:test_development.sh:test_IT11_isolation\n')
   r=subprocess.run(['bash','tests/run.sh','--integration'],cwd=root,text=True,capture_output=True);self.assertEqual(r.returncode,0,r.stderr);self.assertTrue(marker.exists())
 def test_early_source_and_policy_boundary(self):
  import time
  with tempfile.TemporaryDirectory() as td:
   folder=Path(td);candidate=folder/'candidate';repository=ROOT/'.local-apex/e22-repo'
   subprocess.run(['git','clone','--quiet',str(repository),str(candidate)],check=True)
   revision=subprocess.check_output(['git','-C',str(candidate),'rev-parse','HEAD'],text=True).strip()
   sentinel=folder/'admin-started';admin=folder/'admin.sh';admin.write_text('touch '+str(sentinel)+'\n');admin.chmod(0o700)
   env={**os.environ,'APXTEST_ROOT':str(candidate),'APXTEST_POLICY_COMMIT':revision,'APXTEST_ADMIN_COMMAND':json.dumps(['bash',str(admin)])};results=[]
   source=candidate/'fixtures/e5/api.sql';original=source.read_bytes()
   subprocess.run(['git','-C',str(candidate),'update-index','--assume-unchanged','fixtures/e5/api.sql'],check=True);source.write_bytes(original+b'\n-- hidden source defect\n')
   for name,expected in [('hidden-committed-source','Commit relevant'),('candidate-self-authorized-policy','independent approval')]:
    if name.startswith('candidate'):
     source.write_bytes(original);(candidate/'.testignore').write_text((candidate/'.testignore').read_text()+'untrusted/\n')
    started=time.perf_counter();r=subprocess.run(['node',str(ROOT/'sprint-work/E.22/bin/apxTest.cjs'),'run','--all','--out',str(folder/name)],env=env,text=True,capture_output=True)
    elapsed=time.perf_counter()-started;self.assertEqual(r.returncode,1,r.stdout+r.stderr);self.assertIn(expected,r.stderr);self.assertFalse(sentinel.exists());self.assertFalse((folder/name).exists())
    results.append(dict(case=name,seconds=elapsed,exit=r.returncode,adminStarted=False,evidenceCreated=False,diagnostic=r.stderr))
   (ROOT/'progress/E.22/tests/early-boundaries.json').write_text(json.dumps(results,indent=2)+'\n')
 def test_registered_manifests(self):
  for p in (ROOT/'tests/manifests').glob('*.manifest'):
   for level in {s.split(':')[0] for s in p.read_text().splitlines() if s and not s.startswith('#')}:
    self.assertTrue(validate(p,level),str(p))
 def test_local_policy_adapters_and_scope(self):
  policy=(ROOT/'RUPStrikesBack.patch/RUP_patch.md').read_text();self.assertIn('P15. Design validation for coverage and feedback cost',policy)
  for name in ['design-and-test','quality-and-wrap-up']:
   self.assertIn('validation-design.md',(ROOT/f'.agents/skills/rup-strikes-back/references/{name}.md').read_text())
  adapter=(ROOT/'.agents/skills/rup-strikes-back/references/validation-design.md').read_text()
  for term in ['source','trust','cost','repeat','fresh','coverage']:self.assertIn(term,adapter)
  plan=(ROOT/'PLAN.md').read_text().split('## Sprint E.22',1)[1];self.assertIn('Regression scope: e22_validation',plan);self.assertIn('Regression: smoke, unit, integration',plan)
  r=subprocess.run(['git','diff','--exit-code','HEAD','--','RUPStrikesBack'],cwd=ROOT,capture_output=True);self.assertEqual(r.returncode,0)
if __name__=='__main__':unittest.main()
