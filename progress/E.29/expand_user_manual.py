"""Keep the complete displayed SQL synchronized with actual experiment inputs."""
from pathlib import Path
import re
root=Path(__file__).resolve().parent;project=root.parents[1]
s=(root/'sprint_E.29_lesson.md').read_text()
def replace(m):
 directories = {
  'SQL': root/'tests',
  'PROJECT_SQL': project/'sprint-work/E.29',
  'TRAINING_SQL': project/'docs/training/scripts',
 }
 p=directories[m[1]]/m[2]
 return '```sql\n'+p.read_text().rstrip()+'\n```'
s=re.sub(r'\{\{(SQL|PROJECT_SQL|TRAINING_SQL):([^}]+)\}\}',replace,s)
(root/'sprint_E.29_user_manual.md').write_text(s)
