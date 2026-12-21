"""Generate the GitHub design review page and verify source coverage."""
import re
import sys
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
prd = (root / 'docs/prd.md').read_text()
tasks = prd.split('### Learner task sheet')[1].split('### Private scoring')[0]
points = re.findall(r'^\| ([RWGS]\d+) \| .*? \| (\d+) \|', tasks, re.M)
if sorted(k for k, _ in points) != sorted(f'{c}{i}' for c in 'RWGS' for i in range(1, 7)):
    sys.exit('Expected six tasks per skill group')
if sum(int(p) for _, p in points) != 62:
    sys.exit('Check pilot points against the PRD total')

with ZipFile(root / 'docs/stories.docx') as source:
    doc = ElementTree.fromstring(source.read('word/document.xml'))
lines = [''.join(t.text or '' for t in p.findall('.//{*}t'))
         for p in doc.findall('.//{*}p')]
lines = [s for s in lines if s.strip()]
out = ['# Screen catalogue', '', 'From the [illustrated stories](../docs/stories.docx). '
       'IDs here belong to the story document. See the [delivery plan](../docs/plan.md) for PRD mappings.', '']
seen = set()
for i in range(1, 14):
    key = f'{i:02}'
    title, = [s for s in lines if s.startswith(key + '  ')][-1:]
    start = len(lines) - lines[::-1].index(title)
    description, controls, heading, *stories = lines[start:start+7]
    for ext in ('html', 'jpg'):
        if not (root / 'design' / f'{key}.{ext}').stat().st_size:
            sys.exit(f'Empty asset for {key}')
    out.extend([f'## {title}', '', description, '', f'[HTML source]({key}.html) · {controls}',
                '', f'![{title}]({key}.jpg)', ''])
    for story, check in zip(stories[::2], stories[1::2]):
        code, detail = story.split('  ', 1)
        if code in seen or not check.startswith('Acceptance:'):
            sys.exit(f'Check story {code}')
        seen.add(code)
        out.extend([f'**{code}** {detail}', '', check, ''])
if len(seen) != 26:
    sys.exit('Expected 26 unique stories')
target = root / 'design/README.md'
content = '\n'.join(out)
if '--check' in sys.argv:
    if target.read_text() != content:
        sys.exit('Regenerate with python3 tools/catalog.py')
else:
    target.write_text(content)
print('Verified 13 screen pairs, 26 stories and 24 pilot tasks worth 62 points')
