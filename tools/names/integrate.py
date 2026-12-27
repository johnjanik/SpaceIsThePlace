#!/usr/bin/env python3
"""integrate.py <target> <list>

Write every file that the second round on the names touches, from the base commit and the batches of <list>.
<target> is a working tree of this repository and <list> a file like published.txt. The files are overwritten, also
where somebody edited them later. So use rehearse.sh, which calls this in a copy and keeps later edits.

The files: the register pages, the links in check_coverage.py, the coverage matrix, the crosswalk, the ledgers of R02b to R09,
quotations in older packets, r-09-names.md, r-09-lists.md, REVIEW_QUEUE.md, r-09b.md, r-09b-*.md and examples_names.py.
Running it twice gives the same result.
"""

import sys, os, re, json, subprocess, pathlib, collections, copy, textwrap
import packet9b
from validate import SEC, ROW, B, D, both, merged, render, put_range, build
from plan import AUTO, BASE, file, git, published

REPO = pathlib.Path(sys.argv[1]).resolve()
DATES = published(sys.argv[2])
C = 'docs/review/charts/'
ORDER = ['resolved', 'out-of-scope', 'partial', 'ambiguous', 'missing']
LEDGERS = ('02b', '03b', '06', '07', '08', '09')
log, trouble = [], []
ROWMAP = {}  # relation of a new review to its own row, when no name of the row asks for it


LATER = json.load(open(D / 'later.json', encoding='utf8'))  # lines that another packet corrected after the base


def base(path):
    t = git('show', f'{BASE}:{path}')
    for old, new in LATER.get(path, []):
        assert t.count(old) == 1, (path, old[:90])
        t = t.replace(old, new)
    return t


FILES = {}


def get(path):
    if path not in FILES:
        FILES[path] = base(path)
    return FILES[path]


def put(path, text):
    FILES[path] = text


def swap(path, old, new, times=1):
    t = get(path)
    assert t.count(old) == times, (path, t.count(old), old[:160])
    put(path, t.replace(old, new))


def worst(cs):
    return max((c['resolution'] for c in cs), key=ORDER.index)


def proposer(b):
    return {'kind': 'llm', 'name': 'Claude', 'date': DATES[b]}


def cell(s):
    return re.sub(r'(?<!\\)\|', r'\\|', (s or '')).replace('\n', ' ').strip()


def split(line):
    return [c.strip() for c in re.split(r'(?<!\\)\|', line)[1:-1]]


# ---------------------------------------------------------------- the batches with all rulings
def load(b):
    d = json.load(open(file(b), encoding='utf8'))
    s = file(b, True)
    assert s.exists(), f'{b} has no second reading'
    m = (both if b[0] == 'S' else merged)(d, json.load(open(s, encoding='utf8')))  # S01 and up: the consistency reading
    r = D / f'rulings/{b}.json'
    for x in (json.load(open(r, encoding='utf8')) if r.exists() else []):
        apply_ruling(b, m, x)
    return m


def apply_ruling(b, m, x):
    """{"in": "edits", "id": <at of an edit, ID of a section, key of a name …>, "nth": 0, "field": "new", "old": …, "new": …} or
    {"in": …, "id": …, "set": {…}} or {"in": …, "id": …, "drop": true} or {"in": "edits", "add": {…}}. The field of a Range line is
    "range". Fields of a new section are "table/Structure", "paras/Check", "link/text", "Cn" and so on."""
    if 'add' in x:
        m.setdefault(x['in'], []).append(dict(x['add'], by='ruling'))
        return
    items = m[x['in']]
    if isinstance(items, dict):
        hit = [items[x['id']]]
    else:
        name = {'edits': 'at', 'new': 'id', 'names': 'key', 'implications': 'review', 'tests': 'review', 'notes': 'text'}[x['in']]
        hit = [i for i in items if i[name] == x['id'] and x.get('has', '') in json.dumps(i, ensure_ascii=False)]
        assert len(hit) == 1 or 'nth' in x, (b, x['in'], x['id'], len(hit), 'hits')
        hit = [hit[x.get('nth', 0)]]
    if x.get('drop'):
        items.remove(hit[0])
        return
    for f, t in x.get('set', {}).items():
        assert f in hit[0] or f in ('reason', 'extra'), (b, x['id'], f, 'is no field of this entry')
        hit[0][f] = t
    if 'old' in x:
        path = x['field'].split('/')
        o = hit[0]
        if path[0] == 'paras':
            p = [p for p in o['paras'] if p[0] == path[1]][0]
            assert p[1].count(x['old']) == 1, (b, x['id'], x['old'], p[1].count(x['old']))
            p[1] = p[1].replace(x['old'], x['new'])
            return
        for p in path[:-1]:
            o = o[p]
        assert o[path[-1]].count(x['old']) == 1, (b, x['id'], x['old'], o[path[-1]].count(x['old']))
        o[path[-1]] = o[path[-1]].replace(x['old'], x['new'])


# ---------------------------------------------------------------- 1. pages
def section(text, k):
    g = re.search(r'(?ms)^## ' + k + r'\n.*?(?=\n## |\Z)', text)
    assert g, k
    return g[0]


