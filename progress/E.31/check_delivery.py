"""Validate the E.31 local delivery set; visual/native results require separate evidence."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import re

ROOT = Path(__file__).resolve().parent


class Links(HTMLParser):
    def __init__(self): super().__init__(); self.links = []; self.ids = set()
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if 'id' in d: self.ids.add(d['id'])
        for k in ('href', 'src'):
            if k in d: self.links.append(d[k])


def main():
    required = ['sprint_E.31_user_manual.md', 'sprint_E.31_increment_demo.md', 'sprint_E.31_increment_demo.pptx',
                'sprint_E.31_handover.md', 'screenshots/index.html', 'screenshots/captures.json', 'chat/index.md', 'chat/index.html']
    for relative in required: assert (ROOT / relative).is_file(), 'Missing delivery: ' + relative
    count = 0
    for page in [ROOT / 'screenshots/index.html', *(ROOT / 'chat').glob('*.html')]:
        doc = Links(); doc.feed(page.read_text())
        for raw in doc.links:
            parsed = urlsplit(raw)
            if parsed.scheme or parsed.netloc: continue
            target = page.parent / unquote(parsed.path) if parsed.path else page
            assert target.exists(), str(page.relative_to(ROOT)) + ': missing local target ' + raw
            if parsed.fragment and target.suffix == '.html':
                other = Links(); other.feed(target.read_text())
                assert unquote(parsed.fragment) in other.ids, 'Missing anchor: ' + raw
            count += 1
    captures = json.loads((ROOT / 'screenshots/captures.json').read_text())
    if not captures:
        gap=ROOT/'screenshots/capture-gap.md'
        assert gap.is_file() and 'browser access host' in gap.read_text().lower(), 'Missing truthful capture-unavailability record.'
        assert 'Application captures pending' in (ROOT/'screenshots/index.html').read_text(), 'Gallery must expose the capture gap.'
    for capture in captures:
        assert (ROOT / 'screenshots' / capture['file']).is_file()
        for key in ('interaction', 'observed', 'requirements', 'evidence'): assert capture.get(key), 'Incomplete screenshot index'
    manifest = json.loads((ROOT / 'chat/snapshots.json').read_text())
    assert manifest and all('coverage' in s for s in manifest)
    for s in manifest:
        for suffix in ('.md', '.html', '-tools.md', '-tools.html', '.jsonl'):
            assert (ROOT / 'chat' / (s['base'] + suffix)).is_file()
    for file in ('sprint_E.31_user_manual.md', 'sprint_E.31_increment_demo.md'):
        data = (ROOT / file).read_text()
        for block in re.findall(r'```(?:bash|sh)\n(.*?)```', data, re.S):
            assert not re.search(r'(?m)^\s*exit(?:\s|$)', block), 'Terminal-closing exit in walkthrough'
    print('IT-2 STRUCTURAL PASS: ' + str(count) + ' local HTML links/anchors, screenshot metadata or explicit availability gap, and readable archive pairs. Visual inspection is separately recorded in the handover.')


if __name__ == '__main__': main()
