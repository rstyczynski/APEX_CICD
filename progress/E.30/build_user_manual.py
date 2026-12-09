"""Render the single switchable E.30 lesson and append synchronized executable SQL references."""
from pathlib import Path
import subprocess,shutil,re
r=Path(__file__).parent;project=r.parents[1];m=r/'sprint_E.30_user_manual.md'

def normalize_html(path):
 path.write_text('\n'.join(line.rstrip() for line in path.read_text().splitlines())+'\n')

s=m.read_text().split('\n<!-- GENERATED EXECUTION SOURCE -->')[0]
s+='\n<!-- GENERATED EXECUTION SOURCE -->\n\n'
def source(path):
 p=project/path
 return f'\n### Source: {p.name}\n\nThis is the complete executed SQL file `{path}`. Native SQLcl exits here terminate its child session, never the outer terminal.\n\n```sql\n'+p.read_text().rstrip()+'\n```\n'
def native_command(sql, repo, log, role):
 return f'python3 sprint-work/E.30/native.py {repo} {sql} "$E30_RUN/logs/{log}" --role {role}'

def call(sql, repo, log, role):
 return f'\nRun the displayed SQL as `{role}`. Inspect the result before continuing.\n\n```bash\n{native_command(sql, repo, log, role)}\n```\n'

def deploy(repo, archive, mapping, role, log):
 return (native_command('progress/E.30/tests/deploy.sql', '.local-apex/e30/'+repo, log, role)
         + f' --sql-argument "$E30_ROOT/progress/E.30/tests/{mapping}-mapping.properties"'
         + f' --sql-argument "$E30_ROOT/.local-apex/e30/downloaded/{archive}"')

def provision(profile, role, mapping):
 baseline = deploy('native-baseline', 'baseline/e29-baseline-bug69-1.1.4.zip', mapping, role, f'{mapping}-baseline.log')
 return f"""
Provision only the selected target in this shell. The E.29 preparation helper
checks the schema, application ID and workspace, then writes this run’s role
input. Native PROJECT installs the verified baseline using the corresponding
mapping. Read the [provisioning SQL in E.29](../E.29/sprint_E.29_user_manual.html#prepare-a-fresh-oracle-and-apex-training-target).

```bash
export E29_TRANSIENT_INPUT="$E30_RUN/{mapping}.json"
python3 sprint-work/E.29/prepare_replay.py {profile}
{baseline}
```
"""

s+='## Native deployment mappings and SQL\n\n<div id="native-deployment-mapping-and-package-identity" class="chapter-anchor-alias" aria-hidden="true"></div>\n\nThe two mappings select different training owners and application IDs. Native PROJECT applies each verified ZIP using the selected mapping. The complete generic SQL and both mappings are shown here before their use.\n'
for mapping in ('patch','migration'):
 path=project/'progress/E.30/tests'/f'{mapping}-mapping.properties'
 s+=f'\n### {path.name}\n\n```properties\n'+path.read_text().rstrip()+'\n```\n'
