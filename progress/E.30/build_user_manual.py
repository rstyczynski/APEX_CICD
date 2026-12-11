"""Render the E.30 lesson from its authored Markdown and shared manual assets."""

from pathlib import Path
import re
import subprocess


lesson = Path(__file__).resolve().parent
project = lesson.parents[1]
source = (lesson / 'sprint_E.30_lesson.md').read_text()
check = (project / 'sprint-work/E.30/name-limit/check-release.sql').read_text().rstrip()
worksheet_check = '\n'.join(
    line for line in check.splitlines()
    if not line.startswith('whenever ') and line != 'exit success'
)
for placeholder, sql in {
    '{{CHECK_RELEASE_SQL}}': check,
    '{{CHECK_RELEASE_WORKSHEET_SQL}}': worksheet_check,
}.items():
    if source.count(placeholder) != 1:
        raise ValueError(f'Expected exactly one {placeholder} placeholder')
    source = source.replace(placeholder, sql)
for token, path in {
    'WORKSPACE_SQL': 'docs/training/scripts/provision-apex-workspace.sql',
    'CREATE_TARGET_SQL': 'progress/E.29/tests/create-training-target.sql',
    'CLEANUP_TARGET_SQL': 'docs/training/scripts/cleanup_target.sql',
}.items():
    sql = (project / path).read_text().rstrip()
    source = source.replace('{{' + token + '}}', f'```sql\n{sql}\n```')
history = (lesson / 'sprint_E.30_version_history.md').read_text()
version = re.search(r'^### (\d+\.\d+\.\d+) · ', history, re.M)[1]
history_url = (
    'https://github.com/rstyczynski/APEX_CICD/blob/main/'
    'progress/E.30/sprint_E.30_version_history.md#version-history'
)
markdown = lesson / 'sprint_E.30_user_manual.md'
markdown.write_text(
    source.rstrip()
    + f'\n\n<footer id="version-history"><a href="{history_url}">{version}</a></footer>\n'
)

page = lesson / 'sprint_E.30_user_manual.html'
shared = project / 'docs/training'
subprocess.run(
    [
        'pandoc', str(markdown), '--from=markdown-smart', '--to=html5',
        '--standalone', '--embed-resources', f'--resource-path={lesson}',
        '--section-divs', '--toc', '--toc-depth=2',
        '--syntax-highlighting=zenburn', '--metadata=title=Partner branches and releases',
        f'--css={lesson / "sprint_E.30_user_manual.css"}',
        f'--include-before-body={shared / "manual-index-link.html"}',
        f'--include-after-body={shared / "manual-copy.html"}',
        f'--include-after-body={lesson / "manual-mode.html"}',
        f'--output={page}',
    ],
    check=True,
)
rendered = re.sub(r'<header id="title-block-header">.*?</header>', '', page.read_text(), flags=re.S)
rendered = rendered.replace('<head>', '<head>\n  <base target="_blank">', 1)
page.write_text('\n'.join(line.rstrip() for line in rendered.splitlines()) + '\n')
