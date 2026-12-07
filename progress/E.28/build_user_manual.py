"""Render the single switchable lesson using the established local manual assets."""
from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent;project=root.parents[1]
subprocess.run(['pandoc',str(root/'sprint_E.28_user_manual.md'),'--from=markdown-smart','--to=html5','--standalone','--embed-resources','--resource-path='+str(root),'--section-divs','--toc','--toc-depth=2','--syntax-highlighting=zenburn','--css='+str(root/'sprint_E.28_user_manual.css'),'--include-after-body='+str(root/'manual-copy.html'),'--include-after-body='+str(root/'manual-mode.html'),'--metadata=title=Review Foundation transfers through receiving PRs','--output='+str(root/'sprint_E.28_user_manual.html')],check=True)

page=root/'sprint_E.28_user_manual.html'
import re
page.write_text(re.sub(r'<header id="title-block-header">.*?</header>','',page.read_text(),flags=re.S))

page.write_text("\n".join(line.rstrip() for line in page.read_text().splitlines())+"\n")
