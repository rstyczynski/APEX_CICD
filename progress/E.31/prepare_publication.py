"""Copy only the current E.31 delivery into an isolated APEX_CICD worktree.

This prepares files only. Native Git staging, review, commit and push stay visible.
"""
from pathlib import Path
import argparse
import shutil
import re
import subprocess

ROOT=Path(subprocess.check_output(['git','rev-parse','--show-toplevel'],text=True).strip())

def section(data,start,end=None):
    value=data[data.index(start):]
    return value[:value.index(end)] if end and end in value else value

def replace_section(data, marker, content):
    start=data.index(marker)
    depth=len(marker.split()[0])
    match=re.search(r'^#{1,'+str(depth)+r'} ',data[start+len(marker):],re.M)
    end=start+len(marker)+match.start() if match else len(data)
    suffix=data[end:]
    return data[:start]+content.rstrip()+'\n'+('\n'+suffix.lstrip('\n') if suffix else '')

def append_once(target,marker,content):
    data=target.read_text()
    data=replace_section(data,marker,content) if marker in data else data.rstrip()+'\n\n'+content
    target.write_text(data.rstrip()+'\n')

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('worktree',type=Path);args=p.parse_args();dest=args.worktree.resolve()
    assert dest!=ROOT and (dest/'.git').is_file(), 'Select a separate Git worktree.'
    assert subprocess.check_output(['git','-C',str(dest),'remote','get-url','origin'],text=True).strip()=='https://github.com/rstyczynski/APEX_CICD.git'
    target=dest/'progress/E.31';target.mkdir(parents=True,exist_ok=True)
    shutil.copytree(ROOT/'progress/E.31',target,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__','*.waiting','node_modules'))
    trace=dest/'progress/backlog/PBI-136';trace.mkdir(parents=True,exist_ok=True)
    for link in (ROOT/'progress/backlog/PBI-136').iterdir():
        target=trace/link.name
        if target.is_symlink():
            if target.readlink()==link.readlink():continue
            target.unlink()
        assert not target.exists(), 'Refuse replacing a non-symlink traceability artifact'
        target.symlink_to(link.readlink())
    files=['scripts/apex-lab.py','scripts/apex-lab-common.sh','scripts/apex-install.sh','scripts/apex-images.env','scripts/apex-db-start.sh','scripts/apex-configure.sh','scripts/apex-ords-install.sh','scripts/apex-start.sh','scripts/apex-verify.sh','scripts/apex-db-verify.sql','scripts/cicd-walkthrough-apex-init.sh','scripts/apex-destroy.sh','docs/training/scripts/setup-apex-lab.sh','docs/training/scripts/provision-apex-workspace.py','docs/training/prerequisites.html','docs/training/prerequisites-version-history.md','tests/apex_lab.py','tests/apex_lab_live.py','tests/unit/test_apex_lab.sh','tests/integration/test_apex_lab.sh','tests/manifests/component_apex_lab.manifest','.agents/skills/rup-yolo-review/SKILL.md']
    for name in files:
        (dest/name).parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/name,dest/name)
    # Copy accepted PBI text verbatim, without publishing unrelated local backlog work.
    append_once(dest/'BACKLOG.md','### PBI-136.',section((ROOT/'BACKLOG.md').read_text(),'### PBI-136.','### PBI-137.'))
    append_once(dest/'PLAN.md','## Sprint E.31 ',section((ROOT/'PLAN.md').read_text(),'## Sprint E.31 '))
    board=(dest/'PROGRESS_BOARD.md').read_text();row=next(line for line in (ROOT/'PROGRESS_BOARD.md').read_text().splitlines() if line.startswith('| Sprint E.31 |'))
    if '| Sprint E.31 |' in board:
        board='\n'.join(row if line.startswith('| Sprint E.31 |') else line for line in board.splitlines())+'\n'
    else:board=board.rstrip()+'\n'+row+'\n'
    (dest/'PROGRESS_BOARD.md').write_text(board)
    for filename,marker in [('docs/architecture.md','## Foundation Podman stack lifecycle (E.31)'),('docs/test-profile.md','## Foundation Podman stack installer (E.31)')]:
        append_once(dest/filename,marker,section((ROOT/filename).read_text(),marker))
    srs=(dest/'docs/srs.md').read_text();content=section((ROOT/'docs/srs.md').read_text(),'### FR-26 ','## Quality requirements')
    if '### FR-26 ' in srs:srs=replace_section(srs,'### FR-26 ',content)
    else:srs=srs.replace('## Quality requirements',content+'## Quality requirements',1)
    (dest/'docs/srs.md').write_text(srs)
    readme=(dest/'README.md').read_text();content=section((ROOT/'README.md').read_text(),'## Sprint E.31 ','## Sprint E.30 ')
    if '## Sprint E.31 ' in readme:
        start=readme.index('## Sprint E.31 ');end=readme.find('\n## ',start+1)
        readme=readme[:start]+readme[end+1:] if end>=0 else readme[:start]
    first=readme.index('\n')+1;readme=readme[:first]+'\n'+content.rstrip()+'\n\n'+readme[first:].lstrip('\n');(dest/'README.md').write_text(readme)
    policy=(dest/'RUP_patch.md').read_text();content=section((ROOT/'RUP_patch.md').read_text(),'### P5.1 ','## P6.')
    if '### P5.1 ' not in policy:policy=policy.replace('## P6.',content+'## P6.',1)
    (dest/'RUP_patch.md').write_text(policy)
    attributes=(dest/'.gitattributes').read_text();marker='# E.31 retains actual native logs'
    if marker in attributes:attributes=attributes[:attributes.index(marker)]
    attributes=attributes.rstrip()+'\n\n'+section((ROOT/'.gitattributes').read_text(),marker);(dest/'.gitattributes').write_text(attributes)
    print('Prepared scoped E.31 files and existing accepted inputs. No Git staging, commit or push performed.')

if __name__=='__main__':main()
