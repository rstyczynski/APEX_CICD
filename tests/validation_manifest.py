"""Validate complete manifest before shell execution; no fixture lifecycle logic."""
from pathlib import Path
import re,sys
ROOT=Path(__file__).resolve().parents[1]
LEVELS={'smoke','unit','integration'}
def validate(manifest,suite):
 if suite not in LEVELS:raise ValueError('Unknown suite: '+suite)
 entries=[];seen=set()
 for n,raw in enumerate(Path(manifest).read_text().splitlines(),1):
  line=raw.strip()
  if not line or line.startswith('#'):continue
  fields=line.split(':')
  if len(fields)!=3:raise ValueError(f'{manifest}:{n}: Expected suite:script:function')
  level,script,function=fields
  if level not in LEVELS or not re.fullmatch(r'test_[a-z_]+\.sh',script) or not re.fullmatch(r'test_[A-Za-z0-9_]+',function):raise ValueError(f'{manifest}:{n}: Invalid manifest entry')
  source=ROOT/'tests'/level/script
  if not source.is_file() or source.is_symlink() or source.resolve().parent!=(ROOT/'tests'/level).resolve():raise ValueError(f'{manifest}:{n}: Missing or unsafe test script: {script}')
  if not re.search(r'(?m)^'+re.escape(function)+r'\s*\(\s*\)\s*[{(]',source.read_text()):raise ValueError(f'{manifest}:{n}: Missing test function: {function}')
  if line in seen:raise ValueError(f'{manifest}:{n}: Duplicate test entry: {line}')
  seen.add(line)
  if level==suite:entries.append(line)
 if not entries:raise ValueError('No selected tests for '+suite)
 return entries
if __name__=='__main__':
 try:print('\n'.join(validate(sys.argv[2],sys.argv[1])))
 except (ValueError,OSError) as error:print('Manifest preflight refused: '+str(error),file=sys.stderr);sys.exit(2)
