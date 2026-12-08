"""Keep the complete displayed SQL synchronized with actual experiment inputs."""
from pathlib import Path
import re
root=Path(__file__).resolve().parent;project=root.parents[1]
s=(root/'sprint_E.29_lesson.md').read_text()
def replace(m):
 p=(root/'tests'/m[2]) if m[1]=='SQL' else (project/'sprint-work/E.29'/m[2])
 return '```sql\n'+p.read_text().rstrip()+'\n```'
s=re.sub(r'\{\{(SQL|PROJECT_SQL):([^}]+)\}\}',replace,s)
(root/'sprint_E.29_user_manual.md').write_text(s)