NAV = '[Coverage](COVERAGE_MATRIX.md) · [Ontology](ONTOLOGY.md) · [Manuscript](SpaceIsThePlace.tex) · Draft by Claude, {date}. Human review pending. Lean unassessed.'
KEYS = 'The first MSC2020 code is primary. G examines test objects, T tensor reconstruction, Cn operator models and Sch categorical coefficients.'


HOME = {k: p for k, (p, _) in SEC.items()}  # the page of every review, new ones included


QUEUE = 'page:review/REVIEW_QUEUE'


def follow(FS, e, t):
    """The packet prints the words that now stand on a page. So an earlier entry gets the words of a later change e.
    t is the page before that change. If the two share only a part of their words, the earlier entry prints both."""
    sheet = lambda at: at[5:] if at.startswith('page:') else HOME[at]

    def place(at, words):  # where the words of an entry stand on the page, if they stand there once
        s = t if at.startswith('page:') else section(t, at)
        return t.index(s) + s.index(words) if words.strip() and s.count(words) == 1 else None

    a = place(e['at'], e['old'])
    z = a + len(e['old'])
    for F in FS.values():
        for x in F['edits']:
            if x is e:
                return
            if sheet(x['at']) != sheet(e['at']) or x['at'] != e['at'] and 'page:' not in x['at'][:5] + e['at'][:5]:
                continue
            f = 'range' if 'range' in x else 'new'
            b = place(x['at'], x[f])
            if b is None:
                x[f] = x[f].replace(e['old'], e['new'])
            elif b < z and a < b + len(x[f]):
                x[f] = t[min(a, b) : a] + e['new'] + t[z : max(z, b + len(x[f]))]


def link_words(FS, newids):
    """Readers write the reviews in the last column of the table of words as plain IDs, and the page shows links."""
    for F in FS.values():
        for e in F['edits']:
            if e['at'] == 'page:review/charts/r-09-names':
                e['new'] = re.sub(
                    r'(?m)(?<=\| )(?:[A-Z]{1,2}\d\d )+(?=[|\[]|$)', lambda g: ''.join(url(k, newids) + ' ' for k in g[0].split()), e['new']
                )


def pages(FS):
    titles = {}
    for b, F in FS.items():
        for e in F['edits']:
            at = e['at']
            if at == QUEUE:
                continue  # queue() writes that page first
            if at.startswith('page:'):
                p = f'docs/{at[5:]}.md'
                t = get(p)
                swap(p, e['old'], e['new'])
                follow(FS, e, t)
                continue
            p = f'docs/{HOME[at]}.md'
            t = get(p)
            s = section(t, at)
            if 'range' in e:
                assert '**Range.**' not in s, at
                n = put_range(s, e['range'])
            else:
                assert s.count(e['old']) == 1, (b, at, s.count(e['old']), e['old'][:100])
                n = s.replace(e['old'], e['new'])
                follow(FS, e, t)
            put(p, t.replace(s, n))
        for p, x in F.get('newPages', {}).items():
            f = f'docs/{p}.md'
            if f in titles:
                assert (
                    x['title'] == titles[f] and x['intro'].strip() in FILES[f]
                ), f'{b}: another batch has written {p} with a different title or intro'
                continue
            titles[f] = x['title']
            FILES[f] = f"# {x['title']}\n\n{NAV.format(date=DATES[b])}\n\n{x['intro'].strip()}\n\n{KEYS}\n"
        for n in F.get('new', []):
            HOME[n['id']] = n['page']
            f = f"docs/{n['page']}.md"
            t = get(f) if f not in titles else FILES[f]
            put(f, t.rstrip('\n') + '\n\n' + render(n).rstrip('\n') + '\n')
    return titles


# ---------------------------------------------------------------- 2. coverage check, links and matrix
STATUS_DICT = {
    'Q06': None,
    'Q07': 'incarnations',
    'Q08': 'physics',
    'Q09': 'factors',
    'Q10': 'spectral_models',
    'Q11': 'absolute_components',
    'X': 'supplemental',
}
STATUS_PARA = {'Q07': 'Bridge', 'Q08': 'Scope', 'Q09': 'Criterion', 'Q10': 'Spectrum', 'Q11': 'Evidence', 'X': 'Evidence'}


def register(FS):
    f = 'scripts/check_coverage.py'
    t = get(f)
    plainrows = {}
    for F in FS.values():
        for n in F.get('new', []):
            g = 'X' if n['row'][0] == 'X' else n['row'][:3]
            if STATUS_DICT.get(g):
                word = dict(map(tuple, n['paras']))[STATUS_PARA[g]].split('. ')[0]
                a = f'{STATUS_DICT[g]} = {{\n'
                assert t.count(a) == 1, a
                i = t.index('\n}\n', t.index(a))
                t = t[:i] + f"\n    '{n['id']}': ('{n['row']}', {word!r})," + t[i:]
            else:
                plainrows[n['id']] = n['row']
    if plainrows:
        mark = '# Direct reviews for supplemental mentions without an earlier model.'
        assert t.count(mark) == 1
        body = ''.join(f"    '{k}': '{r}',\n" for k, r in plainrows.items())
        t = t.replace(mark, f'# Reviews written when the manuscript names were settled (R09b).\nmodels.update({{\n{body}}})\n' + mark)
    put(f, t)


FOUND = 'found_links = {\n'


