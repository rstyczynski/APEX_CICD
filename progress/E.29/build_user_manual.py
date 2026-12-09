"""Render the single switchable lesson using the established local manual assets."""
from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent;project=root.parents[1]
subprocess.run(['pandoc',str(root/'sprint_E.29_user_manual.md'),'--from=markdown-smart','--to=html5','--standalone','--embed-resources','--resource-path='+str(root),'--section-divs','--toc','--toc-depth=2','--syntax-highlighting=zenburn','--css='+str(root/'sprint_E.29_user_manual.css'),'--include-before-body='+str(project/'docs/training/manual-index-link.html'),'--include-after-body='+str(project/'docs/training/manual-copy.html'),'--include-after-body='+str(root/'manual-mode.html'),'--include-after-body='+str(project/'docs/training/manual-chapter-links.html'),'--metadata=title=E.29 · APEX page transfer and migration','--output='+str(root/'sprint_E.29_user_manual.html')],check=True)

page=root/'sprint_E.29_user_manual.html'
import re
page.write_text(re.sub(r'<header id="title-block-header">.*?</header>','',page.read_text(),flags=re.S))

page.write_text("\n".join(line.rstrip() for line in page.read_text().splitlines())+"\n")

# Keep the canonical presentation walkthrough self-contained and source-synchronized.
demo=root/'sprint_E.29_increment_demo.md'
intro=demo.read_text().split('\n## Complete end-to-end operating sequence\n')[0]
demo.write_text(intro+'\n## Complete end-to-end operating sequence\n\n'+(root/'sprint_E.29_user_manual.md').read_text())
