"""dossier.py [A01 ...]   write work/dossier/<batch>.md: open names, manuscript lines, open points, questions for the owner, and the review sections."""

import sys, re, collections
from plan import *

C = R / 'docs/review/charts'
tex = (R / 'docs/SpaceIsThePlace.tex').read_text(encoding='utf8').splitlines()
SEC = {}
for p in sorted((R / 'docs').glob('*_[0-9][0-9]_*.md')):
    if p.name.startswith(('FAMILIES', 'OBJECTS', 'CLASSIFIERS', 'SUPPLEMENTAL')):
        for part in p.read_text(encoding='utf8').split('\n## ')[1:]:
            k = part.split('\n')[0]
            SEC[k] = (p.stem, '## ' + part)
ROW = {}
for l in (R / 'docs/COVERAGE_MATRIX.md').read_text(encoding='utf8').splitlines():
    g = re.match(r'\| ([TOQX]\d\d(?:-\d{3})?) \| (.*?) \|', l)
    if g:
        ROW[g[1]] = (g[2], re.findall(r'\[(\w+)\]\([A-Z_0-9]+\.md', l))
strip = lambda s: re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', s)


def opens():
    """Every open point of the packets, once, with its plain text."""
    out = []
    for n in ('02b', '03b', '06', '07', '08', '09'):
        t = (C / f'r-{n}.md').read_text(encoding='utf8')
        t = t.split('\n## Open questions for a person')[1].split('\n## ')[0]
        out += [(n, strip(l[2:])) for l in t.splitlines() if l.startswith('- ')]
    return out


def lists():
    t = (C / 'r-09-lists.md').read_text(encoding='utf8')
    out = []
    for title in ('Names in the manuscript without a review', 'Statements without a source', 'Ambiguous names'):
        for l in t.split(f'\n## {title}\n')[1].split('\n## ')[0].splitlines():
            if l.startswith('| ') and not l.startswith(('| Owner', '|---')):
                c = [strip(x.strip()) for x in re.split(r'(?<!\\)\|', l)[1:-1]]
                out.append((title, c[1], c[2]))
    return out


def queue():
    out = []
    for l in (R / 'docs/review/REVIEW_QUEUE.md').read_text(encoding='utf8').splitlines():
        g = re.match(r'\| <a id="([\w-]+)"></a>', l)
        if g:
            out.append((g[1], strip(' | '.join(x.strip() for x in re.split(r'(?<!\\)\|', l)[2:-2]))))
    return out


IDS = re.compile(r'\b(?:[TOQX]\d\d-\d{3}|[A-Z]{1,2}\d\d)\b')
O, L, Q = opens(), lists(), queue()
HOME = {k: b for b, v in B.items() for k, (p, _) in SEC.items() if p in v['pages']}


def point_home(where):
    """The batch that settles a point: the owner of the first review named in it, else the batch of its row."""
    for i in IDS.findall(where):
        if i in HOME:
            return HOME[i]
    for i in IDS.findall(where):
        for b, v in B.items():
            if any(k.split('#')[0] == i for k in v['keys']):
                return b


def lines(loc):
    g = re.findall(r'tex:(\d+)(?:-(\d+))?', loc or '')
    return [(int(a), int(b or a)) for a, b in g]


@functools.lru_cache(None)
def build(b):
    v = B[b]
    rows = list(dict.fromkeys(k.split('#')[0] for k in v['keys']))
    pts = [(i, t, w, p) for i, (t, w, p) in enumerate(L) if point_home(w) == b]
    need = collections.OrderedDict()
    for k in v['keys']:
        for m in OPEN[k]['maps']:
            g = re.search(r'#(\w+)$', m['to'])
            if g and g[1].upper() in SEC:
                need[g[1].upper()] = 1
    for _, _, w, _ in pts:
        for i in IDS.findall(w):
            if i in SEC:
                need[i] = 1
    out = [
        f'# Dossier {b} · {v["title"]}',
        '',
        f'**Directions.** {v["focus"]}',
        '',
        f'**Your pages.** {" ".join(v["pages"])}. Only this batch edits them.',
        f'**IDs for new sections.** {v["new"] or "none"}',
        '',
        '## Open names',
        '',
    ]
    for k in v['keys']:
        x = OPEN[k]
        r = k.split('#')[0]
        out.append(f'### {k} · {x["resolution"]}\n')
        out.append(f'- Name: {x["spelling"]}  (row: {ROW[r][0]})')
        out.append(
            '- Reviews now: ' + ', '.join(f"{m['to'].split('#')[-1].upper() if '#' in m['to'] else m['to']} {m['rel']}" for m in x['maps'])
        )
        out.append(f'- Open because: {x["reason"]}')
        for a, e in lines(x['locator'])[:3]:
            out.append(f'- tex:{a}' + (f'-{e}' if e != a else '') + ': ' + ' '.join(s.strip() for s in tex[max(a - 2, 0) : e + 1])[:520])
        out.append('')
    out += ['## Points of the open lists that belong to this batch', '']
    for i, t, w, p in pts:
        out.append(f'- **P{i:03}** ({t}) {w}: {p}')
    if not pts:
        out.append('None.')
    out += ['', '## Fuller notes from the packets on these reviews', '']
    own = {k for k in need if HOME.get(k) == b} | set(rows)
    for n, t in O:
        if set(IDS.findall(t.split(':')[0])) & own:
            out.append(f'- (R{n}) {t[:1500]}')
    out += ['', '## Questions that wait for the owner and touch these names', '']
    for i, t in Q:
        if set(IDS.findall(t)) & (set(rows) | own):
            out.append(f'- **{i}** {t[:900]}')
    out += ['', '## Reviews on your pages that these names use', '']
    for k in need:
        if HOME.get(k) == b:
            p, t = SEC[k]
            out.append(f'<!-- {p}.md -->\n{t.rstrip()}\n')
    far = [k for k in need if HOME.get(k) != b]
    if far:
        out += ['## Reviews on other pages (read only, print them with show.py)', '', ' '.join(f'{k} ({SEC[k][0]})' for k in far), '']
    return '\n'.join(out)


if __name__ == '__main__':
    (WORK / 'dossier').mkdir(exist_ok=True)
    for b in sys.argv[1:] or B:
        t = build(b)
        (WORK / f'dossier/{b}.md').write_text(t, encoding='utf8')
        print(b, len(B[b]['keys']), 'names', sum(point_home(w) == b for _, w, _ in L), 'points', len(t.encode()) // 1000, 'KB')
    lost = [(t, w) for t, w, _ in L if point_home(w) is None]
    print('points without a batch', lost)
