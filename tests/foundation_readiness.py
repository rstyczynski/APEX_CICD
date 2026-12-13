"""Focused contract tests; doubles never establish native installation/readiness."""
from pathlib import Path
from unittest.mock import patch
import contextlib
import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('foundation',ROOT/'scripts/foundation.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)

def completed(out='',code=0): return subprocess.CompletedProcess([],code,out,'')

class Selection(unittest.TestCase):
 def test_explicit_and_unavailable_no_substitution(self):
  with patch.object(f,'brew_path',return_value='/brew'),patch.object(f,'invoke',return_value=completed(json.dumps({'formulae':[{'name':'git','versions':{'stable':'2.56.1'}}]}))):
   self.assertEqual(f.native_selection('git')['resolved'],'2.56.1')
   self.assertEqual(f.native_selection('git','2.56.1')['requested'],'2.56.1')
   with self.assertRaisesRegex(ValueError,'nothing was substituted'):f.native_selection('git','0.0.1')
 def test_unsupported_before_any_subprocess(self):
  with patch.object(f.platform,'system',return_value='Linux'),patch.object(f,'invoke') as call:
   with self.assertRaisesRegex(ValueError,'Unsupported platform'):f.main(['setup'])
   call.assert_not_called()
 def test_private_state_rejects_checkout_symlink_and_permissions(self):
  with tempfile.TemporaryDirectory(dir="/private/tmp") as d,patch.object(Path,'home',return_value=Path(d)):
   p=Path(d)/'state/config.json';f.save_private(p,{'version':1,'tools':{}});self.assertEqual(p.stat().st_mode&0o777,0o600)
   self.assertEqual(f.load_config(p)['tools'],{})
   p.chmod(0o644)
   with self.assertRaisesRegex(ValueError,'0600'):f.load_config(p)
   (Path(d)/'repo').mkdir();(Path(d)/'repo/.git').mkdir()
   with self.assertRaisesRegex(ValueError,'outside Git'):f.private_path(Path(d)/'repo/state')
   (Path(d)/'link').symlink_to(Path(d)/'state',target_is_directory=True)
   with self.assertRaisesRegex(ValueError,'symlinks'):f.private_path(Path(d)/'link/config.json')
 def test_override_and_safe_environment(self):
  self.assertEqual(f.assignments(['git=/opt/custom git'],'/absolute/path'),{'git':'/opt/custom git'})
  with self.assertRaises(ValueError):f.assignments(['git=relative'],'/absolute/path')
  with self.assertRaises(ValueError):f.assignments(['git=2','git=3'],'VERSION')
  env=f.runtime_env({'java':{'path':'/tmp/jdk/bin/java'},'sqlcl':{'path':'/tmp/sql cl/bin/sql'}})
  self.assertTrue(env['PATH'].startswith('/tmp/jdk/bin:/tmp/sql cl/bin'));self.assertEqual(env['JAVA_HOME'],str(Path('/tmp/jdk').resolve()))
 def test_metadata_authority_and_unknown_release(self):
  with tempfile.TemporaryDirectory(dir="/private/tmp") as d:
   p=Path(d)/'.dbtools';p.mkdir();cfg=p/'project.config.json';text='{"sqlcl":{"version":"25.4.2.0"}}\n';cfg.write_text(text)
   with patch.object(f,'invoke',side_effect=[completed(text),completed('a'*40)]):self.assertEqual(f.project_build(d,'git')[:2],('25.4.2.0','25.4.2.37.1654'))
   cfg.write_text('edited')
   with patch.object(f,'invoke',return_value=completed(text)):
    with self.assertRaisesRegex(ValueError,'differs'):f.project_build(d,'git')
 def test_setup_readiness_separation(self):
  with tempfile.TemporaryDirectory(dir="/private/tmp") as d,patch.object(Path,'home',return_value=Path(d)),patch.object(f.platform,'system',return_value='Darwin'),patch.object(f,'install') as install:
   with self.assertRaisesRegex(ValueError,'never installs'):f.main(['check','--config',str(Path(d)/'config'),'--select','sqlcl=25.4.1.022.0618'])
   install.assert_not_called()

 def test_export_refuses_shadowed_and_stale_selections(self):
  with tempfile.TemporaryDirectory(dir='/private/tmp') as d:
   a=Path(d)/'a';b=Path(d)/'b';a.mkdir();b.mkdir()
   for file in [a/'bash',a/'git',b/'git']:
    file.write_text('#!/bin/sh\n');file.chmod(0o755)
   with self.assertRaisesRegex(ValueError,'PATH cannot represent'):f.validate_handoff({'bash':{'path':str(a/'bash')},'git':{'path':str(b/'git')}})
   with self.assertRaisesRegex(ValueError,'stale'):f.validate_handoff({'git':{'path':str(b/'missing')}})
   self.assertTrue(f.validate_handoff({'git':{'path':str(b/'git')}})['PATH'].startswith(str(b)))

class Contracts(unittest.TestCase):
 def test_api_permission_and_git_transport_are_independent(self):
  r=f.report_base('check','/private/config');tools={'gh':{'path':'/gh'},'git':{'path':'/git'}}
  with patch.object(f,'invoke',side_effect=[completed('{"full_name":"owner/repo","permissions":{"pull":true,"push":false}}'),completed('',128)]):f.check_repositories(r,['owner/repo:read'],'review',tools,{})
  self.assertEqual([x['status'] for x in r['checks']],['passed','failed'])
  r=f.report_base('check','/private/config')
  with patch.object(f,'invoke',side_effect=[completed('{"full_name":"owner/repo","permissions":{"pull":true,"push":false}}'),completed('a'*40+'\tHEAD\n')]):f.check_repositories(r,['owner/repo:write'],'publish',tools,{})
  self.assertEqual([x['status'] for x in r['checks']],['failed','passed'])
 def test_limited_token_content_read_without_repository_role_flag(self):
  tools={'gh':{'path':'/gh'},'git':{'path':'/git'}}
  metadata=completed('{"full_name":"owner/repo","default_branch":"main","permissions":{"pull":false,"push":false}}')
  for ref,expected in [(completed(json.dumps({'ref':'refs/heads/main','object':{'sha':'a'*40}})),'passed'),(completed('{"ref":"refs/heads/other","object":{"sha":"bad"}}'),'failed'),(completed('',403),'failed'),*[(completed(json.dumps(value)),'failed') for value in [[],{'ref':'refs/heads/main','object':None},{'ref':'refs/heads/main','object':{'sha':42}},{'ref':'refs/heads/main','object':{'sha':'a'*41}}]]]:
   report=f.report_base('check','/private/config')
   with patch.object(f,'invoke',side_effect=[metadata,ref,completed('a'*40+'\tHEAD\n')]) as native:
    f.check_repositories(report,['owner/repo:read'],'review',tools,{})
    self.assertIn('/git/ref/heads/main',native.call_args_list[1].args[0][-1])
   self.assertEqual(report['checks'][0]['status'],expected);self.assertEqual(report['checks'][1]['status'],'passed')
 def test_review_requires_actual_pr_diff_and_check_access(self):
  tools={'gh':{'path':'/gh'}}
  for payloads,expected in [([completed(json.dumps({'number':1,'head':{'sha':'a'*40}})),completed('[{"filename":"readme.md"}]'),completed('{"total_count":0,"check_runs":[]}')],['passed','passed','passed']),([completed('',403),completed('',403)],['failed','failed','blocked']),([completed(json.dumps({'number':1,'head':{'sha':'a'*40}})),completed('[]'),completed('',403)],['passed','passed','failed'])]:
   report=f.report_base('check','/private/config')
   with patch.object(f,'invoke',side_effect=payloads):f.check_review(report,['owner/repo:read'],1,tools,{})
   self.assertEqual([x['status'] for x in report['checks']],expected)
  report=f.report_base('check','/private/config')
  with patch.object(f,'invoke') as call:f.check_review(report,['owner/repo:read'],None,tools,{});call.assert_not_called()
  self.assertEqual(report['checks'][0]['status'],'failed')
 def test_missing_dependencies_aggregate_not_pass(self):
  r=f.report_base('check','/private/config');f.probe_tools(r,{},['java','sqlcl','git']);self.assertEqual(len(r['checks']),3);self.assertTrue(all(c['status']=='failed' for c in r['checks']))
 def test_html_escape_and_historical_label(self):
  r=f.report_base('check','/private/config');r['ready']=False;f.add(r,'tools','sqlcl','failed','<script>alert(1)</script>','Use exact build')
  output=f.render_html(r,True);self.assertIn('&lt;script&gt;',output);self.assertNotIn('<script>',output);self.assertIn('Historical snapshot',output);self.assertIn('@media print',output);self.assertIn('window.print()',output)
 def test_no_html_and_regenerate_no_probe(self):
  with tempfile.TemporaryDirectory(dir="/private/tmp") as d:
   r=f.report_base('check','/private/config');f.add(r,'tools','git','passed','native observation')
   args=type('Args',(),{'output':str(Path(d)/'one'),'no_html':True})()
   with contextlib.redirect_stdout(io.StringIO()):self.assertEqual(f.finish(r,args),0)
   self.assertTrue((Path(d)/'one.json').exists());self.assertFalse((Path(d)/'one.html').exists())
   with patch.object(f.platform,'system',return_value='Darwin'),patch.object(f,'invoke') as call,contextlib.redirect_stdout(io.StringIO()):
    f.main(['report','--snapshot',str(Path(d)/'one.json'),'--html',str(Path(d)/'saved.html')]);call.assert_not_called()
   self.assertIn('Historical snapshot',(Path(d)/'saved.html').read_text())
 def test_crossed_endpoint_same_oracle_names(self):
  # Two real fixture records share Oracle names; both native-binding directions are exercised.
  records={'engine/lab/alpha':{'active':True,'db_port':1521,'http_port':8080},'engine/lab/beta':{'active':True,'db_port':1523,'http_port':8082}}
  cache=type('Cache',(),{'read':lambda s:{'stacks':records}})()
  lab=type('Lab',(),{'Cache':lambda s,p:cache,'names':lambda s,l,stack:{'container':[stack+'-db',stack+'-ords']}})()
  targets=[]
  for identity,record in records.items():
   targets.append({'password_file':'/private/cache','password_record':identity,'podman_connection':'engine','service':'//127.0.0.1:'+str(record['db_port'])+'/FREEPDB1','ords':'http://127.0.0.1:'+str(record['http_port'])+'/ords/','database':'FREE','pdb':'FREEPDB1'})
  def native(args,env):
   if args[-2:]==['config','list']:
    stack=args[4].split('-')[0]
    return completed('db.hostname '+stack+'-db\ndb.port 1521\ndb.servicename FREEPDB1\n')
   name=args[-1];stack=name.split('-')[0];record=records['engine/lab/'+stack];db=name.endswith('-db')
   obj={'Config':{'Labels':{'io.apex-cicd.lab':'lab','io.apex-cicd.stack':stack}},'State':{'Running':True},'NetworkSettings':{'Ports':{('1521/tcp' if db else '8080/tcp'):[{'HostIp':'127.0.0.1','HostPort':str(record['db_port' if db else 'http_port'])}]},'Networks':{stack:{'NetworkID':'native-'+stack}}}}
   return completed(json.dumps([obj]))
  with patch.object(f,'module_at',return_value=lab),patch.object(f,'invoke',side_effect=native) as calls:
   for target in targets:
    record,observed=f.instance_binding(target,{'podman':{'path':'/podman'}},{},machine='fixture-vm')
    self.assertIs(record,records[target['password_record']]);self.assertIn('actual loopback ports/pool match',observed)
   self.assertEqual(calls.call_count,6)
   calls.reset_mock()
   for index,target in enumerate(targets):
    crossed=dict(target,ords=targets[1-index]['ords'])
    with self.assertRaisesRegex(ValueError,'crossed instance'):f.instance_binding(crossed,{'podman':{'path':'/podman'}},{},machine='fixture-vm')
   calls.assert_not_called()
 def test_wrong_sqlcl_and_java_refusal_blocks_sql(self):
  args=type('Args',(),{'config':'/private/config','lesson':'E29','repo':['owner/repo:read'],'operation':'database','project':Path('/project'),'target':None})()
  def probe(r,t,n):r['tools']={'sqlcl':{'version':'26.3.2.0','build':'26.3.2.330.1443'},'java':{'build':'27+1'}};return {}
  with patch.object(f,'probe_tools',side_effect=probe),patch.object(f,'check_repositories'),patch.object(f,'project_build',return_value=('25.4.1.0','25.4.1.022.0618','a'*40)):
   r=f.check(args,{},{});self.assertEqual([c['status'] for c in r['checks']],['passed','passed','failed','failed','blocked']);self.assertIn('25.4.1.022.0618',r['checks'][2]['observed'])

 def test_explicit_unsupported_database_route_refuses(self):
  args=type('Args',(),{'config':'/private/config','lesson':'E27','operation':'database','project':None,'target':None})()
  with patch.object(f,'invoke') as call:
   report=f.check(args,{},{});call.assert_not_called();self.assertEqual(report['checks'][0]['status'],'failed')
   self.assertIn('not implemented',report['checks'][0]['observed'])
 def test_target_type_and_missing_credential_do_not_hide_http(self):
  existing=f.module_at('target_contract',ROOT/'docs/training/scripts/existing_target.py')
  with tempfile.TemporaryDirectory(dir='/private/tmp') as d,patch.object(Path,'home',return_value=Path(d)):
   base={'service':'//127.0.0.1:1521/FREEPDB1','ords':'http://127.0.0.1:65534/ords/','database':'FREE','pdb':'FREEPDB1','password_file':str(Path(d)/'absent.json'),'password_record':'engine/lab/alpha','podman_connection':'engine'}
   for change in [{},{'password_record':None},{'podman_connection':[]},{'password_file':42}]:
    p=Path(d)/('target-'+str(len(list(Path(d).glob('target-*'))))+'.json');f.save_private(p,base|change)
    r=f.report_base('check','/private/config');r['tools']['podman']={'version':'6.2.1'}
    with patch.object(f,'module_at',return_value=existing),patch.object(f,'machine_binding',return_value='engine'),patch.object(existing,'check_ords',side_effect=OSError('unreachable')) as http:
     f.target_read(r,p,{'podman':{'path':'/podman'}},{},False);http.assert_called_once()
    self.assertTrue(any(c['stage']=='http' and c['status']=='failed' for c in r['checks']))
    self.assertTrue(any(c['stage']=='oracle' and c['status']=='blocked' for c in r['checks']))
    self.assertIn('Readiness results',f.render_html(r))
 def test_permission_acceptance_rejects_api_outage(self):
  from foundation_readiness_assertions import permission_refusal
  outage={'ready':False,'checks':[{'stage':'github','status':'failed','observed':'API unavailable: permission or network'}, {'stage':'git','status':'passed','resource':'HTTPS owner/repo'}]}
  self.assertFalse(permission_refusal(outage,'owner/repo'))
  outage['checks'][0].update(api_response='success',repository='owner/repo',permission='write',granted=False)
  self.assertTrue(permission_refusal(outage,'owner/repo'))
  self.assertFalse(permission_refusal(outage,'other/repo'))
 def test_delivery_missing_anchors_and_archive_targets_fail(self):
  spec=importlib.util.spec_from_file_location('delivery',ROOT/'progress/E.32/check_delivery.py');delivery=importlib.util.module_from_spec(spec);spec.loader.exec_module(delivery)
  with tempfile.TemporaryDirectory(dir='/private/tmp') as d:
   p=Path(d);(p/'page.html').write_text('<h1 id="good">Page</h1><a href="#good">here</a>');self.assertEqual(delivery.check_links(p),1)
   (p/'page.html').write_text('<h1>Page</h1><a href="#good">here</a>')
   with self.assertRaisesRegex(AssertionError,'missing anchor'):delivery.check_links(p)
   (p/'page.html').write_text('<h1 id="good">Page</h1>');(p/'chat').mkdir();(p/'chat/index.html').write_text('<a href="missing.html">snapshot</a>')
   with self.assertRaisesRegex(AssertionError,'missing.html'):delivery.check_links(p)

if __name__=='__main__':
 suite=unittest.defaultTestLoader.loadTestsFromTestCase(Selection if sys.argv[1:] == ['selection'] else Contracts)
 sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
