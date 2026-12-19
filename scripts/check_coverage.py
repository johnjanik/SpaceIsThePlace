"""Check family and M1 Markdown registers and their reverse links. Requires Poppler."""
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
family_names = {}
for first in (1, 16, 31):
    name = f'FAMILIES_{first:02}_{first+14:02}'
    parts = (docs / (name + '.md')).read_text().split('\n## ')[1:]
    if len(parts) != 15:
        raise ValueError((name, 'expected 15 family sections'))
    for number, part in enumerate(parts, first):
        key = f'T{number:02}'
        match = re.match(rf'{key}\n\n\*\*(.+?)\*\* · MSC2020 (.+)\n', part)
        if not match or key in records:
            raise ValueError((name, key, 'missing, duplicate or out of order'))
        title, tags = match.groups()
        values = tags.split()
        if not values or len(values) != len(set(values)) or not set(values) <= codes:
            raise ValueError((key, tags, set(values) - codes))
        principles = re.findall(r'^\| (\w+) \| [^|\n]+ \|$', part, re.M)
        if principles != ['Principle', 'Structure', 'Symmetry', 'Dimension', 'Classification', 'Realization']:
            raise ValueError((key, principles))
        if re.findall(r'\*\*(G|T|Cn|Sch)\*\* [^\s*]', part) != ['G', 'T', 'Cn', 'Sch']:
            raise ValueError((key, 'language assessment missing'))
        family_names[key] = title
        records.add(key)
        used.update(values)
        assignments += len(values)
        links[key].append(f'[{key}]({name}.md#{key.lower()}) {tags}')

seen = set()
for line in ledger.splitlines():
    if not re.match(r'^\| [TOQX]\d', line):
        continue
    row = line.split('|')[1].strip()
    if row in seen:
        raise ValueError(row)
    if row in family_names and line.split('|')[2].strip().split(' — ')[0] != family_names[row]:
        raise ValueError((row, 'family title mismatch'))
    seen.add(row)
    if row in links:
        expected = '🔍 ' + ' · '.join(links[row])
        if line.split('|')[-3].strip() != expected:
            raise ValueError((row, expected))
    elif re.search(r'\]\((FOUNDATIONS|DIMENSIONS|ARITHMETIC|FAMILIES_\d+_\d+)\.md', line):
        raise ValueError(('stale link', row))
if links.keys() - seen or len(seen) < 795:
    raise ValueError((links.keys() - seen, len(seen)))
print(f'{len(records)} records, {assignments} assignments, {len(used)} distinct MSC2020 codes')
print(f'{len(links)} of {len(seen)} intake rows linked, {len(seen)-len(links)} untouched')