def link_rows(extra):
    f = 'scripts/check_coverage.py'
    t = get(f)
    a, b = t.split(FOUND)
    body, rest = b.split('}\n', 1)
    have = {k: re.findall(r"'([^']+)'", v) for k, v in re.findall(r"    '(\w+)': \[(.*?)\],\n", body)}
    for k, v in extra.items():
        have[k] = sorted(set(have.get(k, []) + v))
    body = ''.join(f"    '{k}': [{', '.join(repr(x) for x in have[k])}],\n" for k in sorted(have))
    put(f, a + FOUND + body + '}\n' + rest)


def matrix_cells():
    """Run the coverage checker on the written files with its row comparison replaced by a rewrite of the cell."""
    f = REPO / 'scripts/check_coverage.py'
    src = f.read_text(encoding='utf8')
    m = REPO / 'docs/COVERAGE_MATRIX.md'
    bad = '            raise ValueError((row, expected))\n'
    assert src.count(bad) == 1
    want = {}
    exec(
        compile(src.replace(bad, '            want[row] = expected\n'), str(f), 'exec'),
        {'__file__': str(f), '__name__': 'render', 'want': want},
    )
    out = []
    for line in m.read_text(encoding='utf8').splitlines():
        r = line.split('|')[1].strip() if line.startswith('| ') else None
        if r in want:
            c = line.split('|')
            c[-3] = ' ' + want[r] + ' '
            line = '|'.join(c)
        out.append(line)
    t = '\n'.join(out) + '\n'
    log.append(f'{len(want)} matrix cells')
    n, a, pg = collections.Counter(), collections.Counter(), collections.Counter()
    for p in sorted((REPO / 'docs').glob('*.md')):
        for h in re.finditer(r'(?m)^\*\*.+?\*\* · ([OQX]\d\d)-\d{3} · MSC2020 (.+)$', p.read_text(encoding='utf8')):
            n[h[1]] += 1
            a[h[1]] += len(h[2].split())
            pg[p.stem] += 1
    m.write_text(t, encoding='utf8')
    run = subprocess.check_output([sys.executable, 'scripts/check_coverage.py'], cwd=REPO, text=True).splitlines()[0]
    r, s, d = re.match(r'(\d+) records, (\d+) assignments, (\d+) distinct', run).groups()
    for g in sorted(n):
        if g[0] in 'OQ':
            t, k = re.subn(rf'\b{g} adds \d+ records and \d+ assignments', f'{g} adds {n[g]} records and {a[g]} assignments', t)
            assert k == 1, g
    X = [g for g in n if g[0] == 'X']
    t, k = re.subn(
        r'Direct supplemental reviews add \d+ records and \d+ assignments',
        f'Direct supplemental reviews add {sum(n[g] for g in X)} records and {sum(a[g] for g in X)} assignments',
        t,
    )
    assert k == 1
    t, k = re.subn(
        r'Together these are \d+ records with \d+ assignments across \d+ distinct codes',
        f'Together these are {r} records with {s} assignments across {d} distinct codes',
        t,
    )
    assert k == 1
    # the index of supplementary pages
    head = '| Supplement | Direct reviews | Focus |\n|---|---:|---|\n'
    i = t.index(head) + len(head)
    j = t.index('\n\n', i)
    rows = t[i:j].splitlines()
    have = {re.search(r'\((\w+)\.md\)', x)[1]: x for x in rows}
    for p in sorted(pg):
        if p.startswith('SUPPLEMENTAL'):
            if p in have:
                c = have[p].split('|')
                c[2] = f' {pg[p]} '
                have[p] = '|'.join(c)
            else:
                have[p] = f'| [{TITLES[f"docs/{p}.md"]}]({p}.md) | {pg[p]} | {FOCUS[p]} |'
    t = t[:i] + '\n'.join(have[p] for p in sorted(have)) + t[j:]
    m.write_text(t, encoding='utf8')
    log.append(run)


