#!/usr/bin/env python3
"""show.py K01 O05-003 T04 14D23 14D F01 E04 CLM-0077 tex:245-250   print the present text of the atlas by ID:
a review, an intake row, a family, an MSC code or code group, a register row, a live record, a claim, manuscript lines."""

import bisect, collections, json, re, sys, unicodedata
from plan import ROOT, msc

read = lambda path: (ROOT / path).read_text(encoding='utf8')
tex = read('docs/SpaceIsThePlace.tex').splitlines()
SECTIONS = {}
for page in sorted((ROOT / 'docs').glob('*_[0-9][0-9]_*.md')):
    if page.name.startswith(('FAMILIES', 'OBJECTS', 'CLASSIFIERS', 'SUPPLEMENTAL')):
        for part in page.read_text(encoding='utf8').split('\n## ')[1:]:
            SECTIONS[part.split('\n')[0].strip()] = f'docs/{page.name}\n## {part}'
ROWS = {g[1]: g[0] for g in re.finditer(r'(?m)^\| (T\d\d|[OQX]\d\d-\d{3}) \| .+$', read('docs/COVERAGE_MATRIX.md'))}
PARTS = collections.defaultdict(list)
for line in read('data/review/crosswalk.jsonl').splitlines():
    PARTS[json.loads(line)['parent']].append(line)


def plain(text):
    """Letters and digits only, so that a name is found across line breaks, markup and accents."""
    text = re.sub(r'\\(operatorname|mathrm|mathbb|mathcal|textbf|text|emph)', '', text)
    for a, b in zip('ℝℂℤℚ', 'RCZQ'):
        text = text.replace(a, b)
    text = unicodedata.normalize('NFKD', text.replace('ℓ', 'ell').replace('×', 'times'))
    return re.sub(r'[^A-Za-z0-9]+', '', text).lower()


def places(name):
    """Line spans of the manuscript that hold the name."""
    lines = [plain(line) for line in tex]
    starts = [0]
    for line in lines:
        starts.append(starts[-1] + len(line))
    whole, word, at = ''.join(lines), plain(name), -1
    while len(word) > 1 and (at := whole.find(word, at + 1)) >= 0:
        yield bisect.bisect_right(starts, at) - 1, bisect.bisect_right(starts, at + len(word) - 1) - 1


def show(key):
    if key in SECTIONS:
        return SECTIONS[key]
    if key in ROWS:
        spans = [] if key[0] in 'QT' else list(places(ROWS[key].split(' | ')[1]))
        return '\n'.join([ROWS[key], *PARTS[key], *(f'tex:{a + 1}-{b + 1} ' + ' / '.join(tex[a : b + 1]) for a, b in spans[:6])])
    if key.startswith('tex:'):
        a, _, b = key[4:].partition('-')
        return '\n'.join(f'{i}: {tex[i - 1]}' for i in range(int(a), int(b or a) + 1))
    if key.startswith('CLM-'):
        return next(
            (line for line in read('data/claims/claims.jsonl').splitlines() if json.loads(line)['id'] == key), f'{key}: unknown claim'
        )
    if re.fullmatch(r'\d\d(-[A-Z\d]{2}|[A-Z]xx|[A-Z]\d\d|[A-Z])?', key):
        return (
            '\n'.join(f'{code} {title}' for code, title in msc().items() if code.startswith(key.replace('xx', '')))
            or f'{key}: no code of MSC2020'
        )
    for name in ('FOUNDATIONS', 'DIMENSIONS', 'ARITHMETIC'):
        for line in read(f'docs/{name}.md').splitlines():
            if line.startswith(f'| {key} |'):
                return f'docs/{name}.md\n{line}'
    record = next((r for r in json.loads(read('data/entities/records.json'))['records'] if r['id'] == key), None)
    return json.dumps(record, ensure_ascii=False, indent=1) if record else f'{key}: unknown ID'


if __name__ == '__main__':
    for key in sys.argv[1:]:
        print(show(key), '-----', sep='\n')
