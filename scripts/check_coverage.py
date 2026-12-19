"""Check M1 Markdown registers and their reverse links. Requires Poppler."""
from collections import defaultdict
from pathlib import Path
import re
import subprocess

docs = Path(__file__).resolve().parents[1] / 'docs'
pdf = docs / 'msc2020_mathematics_subject_classification_system.pdf'
source = subprocess.check_output(['pdftotext', '-layout', pdf, '-'], encoding='utf8')
codes = set(re.findall(r'(?m)^\s*(\d\d[A-Z]\d\d)\s', source))
links = defaultdict(list)
records = set()
used = set()
assignments = 0
for name in ('FOUNDATIONS', 'DIMENSIONS', 'ARITHMETIC'):
    for line in (docs / (name + '.md')).read_text().splitlines():
        if not line.startswith('|') or line.startswith(('| ID |', '|---')):
            continue
        fields = [v.strip() for v in line.strip('|').split('|')]
        key, rows, tags = fields[:3]
        if len(fields) != 8 or not all(fields) or not re.fullmatch('[A-Z][0-9]{2}', key) or key in records:
            raise ValueError(line)
        records.add(key)
        for row in rows.split():
            links[row].append(f'[{key}]({name}.md) {tags}')
        if len(set(tags.split())) != len(tags.split()) or not set(tags.split()) <= codes:
            raise ValueError((key, tags, set(tags.split()) - codes))
        used.update(tags.split())
        assignments += len(tags.split())

ledger = (docs / 'COVERAGE_MATRIX.md').read_text()
seen = set()
for line in ledger.splitlines():
    if not re.match(r'^\| [TOQX]\d', line):
        continue
    row = line.split('|')[1].strip()
    if row in seen:
        raise ValueError(row)
    seen.add(row)
    if row in links:
        expected = '🔍 ' + ' · '.join(links[row])
        if line.split('|')[-3].strip() != expected:
            raise ValueError((row, expected))
    elif '](FOUNDATIONS.md)' in line or '](DIMENSIONS.md)' in line or '](ARITHMETIC.md)' in line:
        raise ValueError(('stale link', row))
if links.keys() - seen or len(seen) < 795:
    raise ValueError((links.keys() - seen, len(seen)))
print(f'{len(records)} records, {assignments} assignments, {len(used)} distinct MSC2020 codes')
print(f'{len(links)} of {len(seen)} intake rows linked, {len(seen)-len(links)} untouched')