# ---------------------------------------------------------------- 3. crosswalk
def crosswalk(FS, newids):
    f = 'data/review/crosswalk.jsonl'
    lines = [json.loads(x) for x in get(f).splitlines() if x.strip()]
    byk = {c['key']: c for c in lines}
    before = copy.deepcopy(byk)
    live = {r['id'] for r in json.load(open(REPO / 'data/entities/records.json', encoding='utf8'))['records']}
    m1 = {
        k: f'docs/{n}.md · {k}'
        for n in ('FOUNDATIONS', 'DIMENSIONS', 'ARITHMETIC')
        for k in re.findall(r'(?m)^\| ([A-Z]\d\d) \|', get(f'docs/{n}.md'))
    }

    def targets(k, rel):
        out = []
        if k in newids or k in SEC:
            out.append(dict(type='review', to=f"docs/{newids.get(k) or SEC[k][0]}.md#{k.lower()}", rel=rel))
        else:
            if k in live:
                out.append(dict(type='record', to=k, rel=rel))
            if k in m1:
                out.append(dict(type='review', to=m1[k], rel='qualifies' if k in live else rel))
        assert out, f'{k} stands in no published batch, see README.md, step 4'
        return out

    gained = collections.defaultdict(list)
    for b, F in FS.items():
        for x in F['names']:
            c = byk[x['key']]
            if b[0] == 'S':
                x['was'] = c['resolution']
            for m in c['maps']:  # early entries write a review as "docs/X.md · AC04"
                g = re.fullmatch(r'docs/(\w+)\.md · ([A-Z]+\d\d)', m['to'])
                if g and g[2] in SEC and SEC[g[2]][0] == g[1]:
                    m['to'] = f'docs/{g[1]}.md#{g[2].lower()}'
            uniq = []
            for m in c['maps']:
                if m['to'] not in [u['to'] for u in uniq]:
                    uniq.append(m)
            c['maps'] = uniq
            at = {u['to']: u for u in c['maps']}
            for k, rel in x.get('maps', []):
                for m in targets(k, rel):
                    if m['to'] in at:
                        at[m['to']]['rel'] = m['rel']
                    else:
                        c['maps'].append(m)
                        at[m['to']] = m
                if rel != 'defines' and at.get(k, {}).get('rel') == 'defines':
                    at[k]['rel'] = rel  # the record of the same object follows its review
                r = c['parent']
                if rel == 'defines' and (k in SEC or k in newids) and not re.fullmatch(r'T\d\d', k):
                    gained[k].append(r)
            c['resolution'] = x['status']
            if x['status'] == 'resolved':
                c.pop('reason', None)
            else:
                c['reason'] = x['reason']
            c.pop('proposer')
            c['proposer'] = proposer(b)
    done = {x['key']: b for b, F in FS.items() for x in F['names']}
    rows = collections.defaultdict(list)
    for c in lines:
        rows[c['parent']].append(c)
    for k in AUTO:  # a component that repeats the heading has the status of its parts
        c = byk[k]
        parts = [p for p in rows[c['parent']] if p['key'] not in AUTO]
        if not any(p['key'] in done for p in parts):
            continue
        s = worst(parts)
        if s == c['resolution'] and s != 'partial':
            continue
        c['resolution'] = s
        if s == 'resolved':
            c.pop('reason', None)
        else:
            c['reason'] = (
                'The heading lists several names. Still open among them: '
                + ', '.join(p['spelling'] for p in parts if p['resolution'] == s)
                + '.'
            )
        c.pop('proposer')
        c['proposer'] = proposer(max((done[p['key']] for p in parts if p['key'] in done), key=DATES.get))
    for b, n in [(b, n) for b, F in FS.items() for n in F.get('new', [])]:  # the row of a new review leads to it
        cs = rows[n['row']]
        if not any(m['to'].endswith('#' + n['id'].lower()) for c in cs for m in c['maps']):
            cs[0]['maps'].append(targets(n['id'], ROWMAP.get(n['id'], 'compares'))[0])
            cs[0].pop('proposer')
            cs[0]['proposer'] = proposer(b)
            log.append(f"{cs[0]['key']} now leads to {n['id']}")
    order = ['key', 'parent', 'spelling', 'locator', 'maps', 'resolution', 'reason', 'proposer']
    put(
        f,
        ''.join(
            json.dumps({k: c[k] for k in order if k in c} | {k: v for k, v in c.items() if k not in order}, ensure_ascii=False) + '\n'
            for c in lines
        ),
    )
    return byk, before, rows, gained


# ---------------------------------------------------------------- 4. ledgers
def codes_of(k):
    return re.search(r'(?m)^\*\*.+?\*\* · .*?MSC2020 (.+)$', section(get(f'docs/{HOME[k]}.md'), k))[1]


def url(k, newids):
    return f"[{k}](../../{newids.get(k) or SEC[k][0]}.md#{k.lower()})"


def ledgers(FS, byk, rows, newids):
    touched = {x['key'].split('#')[0] for F in FS.values() for x in F['names']} | {byk[k]['parent'] for k in AUTO}
    new = [n for F in FS.values() for n in F.get('new', [])]
    touched |= {n['row'] for n in new}
    home = {}
    for num in LEDGERS:
        f = f'{C}r-{num}-ledger.md'
        head, mark, tail = get(f).partition('\n## Proposed links')
        lines = head.split('\n')
        for i, l in enumerate(lines):
            g = re.match(r'\| ([OQX]\d\d-\d{3}|T\d\d) \|', l)
            if not g:
                continue
            r = g[1]
            home[r] = num
            if r not in touched:
                continue
            c = split(l)
            if len(c) == 6:
                k = re.match(r'\[(\w+)\]', c[1])[1]
                cs = [x for x in rows[r] if any(u['to'].endswith('#' + k.lower()) for u in x['maps'])]
                assert cs, (r, k)
                c[5] = worst(cs)
                c[2] = codes_of(k)
            else:
                ks = re.findall(r'\[(\w+)\]\(', c[2])
                add = [
                    k
                    for x in rows[r]
                    for u in x['maps']
                    for k in [u['to'].split('#')[-1].upper()]
                    if u['rel'] == 'defines' and '#' in u['to'] and k not in ks
                ]
                c[2] = ' '.join([c[2]] + [url(k, newids) for k in dict.fromkeys(add)])
                c[3] = worst(rows[r])
                c[4] = cell(
                    ' '.join(dict.fromkeys(x['reason'].rstrip('.') + '.' for x in rows[r] if x.get('reason')))
                    or 'The linked reviews define the name.'
                )
            lines[i] = '| ' + ' | '.join(c) + ' |'
        put(f, '\n'.join(lines) + mark + tail)
    f = f'{C}r-03.md'
    lines = get(f).split('\n')  # the first ledger of Q01 to Q05 repeats the codes too
    for i, l in enumerate(lines):
        g = re.match(r'\| Q0\d-\d{3} \| \[(\w+)\]\(', l)
        if g:
            c = split(l)
            c[2] = codes_of(g[1])
            lines[i] = '| ' + ' | '.join(c) + ' |' if c[2] != split(l)[2] else l
    put(f, '\n'.join(lines))
    # a new review gets its line in the ledger that lists its row
    for n in sorted(new, key=lambda n: (n['row'], n['id'])):
        r = n['row']
        f = f'{C}r-{home[r]}-ledger.md'
        head, mark, tail = get(f).partition('\n## Proposed links')
        lines = head.split('\n')
        cs = [x for x in rows[r] if any(u['to'].endswith('#' + n['id'].lower()) for u in x['maps'])]
        if not cs:
            trouble.append(f"{n['id']} is mapped from no component of its own row {r}")
            continue
        line = f"| {r} | {url(n['id'], newids)} | {codes_of(n['id'])} | {cell(n['scope'])} | {n['link']['type']} → {n['link']['to']} | {worst(cs)} |"
        at = [i for i, l in enumerate(lines) if re.match(r'\| ' + r[:3] + r'-\d{3} \| \[', l)]
        if at:
            i = max([i for i in at if lines[i][2:9] <= r] or [at[0] - 1])
            lines.insert(i + 1, line)
        else:
            i = next(i for i, l in enumerate(lines) if l.startswith('### Names read through other reviews'))
            g = 'supplementary names' if r[0] == 'X' else 'further names'
            lines[i:i] = [
                f'### {r[:3]} · {g}',
                '',
                '| Row | Review | MSC2020 | Scope | Main link | Status |',
                '|---|---|---|---|---|---|',
                line,
                '',
            ]
        put(f, '\n'.join(lines) + mark + tail)
    return home