s+=source('progress/E.30/tests/deploy.sql')
s+='## Fresh patch and minor replay\n\n<div id="native-patch-source-and-observed-deployment" class="chapter-anchor-alias" aria-hidden="true"></div>\n'
s+=provision('e30-patch','e30_patch','patch')
path='progress/E.30/tests/patch-preserve.sql'
s+='\nOpen app 830001 and observe **Create greeting** and the original **Hello World** row. Save the original history and both configurations before the update. These one-time snapshots define the comparisons after both releases.\n'
s+=source(path)+call(path,'.local-apex/e30/native-baseline','patch-preserve-before.log','e30_patch')
s+='\nDeploy the verified patch package with the displayed patch mapping and SQL.\n\n```bash\n'+deploy('patch-release','patch/e30-patch-bug69-1.2.2.zip','patch','e30_patch','native-patch-candidate-deploy.log')+'\n```\n'
path='progress/E.30/tests/patch-choices.sql'
s+='\nPrepare the optional entries once without changing the configured defaults.\n'
s+=source(path)+call(path,'.local-apex/e30/patch-release','patch-choices.log','e30_patch')
s+='\nFollow [the application walkthrough](#observe-the-actual-application-and-saved-greeting) in app 830001. Submit **Hello E30 World release** once and refresh Greeting history. Then run the read-only check below.\n'
path='progress/E.30/tests/patch-browser-readback.sql'
s+=source(path)+call(path,'.local-apex/e30/patch-release','patch-browser-readback.log','e30_patch')
s+='\n### Deploy and verify the minor\n\n<div id="native-minor-source-and-boundaries" class="chapter-anchor-alias" aria-hidden="true"></div>\n\nApply the verified minor ZIP to the same patch target. Native PROJECT installs the prerequisite and dependent formatter. Check the 80/81 character boundary, original and browser history, and both configurations.\n\n```bash\n'+deploy('minor-release','minor/e30-minor-bug69-1.3.1.zip','patch','e30_patch','native-minor-candidate-deploy.log')+'\n```\n'
path='progress/E.30/tests/minor-readback.sql'
s+=source(path)+call(path,'.local-apex/e30/minor-release','minor-readback.log','e30_patch')
s+='\nRun [target cleanup](#run-target-cleanup) after the minor check before provisioning the migration target. Keep the verified downloads for the migration.\n'
s+='\n## Fresh migration regression SQL in execution order\n\nUse the already verified E.29 baseline, Foundation, Hello and World packages. Run the independent maintenance windows in order. A background SQLcl invocation sends traffic during each native deployment. The checks require completion of both processes and pre- and post-cutover samples in each consumer window.\n'
s+=provision('e30-migration','e30_migration','migration')
sequence=[('progress/E.30/tests/migration-prepare.sql','native-baseline','migration-prepare.log'),('progress/E.29/tests/qualified-foundation-traffic.sql','native-baseline','migration-foundation-traffic.log'),('progress/E.29/tests/qualified-foundation-observe.sql','regression-foundation','migration-foundation-observe.log'),('progress/E.29/tests/qualified-typed-params.sql','regression-foundation','migration-typed-params.log'),('progress/E.29/tests/hello-window-start.sql','regression-foundation','migration-hello-window-start.log'),('progress/E.29/tests/hello-interrupt.sql','regression-foundation','migration-hello-interruption.log'),('progress/E.29/tests/hello-recovery.sql','regression-foundation','migration-hello-rollback.log'),('progress/E.29/tests/traffic-during-hello.sql','regression-foundation','migration-hello-traffic.log'),('progress/E.29/tests/traffic-native-hello.sql','regression-foundation','migration-native-hello-traffic.log'),('progress/E.30/tests/migration-mixed-world-window.sql','regression-hello','migration-mixed-world-window.log'),('progress/E.29/tests/world-interrupt.sql','regression-foundation','migration-world-interruption.log'),('progress/E.29/tests/world-recovery.sql','regression-hello','migration-world-rollback.log'),('progress/E.29/tests/traffic-during-world.sql','regression-hello','migration-world-traffic.log'),('progress/E.29/tests/traffic-native-world.sql','regression-hello','migration-native-world-traffic.log'),('progress/E.29/tests/qualified-final-preservation.sql','regression-world','migration-final-preservation.log'),('progress/E.29/tests/qualified-repeat-observe.sql','regression-world','migration-repeat-preservation.log')]
for path,repo,log in sequence:
 s+=source(path)
 if path.endswith('-interrupt.sql'):
  component='hello' if 'hello-' in path else 'world'
  s+=f'''\nThe child SQLcl invocation must exit with its intentional interruption marker. Then run the independent rollback assertion.\n\n```bash
python3 sprint-work/E.30/expected_interrupt.py {component} --log "$E30_RUN/logs/{log}"
```\n'''
 elif path.endswith(('qualified-foundation-traffic.sql','traffic-native-hello.sql','traffic-native-world.sql')):
  kind='foundation' if 'foundation' in path else ('hello' if 'hello' in path else 'world')
  archive={'foundation':'e29-foundation-bug69-2.0.2.zip','hello':'e29-hello-bug69-2.0.1.zip','world':'e29-world-bug69-2.0.3.zip'}[kind]
  traffic=native_command(path,'.local-apex/e30/'+repo,log,'e30_migration')
  delivery=deploy('regression-'+kind,f'{kind}/{archive}','migration','e30_migration',f'migration-{kind}-deploy.log')
  overlap=''
  if kind!='foundation':
   consumer={'hello':'World','world':'Hello'}[kind]
   overlap=(f"  grep -Eq '^NATIVE_OVERLAP:{consumer}:[0-9]+:1:1[.]1[.]0:' \"$E30_RUN/logs/{log}\"\n"
            f"  grep -Eq '^NATIVE_OVERLAP:{consumer}:[0-9]+:0:2[.]0[.]0:' \"$E30_RUN/logs/{log}\"\n")
  s+=f'''
### Run traffic during the native {kind} deployment

Start the displayed SQL in a background SQLcl invocation. In parallel use
PROJECT and the displayed migration mapping to apply the verified {kind}
archive. Join the traffic process before continuing. Inspect both logs on failure.

```bash
(
  set -e
  {traffic} &
  traffic_pid=$!
  deploy_status=0
  {delivery} || deploy_status=$?
  wait "$traffic_pid"
  test "$deploy_status" -eq 0
{overlap})
```
'''
 else:
  s+=call(path,'.local-apex/e30/'+repo,log,'e30_migration')
 if path.endswith('qualified-final-preservation.sql'):
  repeat=deploy('regression-world','world/e29-world-bug69-2.0.3.zip','migration','e30_migration','migration-world-repeat-deploy.log')
  s+=f'''\nRepeat only the already installed World package. Require zero changesets before the repeat observation.\n\n```bash
{repeat}
grep -Eq '^Run:[[:space:]]+0$' "$E30_RUN/logs/migration-world-repeat-deploy.log"
```\n'''
s+='## Complete receiving fixture SQL\n\nThe real Oracle fixture is a separate contract probe. The helper copies current files into a unique container directory, creates one non-authenticating disposable schema, runs the SQL assertions and removes its temporary directory and the schema it created. This does not deploy an APEX app. The 1.x fixture uses legacy_write; the corrected 2.x fixture uses template_write and explicitly rejects an invalid template. All common and line-specific SQL appears below before the invocation.\n'
for line in [1,2]:
 s+=f'\n### Fixture line {line}\n\n'
 folder=project/f'.local-apex/e30/foundation{line}'
 for part in ['sql','tests']:
  for p in sorted((folder/part).glob('*.sql')):
   s+='\n#### '+part+'/'+p.name+'\n\n```sql\n'+p.read_text().rstrip()+'\n```\n'
 s+=f'''\n### Explain the line {line} fixture invocation\n\nThe helper preserves the displayed fixture bodies and substitutes only its owned disposable schema name in ci.sql. Oracle exceptions fail acceptance. The independent database session checks preserved baseline/configuration, injected transaction rollback and selected formatter boundaries. After success, inspect its PASS markers and cleanup log.\n\n```bash\npython3 sprint-work/E.30/run_fixture.py .local-apex/e30/foundation{line} --line {line}\n```\n'''
