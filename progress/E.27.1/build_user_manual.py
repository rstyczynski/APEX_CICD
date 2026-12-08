"""Publish both entry points and their Markdown companions from the shared lesson."""
from pathlib import Path
import re
import subprocess
import tempfile

root = Path(__file__).resolve().parent
assets = root.parents[1] / 'docs/training'
source = root / 'foundation-transfer-lesson.md'
lesson = source.read_text()
heading = lesson.splitlines()[0]
title = heading.removeprefix('# ').split(' {#', 1)[0]
with tempfile.TemporaryDirectory() as temp:
    html = Path(temp) / 'manual.html'
    subprocess.run([
        'pandoc', str(source), '--from=markdown-smart', '--to=html5',
        '--standalone', '--embed-resources', '--resource-path=' + str(root),
        '--section-divs', '--toc', '--toc-depth=3', '--syntax-highlighting=zenburn',
        '--css=' + str(root.parent / 'E.27/sprint_E.27_user_manual.css'),
        '--include-before-body=' + str(assets / 'manual-index-link.html'),
        '--include-after-body=' + str(assets / 'manual-copy.html'),
        '--include-after-body=' + str(assets / 'manual-mode.html'),
        '--include-after-body=' + str(assets / 'manual-chapter-links.html'),
        '--metadata=title=' + title, '--output=' + str(html),
    ], check=True)
    page = html.read_text().replace('<p><strong>Checkpoint:', '<p class="checkpoint"><strong>Checkpoint:')
for sprint, mode in [('E.27', 'cli'), ('E.27.1', 'vscode')]:
    folder = root.parent / sprint
    stem = 'sprint_' + sprint + '_user_manual'
    (folder / (stem + '.html')).write_text(page)
    markdown = re.sub(r'^::: \{\.(cli|vscode)\}\n\n(.*?)\n\n:::$',
                      lambda m: m[2] if m[1] == mode else '', lesson, flags=re.M | re.S)
    markdown = re.sub(r'\[(`[^`]+`)\]\{\.field-input\}', r'\1', markdown)
    markdown = markdown.replace('```{.sql .editor-input}', '```sql')
    markdown = re.sub(r'\n{3,}', '\n\n', markdown)
    markdown = markdown.replace(heading + '\n',
                                f'{heading}\n\n[Open the interactive manual]({stem}.html).\n', 1)
    (folder / (stem + '.md')).write_text(markdown)