# ---------------------------------------------------------------- 5. quotations of older packets
def requote(FS):
    fix = json.load(open(D / 'quotes.json', encoding='utf8'))
    edits = collections.defaultdict(list)
    for F in FS.values():
        for e in F['edits']:
            if 'old' in e:
                edits[e['at']].append(e)
    pack = (
        lambda t: re.sub(r'\]\((?!\w+:)([A-Z_0-9]+\.md)', r'](../../\1', t).replace('](review/charts/', '](').replace('](review/', '](../')
    )
    for num in ('02b', '03b', '06', '07', '08', '09'):
        f = f'{C}r-{num}.md'
        t = get(f)
        out = t
        for m in re.finditer(r'(?m)^- \*\*(\w+)\*\* .*\n  Now: “(.*)”$', t):
            k, q = m[1], m[2]
            if k not in SEC:
                continue
            near = (
                edits[k] + edits[f'page:{SEC[k][0]}'] + [e for j in edits if j != k and SEC.get(j, [0])[0] == SEC[k][0] for e in edits[j]]
            )
            if not near:
                continue
            now = pack(section(FILES[f'docs/{SEC[k][0]}.md'], k))
            if q in now or q.startswith('MSC2020'):
                continue
            n = q
            for e in near:
                a, z = pack(e['old']), pack(e['new'])
                if n.count(a) == 1:
                    n = n.replace(a, z)
            n = fix.get(f'{num} {k} {q[:40]}', n)
            if n not in now:
                trouble.append(
                    f'quotation r-{num} {k}: “{q}” Give its present words in quotes.json under the key {json.dumps(f"{num} {k} {q[:40]}", ensure_ascii=False)}'
                )
                continue
            out = out.replace(m[0], m[0].replace(f'“{q}”', f'“{n}”'))
            log.append(f'quotation in r-{num} {k} follows')
        for m in re.finditer(r'(?m)^- \[.+?\]\(((?:\.\./)*[\w/-]+\.md)(?:#[\w-]+)?\) .*\n  Now: “(.*)”$', t):
            p = os.path.normpath(os.path.join(C, m[1]))
            if p in FILES and m[2] not in pack(FILES[p]):
                key = f'{num} {p} {m[2][:40]}'
                if key in fix:
                    out = out.replace(f'  Now: “{m[2]}”', f'  Now: “{fix[key]}”')
                else:
                    n = m[2]
                    for F in FS.values():
                        for e in F['edits']:
                            if 'old' in e and n.count(pack(e['old'])) == 1:
                                n = n.replace(pack(e['old']), pack(e['new']))
                    if n in pack(FILES[p]):
                        out = out.replace(f'  Now: “{m[2]}”', f'  Now: “{n}”')
                    else:
                        trouble.append(f'quotation r-{num} {p}: “{m[2][:90]}…”')
        put(f, out)


def stale(FS):
    """An entry of this packet whose words a later change cut in two. quotes.json gives the present ones."""
    fix = json.load(open(D / 'quotes.json', encoding='utf8'))
    for b, F in FS.items():
        for e in F['edits']:
            f = 'range' if 'range' in e else 'new'
            page = FILES[f"docs/{e['at'][5:] if e['at'].startswith('page:') else HOME[e['at']]}.md"]
            words = e[f] if e['at'].startswith('page:') or not e[f].strip() else e[f].split('\n')[0]
            if words in page:
                continue
            key = f"{b} {e['at']} {e[f][:40]}"
            if fix.get(key, '\0') in page:
                e[f] = fix[key]
            else:
                trouble.append(
                    f'entry {b} {e["at"]}: “{e[f][:90]}…” Give the words that now stand there in quotes.json under the key {json.dumps(key, ensure_ascii=False)}'
                )


