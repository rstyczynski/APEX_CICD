"""Render the single switchable lesson using the established local manual assets."""
from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent;project=root.parents[1]
subprocess.run(['pandoc',str(root/'sprint_E.29_user_manual.md'),'--from=markdown-smart','--to=html5','--standalone','--embed-resources','--resource-path='+str(root),'--section-divs','--toc','--toc-depth=2','--syntax-highlighting=zenburn','--css='+str(root/'sprint_E.29_user_manual.css'),'--include-before-body='+str(project/'docs/training/manual-index-link.html'),'--include-after-body='+str(project/'docs/training/manual-copy.html'),'--include-after-body='+str(root/'manual-mode.html'),'--include-after-body='+str(project/'docs/training/manual-chapter-links.html'),'--metadata=title=E.29 · APEX page transfer','--output='+str(root/'sprint_E.29_user_manual.html')],check=True)

page=root/'sprint_E.29_user_manual.html'
import re
rendered=re.sub(r'<header id="title-block-header">.*?</header>','',page.read_text(),flags=re.S)
rendered=rendered.replace('<head>', r'''<head>
  <base target="_blank">
  <script>
    if (location.protocol === 'file:') {
      document.documentElement.dataset.localPreview = '';
      document.addEventListener('DOMContentLoaded', () => {
        const currentApp = document.createElement('script');
        currentApp.src = '../../.local-apex/e29-preview-app.js';
        currentApp.onload = () => {
          const url = window.e29PreviewAppUrl;
          if (!/^http:\/\/127\.0\.0\.1:[0-9]{1,5}\/ords\/f\?p=[0-9]+:1$/.test(url)) return;
          document.querySelectorAll('a[data-e29-app]').forEach(link => {
            link.href = url;
            link.parentElement.hidden = false;
          });
          document.querySelectorAll('.e29-app-fallback').forEach(p => { p.hidden = true; });
        };
        document.head.append(currentApp);
      });
    }
  </script>
  <style>
    html:not([data-local-preview]) .local-preview,
    html[data-local-preview] .hosted-lesson { display: none; }
  </style>''', 1)
history=re.compile(r'<section id="version-history" class="level2">\n<h2>Version history</h2>\n<section[^>]*>\n<h3>([0-9.]+) · .*?</h3>.*?</section>\n</section>\n(?=</section>\n<style>)',re.S)
history_url='https://github.com/rstyczynski/APEX_CICD/blob/training/e29/walkthrough-v{version}/progress/E.29/sprint_E.29_lesson.md#version-history'
rendered,history_count=history.subn(lambda match: f'<footer id="version-history"><a href="{history_url.format(version=match[1])}">{match[1]}</a></footer>\n',rendered)
if history_count != 1:
    raise ValueError('Expected one version history section at the end of the lesson')
rendered=re.sub(r'<li><a href="#version-history" id="toc-version-history">Version\s+history</a></li>\n','',rendered)

page.write_text("\n".join(line.rstrip() for line in rendered.splitlines())+"\n")

# Keep the canonical presentation walkthrough self-contained and source-synchronized.
demo=root/'sprint_E.29_increment_demo.md'
intro=demo.read_text().split('\n## Complete end-to-end operating sequence\n')[0]
demo.write_text(intro+'\n## Complete end-to-end operating sequence\n\n'+(root/'sprint_E.29_user_manual.md').read_text())