s+='\n'+(r/'sprint_E.30_cleanup.md').read_text()+'\n'+(r/'sprint_E.30_version_history.md').read_text()
m.write_text('\n'.join(x.rstrip() for x in s.splitlines()).rstrip()+'\n')
# E.30 owns its reviewed local assets; rebuilding must not consume modified prior-sprint files.
css=r/'sprint_E.30_user_manual.css';assert css.exists()
subprocess.run(['pandoc',str(m),'--from=markdown-smart','--to=html5','--standalone','--section-divs','--toc','--toc-depth=2','--syntax-highlighting=zenburn','--css=sprint_E.30_user_manual.css','--include-before-body='+str(project/'docs/training/manual-index-link.html'),'--include-after-body='+str(r/'manual-copy.html'),'--include-after-body='+str(r/'manual-mode.html'),'--metadata=title=Partner branches and releases','--output='+str(r/'sprint_E.30_user_manual.html')],check=True)
p=r/'sprint_E.30_user_manual.html';p.write_text(re.sub(r'<header id="title-block-header">.*?</header>','',p.read_text(),flags=re.S))
normalize_html(p)
print('Built synchronized E.30 Markdown and switchable offline HTML')

# Keep the corrected local authoring sequence available in the same reading format.
author=r/'sprint_E.30_author_replay.md'
if author.exists():
 subprocess.run(['pandoc',str(author),'--from=markdown-smart','--to=html5','--standalone','--embed-resources','--toc','--toc-depth=3','--syntax-highlighting=zenburn','--css='+str(css),'--metadata=title=E.30 local Podman authoring replay','--output='+str(r/'sprint_E.30_author_replay.html')],check=True)

if author.exists():
 normalize_html(r/'sprint_E.30_author_replay.html')