# ---------------------------------------------------------------- 6. tables of R09: names and lists
def spelled(FS, byk, newids):
    f = f'{C}r-09-names.md'
    t = get(f)
    K = r'\b[OQX]\d\d-\d{3}#[\w-]+'
    a, z = t.index('\n## One object under several names\n'), t.index('\n## One word for different objects\n')
    part = t[a:z]
    out = []
    n = collections.Counter()
    bare = 0
    for l in part.split('\n'):
        if l.startswith('| ') and not l.startswith('| Object'):
            c = split(l)
            ks = re.findall(K, c[1])
            st = {byk[k]['resolution'] for k in ks}
            if len(st) > 1:
                trouble.append('one object, two statuses: ' + ', '.join(f"{k} {byk[k]['resolution']}" for k in ks))
            c[3] = max(st, key=ORDER.index)
            n[c[3]] += 1
            have = re.findall(r'\[(\w+)\]\(', c[2])
            both = [
                k
                for k in dict.fromkeys(
                    u['to'].split('#')[-1].upper() for x in ks for u in byk[x]['maps'] if u['rel'] == 'defines' and '#' in u['to']
                )
                if k not in have and (k in newids or c[3] == 'resolved' and not have)
            ]
            if both:
                c[2] = ' '.join(([] if c[2] in ('none', 'none yet', '') else [c[2]]) + [url(k, newids) for k in both])
            if not re.search(r'\]\(|record', c[2]):
                bare += 1
            l = '| ' + ' | '.join(c) + ' |'
        out.append(l)
    part = '\n'.join(out)
    total = sum(n.values())
    words = ', '.join(f'{n[s]} {"objects are " if i == 0 else ""}{s}' for i, s in enumerate(s for s in ORDER if n[s]))
    words = ' and '.join(words.rsplit(', ', 1))
    old = re.search(r'\d+ objects have more than one name in the intake\. .*? No entry was merged\.', part)[0]
    none = ('One has' if bare == 1 else f'{bare} have') + ' no defining review yet. ' if bare else ''
    part = part.replace(
        old,
        f'{total} objects have more than one name in the intake. Their entries agree in status and share a defining review: {words}. {none}No entry was merged.',
    )
    put(f, t[:a] + part + t[z:])
    return n, bare


def open_points(FS, rows, newids):
    """Settled points leave the lists of R09, and the list of ambiguous names follows the crosswalk. Returns the settled ones."""
    f = f'{C}r-09-lists.md'
    t = get(f)
    state = {k: x for F in FS.values() for k, x in F.get('points', {}).items()}
    named = {x['key']: x for F in FS.values() for x in F['names']}
    linked = lambda s: re.sub(r'\b[A-Z]{1,2}\d\d\b', lambda m: url(m[0], newids) if m[0] in newids or m[0] in SEC else m[0], cell(s))
    owner, listed = {}, set()

    def covers(who, row):  # the owner whose rows include this one, or who has another name of the same group
        g = re.search(r'\bO(\d\d) to O(\d\d)$', who)
        same = {r[:3] for r in owner[who]}
        return (
            int(g[1]) <= int(row[1:3]) <= int(g[2])
            if g and row[0] == 'O'
            else row[:3] in same or row[:2] == 'Q0' and who == 'Editor of R03' and row[2] < '6'
        )

    gone = []
    i = -1
    out = []
    title = None
    quoted = 0
    n = collections.Counter()
    for l in t.split('\n'):
        if l.startswith('## '):
            title = l[3:]
        if l.startswith('| ') and not l.startswith(('| Owner', '|---')):
            i += 1
            k = f'P{i:03}'
            x = state.get(k)
            c = split(l)
            g = title == 'Ambiguous names' and re.fullmatch(r'([OQXT]\S+) “(.+)”', c[1])
            if g:
                part = next(p for p in rows[g[1]] if p['spelling'] == g[2])
                owner.setdefault(c[0], set()).add(g[1])
                listed.add(part['key'])
                if part['resolution'] != 'resolved':
                    x = None  # as long as the name needs a choice, its line stays, with the present reason
                    if part['key'] in named:
                        c[2] = linked(part['reason'])
                        l = '| ' + ' | '.join(c) + ' |'
                elif not x or x['state'] != 'settled':
                    x = {'state': 'settled', 'how': named[part['key']]['covers']}
            if x and x['state'] == 'settled':
                gone.append((k, title, c, x['how']))
                continue
            n[title] += 1
            quoted += title == 'Ambiguous names' and '“' in c[1]
        out.append(l)
    asks = {
        r: q
        for q, r in re.findall(
            r'(?m)^\| <a id="([\w-]+)"></a>.* \| ([^|]*) \| [^|]*\|$', get('docs/review/REVIEW_QUEUE.md').split('\n## 10. ')[0]
        )
    }
    asks = {r: q for rs, q in asks.items() for r in re.findall(r'\b[OQX]\d\d-\d{3}\b', rs)}
    for p in [p for ps in rows.values() for p in ps if p['resolution'] == 'ambiguous' and p['key'] not in listed and p['key'] not in AUTO]:
        r = p['parent']  # it became ambiguous in the second round
        who, q = next((w for w in owner if covers(w, r)), None), asks.get(r)
        if not who or not q:
            trouble.append(f'{p["key"]} is ambiguous and has no owner in r-09-lists.md or no question in the queue')
            continue
        line = f"| {who} | {r} “{cell(p['spelling'])}” | {linked(p['reason'])} | [{q}](../REVIEW_QUEUE.md#{q}) |"
        while not out[-1].strip():
            out.pop()
        out.append(line)
        quoted, n['Ambiguous names'] = quoted + 1, n['Ambiguous names'] + 1
    t = '\n'.join(out).rstrip() + '\n'
    rest = n['Ambiguous names'] - quoted
    rest = rest and packet9b.number(rest, 'remark on the way a row is split follows', 'remarks on the way a row is split follow')
    t, k = re.subn(
        r'\n\d+ names of the intake need a choice, and \d+ remarks on the way a row is split follow\.',
        f'\n{quoted} names of the intake need a choice{f", and {rest}" if rest else ""}.',
        t,
    )
    assert k == 1
    for title, word in (('Names in the manuscript without a review', 'points'), ('Statements without a source', 'points')):
        t, k = re.subn(rf'(\n## {title}\n\n)\d+ points?\.', rf'\g<1>{n[title]} point{"s" * (n[title] != 1)}.', t)
        assert k == 1, title
    put(f, t)
    return gone, n


