"""Refuse known SQLcl failure diagnostics, including zero-exit native failures."""
import re,sys
from pathlib import Path
def check(value):
 value=re.sub(r'\x1b\[[0-9;]*m','',value)
 if re.search(r'(?im)^\s*(?:Errors:\s*[1-9]\d*|ERROR\b|ORA-\d{5}|PLS-\d{5}|SP2-|Error starting|Unknown command|Unknown option|Invalid argument)|(?:Migration failed|Verification failed|Export failed|Stage failed|Import Errors)',value):raise ValueError('Native failure diagnostic')
 return value
if __name__=='__main__':
 check(Path(sys.argv[1]).read_text())