# ---------------------------------------------------------------- 7. the queue
def queue(FS, byk, rows):
    f = 'docs/review/REVIEW_QUEUE.md'
    t = get(f)
    says = collections.defaultdict(list)
    for b, F in FS.items():
        for q, x in F.get('questions', {}).items():
            says[q].append((b, x))
    asked = collections.defaultdict(set)  # every batch whose dossier shows the question
    for b in B:
        d = build(b).split('## Questions that wait')[1].split('\n## ')[0]
        for q in re.findall(r'(?m)^- \*\*([\w-]+)\*\* ', d):
            asked[q].add(b)
    over = json.load(open(D / 'questions.json', encoding='utf8'))
    for v in over.values():  # what rests on a later batch waits for it
        for b, x in v.pop('with', {}).items():
            if b in FS:
                v.update({**x, 'cells': x['cells'] if x.get('state') == 'new' else {**v.get('cells', {}), **x.get('cells', {})}})
    over = {q: v for q, v in over.items() if 'state' in v}
    done = {}
    lines = t.split('\n')
    for q, v in over.items():  # a question that no packet had asked yet
        if v['state'] == 'new':
            i = next(i for i, l in enumerate(lines) if l.startswith(f'| <a id="{v["after"]}"></a>'))
            lines.insert(i + 1, f'| <a id="{q}"></a>{q} | ' + ' | '.join(cell(c) for c in v['cells']) + ' |')
    out = []
    moved = []
    for l in lines:
        g = re.match(r'\| <a id="([\w-]+)"></a>', l)
        if g and over.get(g[1], {}).get('state') != 'new' and (g[1] in says or g[1] in over):
            q = g[1]
            c = split(l)
            if q in over:
                verdict = over[q]
                if verdict['state'] == 'needed' and says[q] and all(x['state'] == 'answered' for _, x in says[q]):
                    trouble.append(f'{q}: the batches answer this question, and questions.json still says needed')
            else:
                xs = says[q]
                ready = {b for b, _ in xs} >= asked[q] & set(B)
                verdict = (
                    {'state': 'answered', 'how': ' '.join(dict.fromkeys(x['how'] for _, x in xs))}
                    if ready and all(x['state'] == 'answered' for _, x in xs)
                    else {'state': 'needed', 'how': ''}
                )
            own = {b: x['state'] for b, x in says[q]}
            if set(own.values()) - {verdict['state']} and (q in over or ready):
                log.append(f'question {q} is {verdict["state"]} on the page: ' + ', '.join(f'{b} says {s}' for b, s in own.items()))
            if verdict['state'] == 'answered':
                done[q] = verdict['how']
                moved.append(f'| <a id="{q}"></a>{q} | {cell(verdict["how"])} | {verdict.get("from", c[-1])} |')
                continue
            for i, new in verdict.get('cells', {}).items():
                c[int(i)] = new
            l = '| ' + ' | '.join(c) + ' |'
        if g and len(split(l)) == 5:  # rows that are settled in the meantime leave the promise
            c = split(l)
            rs = re.findall(r'\b(?:[OQX]\d\d-\d{3}|T\d\d)\b', c[3])
            if rs:
                left = [r for r in rs if worst(rows[r]) != 'resolved']
                c[3] = ' '.join(left) or 'none yet'
                l = '| ' + ' | '.join(c) + ' |'
        out.append(l)
    for q, v in over.items():
        if v['state'] == 'answered' and q not in done:  # this round had added the question itself
            done[q] = v['how']
            moved.append(f'| <a id="{q}"></a>{q} | {cell(v["how"])} | {v["from"]} |')
    t = '\n'.join(out)
    mark = '\n\n## 11. After an answer'
    assert t.count(mark) == 1
    t = t.replace(mark, ('\n' + '\n'.join(moved) if moved else '') + mark)
    lines, looked = packet9b.open_lines(FS)
    asks = [x for x in lines if x['queue'] == 'src-names']
    rest = (
        f' {packet9b.number(len(looked), "more line is", "more lines are")} [settled](charts/r-09b-lookups.md) without opening the text.'
        if looked
        else ''
    )
    if asks:  # one line for all printed texts that a person should open
        mark = '\n\n## 10. Settled since a packet asked'
        assert t.count(mark) == 1
        t = t.replace(
            mark,
            f"\n| <a id=\"src-names\"></a>src-names | The printed texts in the [open questions of R09b](charts/r-09b.md#open-questions-for-a-person), {len(asks)} lines | Each line names the text and the sentence that rests on it.{rest} | [R09b](charts/r-09b.md#open-questions-for-a-person) |"
            + mark,
        )
    n1 = len(re.findall(r'(?m)^\| <a id=', t.split('## 1. Conventions')[1].split('\n## 2.')[0]))
    n2 = len(
        {
            r
            for l in t.split('## 1. Conventions')[1].split('\n## 2.')[0].splitlines()
            if l.startswith('| <a')
            for r in re.findall(r'\b(?:[OQX]\d\d-\d{3}|T\d\d)\b', split(l)[3])
        }
    )
    said = re.search(r' Section 1 comes first .*? intake rows\.', t)[0]
    verb = 'one question resolves' if n1 == 1 else f'{n1} questions resolve'
    now = (
        f' Section 1 comes first because one sentence there settles a name: the {verb} {packet9b.number(n2, "intake row", "intake rows")}.'
    )
    t = t.replace(said, now if n2 else '')
    if not n1:
        t = re.sub(r'(?s)(## 1\. Conventions\n\n)\|.*?\n\n', r'\g<1>Nothing is left to decide here.\n\n', t, count=1)
    for e in [e for F in FS.values() for e in F['edits'] if e['at'] == QUEUE]:
        if t.count(e['old']) == 1:
            t = t.replace(e['old'], e['new'])
            done = {q: how.replace(e['old'], e['new']) for q, how in done.items()}  # the packet lists the same answers
        else:
            trouble.append(f'the queue holds these words {t.count(e["old"])} times, change them by hand: “{e["old"][:120]}”')
    put(f, t)
    return done


# ---------------------------------------------------------------- 8. the packet and its examples
def tests(FS):
    out = [
        '"""Exact examples for the packet R09b, the second round on the names of the manuscript.',
        '',
        'Each function belongs to the review in its name. It calculates something that the review now says',
        'and shows that a tempting wrong version fails. Finite computations only. They prove nothing about',
        'infinite cases beyond the argument given in the review.',
        '"""',
        '',
    ]
    n = collections.Counter()
    for b, F in FS.items():
        for x in F.get('tests', []):
            k = x['review'].lower()
            n[k] += 1
            title = textwrap.fill(x['title'].strip().rstrip('.') + '.', 108, subsequent_indent='    ')
            code = x['code'].strip('\n').expandtabs(4)
            q = '"""'
            out += ['', f'def {k}_{n[k]}():', f'    {q}{title}{q}', textwrap.indent(code, '    '), '']
    FILES['scripts/examples_names.py'] = '\n'.join(out).rstrip() + '\n'
    return sum(n.values())


if __name__ == '__main__':
    FS = {b: load(b) for b in DATES}
    newids = {n['id']: n['page'] for F in FS.values() for n in F.get('new', [])}
    link_words(FS, newids)
    TITLES = pages(FS)
    FOCUS = {
        p[5:-3]: re.sub(r'\s+', ' ', next(x['intro'] for F in FS.values() for q, x in F.get('newPages', {}).items() if f'docs/{q}.md' == p))
        .split('. ')[0]
        .rstrip('.')
        for p in TITLES
    }
    FOCUS.update(json.load(open(D / 'focus.json', encoding='utf8')))
    register(FS)
    byk, before, rows, gained = crosswalk(FS, newids)
    matrix_links = {r: set(ks) for r, (_, ks) in ROW.items()}
    rows_of = {n['id']: n['row'] for F in FS.values() for n in F.get('new', [])}
    link_rows(
        {
            k: sorted({r for r in rs if k not in matrix_links.get(r, ()) and rows_of.get(k) != r})
            for k, rs in gained.items()
            if any(k not in matrix_links.get(r, ()) and rows_of.get(k) != r for r in rs)
        }
    )
    home = ledgers(FS, byk, rows, newids)
    requote(FS)
    names, bare = spelled(FS, byk, newids)
    done = queue(FS, byk, rows)
    gone, left = open_points(FS, rows, newids)
    stale(FS)
    count = tests(FS)
    packet9b.build(globals(), FS, byk, before, rows, newids, gone, left, done, count)
    for path, text in FILES.items():
        p = REPO / path
        p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists() or p.read_text(encoding='utf8') != text:
            p.write_text(text, encoding='utf8')
    matrix_cells()
    print('\n'.join(log))
    print(
        'batches',
        ' '.join(FS),
        '· objects with several names',
        dict(names),
        'without a review',
        bare,
        '· points left',
        dict(left),
        '· questions settled',
        len(done),
    )
    if trouble:
        print('\nTROUBLE\n' + '\n'.join(trouble))
        sys.exit(1)
