#!/usr/bin/env python3
"""validate.py A01 [--second]   check an author's file or a second reader's file of the second round. Prints OK when nothing is wrong."""

import sys, re, json, subprocess, tempfile, os, copy, textwrap
from dossier import *

et = json.load(open(R / 'data/entities/edgetypes.json', encoding='utf8'))
TYPES = {f"{f['id']}.{s}" for f in et['families'] for s in f['subtypes']}
recs = json.load(open(R / 'data/entities/records.json', encoding='utf8'))
recs = recs['records'] if isinstance(recs, dict) else recs
KNOWN = set(SEC) | {r['id'] for r in recs}
for n in ('FOUNDATIONS', 'DIMENSIONS', 'ARITHMETIC'):
    KNOWN |= set(re.findall(r'(?m)^\| ([A-Z]\d\d) \|', (R / f'docs/{n}.md').read_text(encoding='utf8')))
CORPUS = set(re.findall(r'"tag": ?"(\w{4})"', (R / 'data/corpus/stacks/corpus.jsonl').read_text(encoding='utf8')))
FAMDOC = {k: p for k, (p, _) in SEC.items() if re.fullmatch(r'T\d\d', k)}
REL = ['defines', 'illustrates', 'compares', 'qualifies', 'mentions']
KINDS = {'definition', 'hypothesis', 'convention', 'false', 'direction', 'reference', 'source', 'wording'}
STATUS = {'Definition', 'Convention', 'Theorem', 'Example', 'Construction', 'Universal property'}
FIVE = ['Structure', 'Symmetry', 'Dimension', 'Classification', 'Realization']
FOUR = ['G', 'T', 'Cn', 'Sch']
BANNED = [
    (r'—', 'em-dash'),
    (r'load.bearing', '"load-bearing"'),
    (
        r"\b(is|are|was|were|it's|that's) not (just |only |merely |simply )[^.]{1,80}[,;] (but|it's|it is|this is|rather|they are)\b",
        '"it is not X, it is Y"',
    ),
    (
        r"\b(is|are|was|were|it's|that's) not [^.,;]{1,60}[,;] (it's|it is|this is|they are|but (a|an|the|rather|instead)\b)",
        '"it is not X, it is Y"',
    ),
    (r'\\(mathbb|mathrm|mathcal|frac|to)\b', 'LaTeX'),
]
TALK = re.compile(r'\b(second reader|validate\.py|dossier|this batch|batch A\d\d|the brief|the register now|second round)\b', re.I)
ELSE = {}  # new sections of the other finished batches: ID -> page


def elsewhere(batch):
    for f in sorted((D / 'batches').glob('A??.second.json')):
        if f.name[:3] == batch:
            continue
        try:
            ELSE.update({n['id']: n['page'] for n in json.load(open(file(f.name[:3]), encoding='utf8')).get('new', [])})
        except ValueError:
            pass
    KNOWN.update(ELSE)


P = []


def bad(*a):
    P.append(' '.join(map(str, a)))


def text_ok(t, ctx, limit=None):
    if not isinstance(t, str) or not t.strip():
        bad(ctx, 'is empty')
        return
    for rx, name in BANNED:
        if re.search(rx, t, re.I):
            bad(ctx, 'style:', name)
    if TALK.search(t):
        bad(ctx, 'speaks about the process:', TALK.search(t)[0])
    if limit and len(t) > limit:
        bad(ctx, f'is longer than {limit} characters ({len(t)})')
    for tag in re.findall(r'\b[Tt]ags? ([0-9A-Z]{4})\b', t):
        if tag not in CORPUS:
            bad(ctx, 'Stacks tag not in the corpus', tag)
    if t.count('**') % 2:
        bad(ctx, 'unbalanced bold')


def links_ok(t, ctx, newids, newpages):
    for name, target in re.findall(r'\[([^\]]+)\]\(([^)\s]+)\)', t):
        if re.match(r'https?:', target):
            continue
        g = re.fullmatch(r'([A-Z_0-9]+)\.md#([a-z0-9-]+)', target)
        if not g:
            if not (R / 'docs' / target.split('#')[0]).exists():
                bad(ctx, 'link does not resolve', target)
            continue
        k = g[2].upper()
        if k in newids:
            if newids[k] != g[1]:
                bad(ctx, f'{k} stands on {newids[k]}')
        elif k in ELSE:
            if ELSE[k] != g[1]:
                bad(ctx, f'{k} stands on {ELSE[k]}, not {g[1]}')
        elif k in SEC:
            if SEC[k][0] != g[1]:
                bad(ctx, f'{k} stands on {SEC[k][0]}, not {g[1]}')
        elif not (R / 'docs' / f'{g[1]}.md').exists():
            bad(ctx, 'link does not resolve', target)


def shape(part, k, row):
    if not re.match(
        r'## ' + k + r'\n\n\*\*(.+?)\*\* · ' + ('' if k[0] == 'T' and len(k) == 3 else r'([OQX][0-9]{2}-\d{3}) · ') + r'MSC2020 (.+)\n',
        part,
    ):
        bad(k, 'heading line broken')
        return
    if not re.search(r'(?m)^\| Principle \| [^|\n]+ \|\n\|---\|---\|\n(?:\| [^\n]+ \|\n){5}', part):
        bad(k, 'principle table broken')
    if re.findall(r'^\| (\w+) \| [^|\n]+ \|$', part, re.M) != ['Principle'] + FIVE:
        bad(k, 'principle rows broken (a | or a line break in a cell?)')
    if re.findall(r'\*\*(G|T|Cn|Sch)\*\* [^\s*]', part) != FOUR:
        bad(k, 'G/T/Cn/Sch line broken')
    if row and row[0] != 'T' and not re.search(r'^\*\*Check\.\*\* \S', part, re.M):
        bad(k, 'Check paragraph missing')
    need = {
        'X': ['Evidence', 'Loss'],
        'Q01': ['Loss'],
        'Q02': ['Condition', 'Loss'],
        'Q03': ['Placement', 'Loss'],
        'Q04': ['Placement', 'Loss'],
        'Q05': ['Probe', 'Loss'],
        'Q08': ['Scope', 'Loss'],
        'Q06': ['Comparison', 'Loss'],
        'Q07': ['Bridge', 'Loss'],
        'Q09': ['Criterion', 'Loss'],
        'Q10': ['Spectrum', 'Loss'],
        'Q11': ['Evidence', 'Loss'],
    }
    for x in need.get(row[:3] if row and row[0] == 'Q' else (row or ' ')[0], []):
        if len(re.findall(r'(?m)^\*\*' + x + r'\.\*\* \S', part)) != 1:
            bad(k, f'needs exactly one paragraph "{x}."')


def render(n):
    """The Markdown of a new section."""
    if n['row'] not in ROW:
        bad(n['id'], 'unknown row', n['row'])
        return ''
    fam = ' · '.join(f'[{t}]({FAMDOC.get(t,"?")}.md#{t.lower()})' for t in n['families'])
    head = (
        'Working scope'
        if n['row'][0] == 'T'
        else 'Supplemental review' if n['row'][0] == 'X' else 'Classifier review' if n['row'][0] == 'Q' else 'Model under review'
    )
    out = [
        f"## {n['id']}\n",
        f"**{ROW[n['row']][0]}** · {n['row']} · MSC2020 {' '.join(n['msc'])}\n",
        f"{n['model']} · {fam}\n",
        f'| Principle | {head} |\n|---|---|\n' + '\n'.join(f"| {f} | {n['table'].get(f,'')} |" for f in FIVE) + '\n',
    ]
    out.append(' '.join(f'**{f}** {n.get(f,"")}' for f in FOUR) + '\n')
    if n.get('extra'):
        out.append(n['extra'].strip() + '\n')
    order = ['Condition', 'Probe', 'Placement', 'Scope', 'Comparison', 'Bridge', 'Criterion', 'Spectrum', 'Evidence', 'Loss', 'Check']
    out += [f'**{l}.** {t}\n' for l, t in sorted(n['paras'], key=lambda p: order.index(p[0]) if p[0] in order else 5)]
    return '\n'.join(out)


def put_range(sec, text):
    i = sec.index('| Principle |')
    return sec[:i] + f'**Range.** {text}\n\n' + sec[i:]


def apply(d):
    """Section texts and page texts after all edits. Returns (sections, pages)."""
    S = {k: t for k, (p, t) in SEC.items()}
    G = {}
    for i, e in enumerate(d['edits']):
        at = e.get('at', '')
        c = f'edit {i} ({at})'
        if at.startswith('page:'):
            p = at[5:]
            if p not in B[d['batch']]['pages']:
                bad(c, 'is not one of your pages')
                continue
            G.setdefault(p, []).append((i, e))
            continue
        if at not in S:
            bad(c, 'unknown section')
            continue
        if HOME.get(at) != d['batch']:
            bad(c, 'stands on a page of another batch')
            continue
        if 'range' in e:
            if '**Range.**' in S[at]:
                bad(c, 'has two Range lines')
                continue
            S[at] = put_range(S[at], e['range'])
        else:
            n = S[at].count(e.get('old') or '\0')
            if n != 1:
                bad(c, f'"old" occurs {n} times in {at}')
                continue
            S[at] = S[at].replace(e['old'], e['new'])
    pages = {}
    for p in B[d['batch']]['pages']:
        t = (R / f'docs/{p}.md').read_text(encoding='utf8')
        for k, (q, old) in SEC.items():
            if q == p and S[k] != old:
                assert t.count(old.rstrip('\n')) == 1, k
                t = t.replace(old.rstrip('\n'), S[k].rstrip('\n'))
        for i, e in G.get(p, []):
            n = t.count(e.get('old') or '\0')
            if n != 1:
                bad(f'edit {i} (page {p}) "old" occurs {n} times on the page')
                continue
            t = t.replace(e['old'], e['new'])
        pages[p] = t
    for k in list(S):
        if HOME.get(k) == d['batch']:
            m = re.search(r'(?ms)^## ' + k + r'\n.*?(?=\n## |\Z)', pages[SEC[k][0]])
            S[k] = m[0] + '\n'
    return S, pages


def check_edit(e, c):
    if 'range' in e:
        text_ok(e['range'], c + ' range', 1100)
    else:
        if e.get('kind') not in KINDS:
            bad(c, 'kind must be one of', sorted(KINDS))
        if not isinstance(e.get('old'), str) or not isinstance(e.get('new'), str):
            bad(c, 'needs old and new')
        elif e['old'] == e['new']:
            bad(c, 'old equals new')
        elif e['new'].strip():
            text_ok(e['new'], c + ' new')
    for f in ('why', 'witness', 'source'):
        text_ok(e.get(f), f'{c} {f}')


def run(code, c):
    with tempfile.TemporaryDirectory() as td:
        f = os.path.join(td, 't.py')
        open(f, 'w', encoding='utf8').write('def case():\n' + textwrap.indent(code, '    ') + '\n\n\ncase()\n')  # as in examples_names.py
        try:
            r = subprocess.run([sys.executable, '-I', f], capture_output=True, text=True, timeout=10)
        except subprocess.TimeoutExpired:
            bad(c, 'runs longer than 10 s')
            return
        if r.returncode:
            bad(c, 'fails:', r.stderr.strip().splitlines()[-1] if r.stderr.strip() else r.returncode)


def author(b, d):
    v = B[b]
    mine = set((v['new'] or '').split())
    newids = {n['id']: n['page'] for n in d.get('new', [])}
    pages = d.get('newPages', {})
    if d.get('batch') != b:
        bad('batch must be', b)
    for i, e in enumerate(d.get('edits', [])):
        check_edit(e, f'edit {i} ({e.get("at")})')
    S, G = apply(d)
    for k in {e.get('at') for e in d.get('edits', [])}:
        if k in SEC:
            shape(S[k], k, ROWOF(k))
            links_ok(S[k], k, newids, pages)
    for i, e in enumerate(d.get('edits', [])):
        links_ok(e.get('range') or e.get('new') or '', f'edit {i}', newids, pages)
    for n in d.get('new', []):
        k = n.get('id')
        c = f'new {k}'
        if k not in mine:
            bad(c, 'ID is not in your list', sorted(mine))
            continue
        for f in ('row', 'page', 'model', 'families', 'msc', 'scope', 'table', 'paras', 'link', 'why', 'witness', 'source', *FOUR):
            if not n.get(f):
                bad(c, f'needs "{f}"')
        if P and any(x.startswith(c) for x in P):
            continue
        pre = {'O': 'OBJECTS', 'Q': 'CLASSIFIERS', 'X': 'SUPPLEMENTAL'}[n['row'][0]]
        if not n['page'].startswith(f"{pre}_{n['row'][1:3]}_"):
            bad(c, f"a section of row {n['row']} stands on a page {pre}_{n['row'][1:3]}_…")
        if not (R / f"docs/{n['page']}.md").exists() and n['page'] not in pages:
            bad(c, 'newPages has no entry for', n['page'])
        if (R / f"docs/{n['page']}.md").exists() and n['page'] not in v['pages']:
            bad(c, 'that page belongs to another batch')
        if (
            not set(n['msc']) <= set(msc())
            or any(not re.fullmatch(r'\d\d[A-Z]\d\d', m) for m in n['msc'])
            or len(set(n['msc'])) != len(n['msc'])
        ):
            bad(c, 'MSC codes invalid', n['msc'])
        if not set(n['families']) <= set(FAMDOC):
            bad(c, 'families must be T01 to T45')
        if set(n['table']) != set(FIVE):
            bad(c, 'table needs exactly', FIVE)
        if len(n['scope']) > 110:
            bad(c, 'scope longer than 110 characters')
        t = render(n)
        shape(t, k, n['row'])
        links_ok(t, c, newids, pages)
        text_ok(
            t.replace(ROW[n['row']][0], '', 1) if n['row'] in ROW else t, c
        )  # the row title is copied from the matrix and may hold a dash
        ev = [x for l, x in n['paras'] if l == 'Evidence']
        if not ev:
            bad(c, 'needs a paragraph Evidence with sources')
        if n['row'][0] == 'X' and ev and ev[0].split('. ')[0] not in STATUS:
            bad(c, 'Evidence must start with one of', sorted(STATUS))
        first = {'Q06': 'Comparison', 'Q07': 'Bridge', 'Q08': 'Scope', 'Q09': 'Criterion', 'Q10': 'Spectrum', 'Q11': 'Evidence'}.get(
            n['row'][:3]
        )
        word = dict(map(tuple, n['paras'])).get(first, '').split('. ')[0]
        if first and (
            len(word.split()) > 3
            or first == 'Comparison'
            and word not in (['Proposal'] if n['row'] == 'Q06-021' else ['Construction', 'Theorem'])
        ):
            bad(c, first, 'must start with a status and a period, see BRIEF.md, New sections')
        L = n['link']
        if L.get('type') not in TYPES or (L.get('to') not in KNOWN and L.get('to') not in newids) or L.get('to') == k:
            bad(c, 'link type or target unknown', L.get('type'), L.get('to'))
        for f in ('text', 'reverse'):
            text_ok(L.get(f), c + ' link ' + f, 160)
        for f in ('why', 'witness', 'source'):
            text_ok(n.get(f), f'{c} {f}')
    if set(newids) != {n['id'] for n in d.get('new', [])} or len(newids) != len(d.get('new', [])):
        bad('new: an ID is used twice')
    for p, x in pages.items():
        for f in ('title', 'intro'):
            text_ok(x.get(f), f'newPages {p} {f}')
        links_ok(x.get('intro') or '', f'newPages {p}', newids, pages)
    N = {x.get('key'): x for x in d.get('names', [])}
    if len(N) != len(d.get('names', [])):
        bad('names: a key is listed twice')
    if set(N) != set(v['keys']):
        bad(
            'names must be exactly those of the dossier, missing', sorted(set(v['keys']) - set(N)), 'extra', sorted(set(N) - set(v['keys']))
        )
    for k, x in N.items():
        if k in OPEN:
            check_name(k, x, newids)
    same = (R / 'docs/review/charts/r-09-names.md').read_text(encoding='utf8').split('\n## One object under several names\n')[1]
    for line in same.split('\n## ')[0].splitlines():
        have = {k: N[k].get('status') for k in re.findall(r'\b[OQX]\d\d-\d{3}#[\w-]+', line) if k in N}
        if len(set(have.values())) > 1:
            bad('names of one object need one status', have)
    pts = {f'P{i:03}' for i, (_, w, _) in enumerate(L_) if point_home(w) == b}
    if set(d.get('points', {})) != pts:
        bad('points must be exactly', sorted(pts), 'given', sorted(d.get('points', {})))
    for k, x in d.get('points', {}).items():
        if x.get('state') not in ('settled', 'open'):
            bad(k, 'state must be settled or open')
        text_ok(x.get('how'), k + ' how')
    qs = {g for g in re.findall(r'(?m)^- \*\*([\w-]+)\*\* ', build(b).split('## Questions that wait')[1].split('\n## ')[0])}
    if set(d.get('questions', {})) != qs:
        bad('questions must be exactly', sorted(qs), 'given', sorted(d.get('questions', {})))
    for k, x in d.get('questions', {}).items():
        if x.get('state') not in ('answered', 'needed'):
            bad(k, 'state must be answered or needed')
        text_ok(x.get('how'), 'question ' + k)
    for i, x in enumerate(d.get('implications', [])):
        implication(x, i, newids)
    for i, t in enumerate(d.get('tests', [])):
        c = f'test {i}'
        if (t.get('review') not in SEC and t.get('review') not in newids) or not t.get('title') or 'assert' not in t.get('code', ''):
            bad(c, 'needs review, title and code with an assertion')
            continue
        if len(t['code'].splitlines()) > 25:
            bad(c, 'is longer than 25 lines')
        run(t['code'], c)
    if not 2 <= len(d.get('tests', [])) <= 6 and b != 'A22':
        bad('two to five tests, given', len(d.get('tests', [])))
    for i, x in enumerate(d.get('notes', [])):
        if not x.get('refs'):
            bad(f'note {i} needs refs')
        text_ok(x.get('text'), f'note {i}')


L_ = L


def ROWOF(k):
    g = re.search(r'\*\* · ([OQX]\d\d-\d{3}) · MSC', SEC[k][1])
    return g[1] if g else k


def check_name(k, x, newids):
    if x.get('how') not in ('linked', 'widened', 'new', 'readings', 'open'):
        bad(k, 'how must be linked, widened, new, readings or open')
    if x.get('status') not in ('resolved', 'partial', 'ambiguous'):
        bad(k, 'status must be resolved, partial or ambiguous')
    if x.get('how') == 'readings' and x.get('status') != 'ambiguous':
        bad(k, 'a name with several readings stays ambiguous')
    if x.get('how') == 'open' and x.get('status') == 'resolved':
        bad(k, 'open and resolved')
    if x.get('how') in ('linked', 'widened', 'new') and x.get('status') == 'ambiguous':
        bad(k, 'an ambiguous name is "readings" or "open"')
    now = {}
    for m in OPEN[k]['maps']:
        now[m['to'].split('#')[-1].upper() if '#' in m['to'] else m['to'].split(' · ')[-1]] = m['rel']
    for m in x.get('maps', []):
        if not (isinstance(m, list) and len(m) == 2 and m[1] in REL):
            bad(k, 'maps must be [ID, relation]')
            continue
        if m[0] not in KNOWN and m[0] not in newids:
            bad(k, 'unknown review', m[0])
        now[m[0]] = m[1]
    if x.get('status') == 'resolved' and 'defines' not in now.values():
        bad(k, 'resolved needs a review that defines the name')
    if x.get('status') != 'resolved':
        text_ok(x.get('reason'), k + ' reason', 274)
    text_ok(x.get('covers'), k + ' covers')


def implication(x, i, newids):
    c = f'implication {i}'
    if x.get('review') not in SEC and x.get('review') not in newids:
        bad(c, 'unknown review')
    for f in ('if', 'then', 'on', 'witness'):
        text_ok(x.get(f), f'{c} {f}', 520)
    if x.get('converse') not in ('holds', 'fails', 'open'):
        bad(c, 'converse must be holds, fails or open')


def merged(d, s):
    """The author's file with the verdicts of the second reader applied."""
    d = copy.deepcopy(d)
    E = {x['index']: x for x in s.get('edits', [])}
    out = []
    for i, e in enumerate(d['edits']):
        x = E.get(i)
        if x and x['verdict'] == 'reject':
            continue
        if x and x['verdict'] == 'amend':
            if 'new' in x:
                e['range' if 'range' in e else 'new'] = x['new']
            e.update(x.get('fix') or {})
            e['amended'] = True
        out.append(e)
    d['edits'] = out + [dict(e, by='second') for e in s.get('added', [])]
    N = {x['id']: x for x in s.get('new', [])}
    keep = []
    for n in d.get('new', []):
        x = N.get(n['id'])
        if x and x['verdict'] == 'reject':
            continue
        if x and x['verdict'] == 'amend':
            for f, t in x['fix'].items():
                if f == 'table':
                    n['table'].update(t)
                elif f == 'link':
                    n['link'].update(t)
                elif f == 'paras':
                    m = dict(t)
                    n['paras'] = [[l, m.pop(l, o)] for l, o in n['paras']] + [[l, o] for l, o in m.items()]
                else:
                    n[f] = t
            n['amended'] = True
        keep.append(n)
    d['new'] = keep
    J = {x['key']: x for x in s.get('names', [])}
    for x in d['names']:
        j = J.get(x['key'])
        if j and j['verdict'] == 'amend':
            for f in ('status', 'reason', 'how', 'covers'):
                if j.get(f):
                    x[f] = j[f]
            if j.get('maps') is not None:
                x['maps'] = j['maps']
            if x['status'] == 'resolved':
                x.pop('reason', None)
    I = {x['index']: x for x in s.get('implications', [])}
    d['implications'] = [
        {**x, **(I.get(i, {}).get('fix') or {})} for i, x in enumerate(d.get('implications', [])) if I.get(i, {}).get('verdict') != 'reject'
    ]
    T = {x['index']: x for x in s.get('tests', [])}
    d['tests'] = [
        {**t, **(T.get(i, {}).get('fix') or {})} for i, t in enumerate(d.get('tests', [])) if T.get(i, {}).get('verdict') != 'reject'
    ]
    Q_ = {x['id']: x for x in s.get('points', [])}
    for k, x in d.get('points', {}).items():
        j = Q_.get(k)
        if j and j['verdict'] == 'amend':
            x.update({f: j[f] for f in ('state', 'how') if j.get(f)})
    return d


def both(d, x):
    """The file of a consistency reader with the verdicts of the second reader applied."""
    for y in x.get('edits', []):  # an amendment may move or widen the replaced words
        if y['verdict'] == 'amend':
            y['fix'] = {**(y.get('fix') or {}), **{f: y[f] for f in ('old', 'at') if f in y}}
    names = {y['key']: y for y in x.get('names', [])}
    kept = [n for n in d.get('names', []) if names.get(n['key'], {}).get('verdict') != 'reject']
    more = lambda f: [{k: v for k, v in y.items() if k != 'verdict'} for y in x.get(f, []) if y['verdict'] == 'add']
    m = merged({**d, 'names': kept, 'new': [], 'points': {}}, x)
    m['names'] += more('names')
    asks = {y['index']: y for y in x.get('asks', [])}
    m['asks'] = [
        {**a, **{f: asks[i][f] for f in ('text', 'refs') if asks.get(i, {}).get('verdict') == 'amend' and f in asks[i]}}
        for i, a in enumerate(d.get('asks', []))
        if asks.get(i, {}).get('verdict') != 'reject'
    ] + x.get('addedAsks', [])
    said = {y['key']: y for y in x.get('questions', [])}
    m['questions'] = {
        q: {**v, **{f: said[q][f] for f in ('state', 'how') if q in said and said[q].get(f)}}
        for q, v in d.get('questions', {}).items()
        if said.get(q, {}).get('verdict') != 'reject'
    } | {y['key']: {'state': y.get('state'), 'how': y.get('how')} for y in more('questions')}
    said = {y['index']: y for y in x.get('oldAsks', []) if y['verdict'] != 'add'}
    m['oldAsks'] = [
        {**a, **({'new': said[i]['new']} if 'new' in said.get(i, {}) else {})}
        for i, a in enumerate(d.get('oldAsks', []))
        if said.get(i, {}).get('verdict') != 'reject'
    ] + more('oldAsks')
    again = {e: 'conflict' + v[6:] for e, v in x.get('reread', {}).items() if v.startswith('missed')} | x.get('pairs', {})
    again = {frozenset(e.split()): v for e, v in again.items()}
    m['pairs'] = {a: {b: again.get(frozenset((a, b)), v) for b, v in l.items()} for a, l in m.get('pairs', {}).items()}
    m['reread'] = x.get('reread', {})
    return m


# What an amendment can change. Every other field would have no effect.
READ = {
    'edits': {'new', 'fix'},
    'names': {'status', 'reason', 'how', 'covers', 'maps'},
    'points': {'state', 'how'},
    'new': {'fix'},
    'implications': {'fix'},
    'tests': {'fix'},
}
FIX = {
    'edits': {'why', 'witness', 'source', 'kind'},
    'new': {'row', 'page', 'model', 'families', 'msc', 'scope', 'table', 'paras', 'extra', 'link', 'why', 'witness', 'source', *FOUR},
    'implications': {'review', 'if', 'then', 'on', 'converse', 'witness'},
    'tests': {'review', 'title', 'code'},
}


def second(b, s):
    d = json.load(open(file(b), encoding='utf8'))

    def all_of(name, have, want, verdicts=('accept', 'amend', 'reject')):
        if set(have) != set(want) or len(have) != len(set(have)):
            bad(name, ': one verdict each, missing', sorted(set(want) - set(have)), 'extra', sorted(set(have) - set(want)))

    all_of('edits', [x.get('index') for x in s.get('edits', [])], range(len(d['edits'])))
    all_of('new', [x.get('id') for x in s.get('new', [])], [n['id'] for n in d.get('new', [])])
    all_of('names', [x.get('key') for x in s.get('names', [])], [x['key'] for x in d['names']])
    all_of('points', [x.get('id') for x in s.get('points', [])], list(d.get('points', {})))
    all_of('implications', [x.get('index') for x in s.get('implications', [])], range(len(d.get('implications', []))))
    all_of('tests', [x.get('index') for x in s.get('tests', [])], range(len(d.get('tests', []))))
    for f in ('edits', 'new', 'names', 'points', 'implications', 'tests'):
        for x in s.get(f, []):
            if x.get('verdict') not in ('accept', 'amend', 'reject'):
                bad(f, 'verdict must be accept, amend or reject', x)
            if x.get('verdict') != 'accept' and not x.get('why'):
                bad(f, 'needs why', x.get('index', x.get('id', x.get('key'))))
            if f in ('edits', 'new') and not x.get('why'):
                bad(f, 'needs why', x.get('index', x.get('id')))
            c = x.get('index', x.get('id', x.get('key')))
            change = set(x) - {'index', 'id', 'key', 'verdict', 'why'}
            if f in ('names', 'points') and x.get('verdict') == 'reject':
                bad(f, c, 'reject has no effect here, use amend with the fields that change')
            if x.get('verdict') == 'amend' and not change & READ[f]:
                bad(f, c, 'amend needs one of', sorted(READ[f]))
            if change - READ[f] or change and x.get('verdict') != 'amend':
                bad(f, c, 'has fields without an effect:', sorted(change - READ[f] or change))
            if set(x.get('fix') or {}) - FIX.get(f, set()):
                bad(f, c, 'fix has fields without an effect:', sorted(set(x['fix']) - FIX.get(f, set())))
    for i, e in enumerate(s.get('added', [])):
        check_edit(e, f'added {i} ({e.get("at")})')
    if P:
        return
    m = merged(d, s)
    keep = len(P)
    author(b, m)
    if len(P) > keep:
        P.insert(keep, 'After your changes the file has these problems:')


if __name__ == '__main__':
    b = sys.argv[1]
    two = '--second' in sys.argv
    try:
        d = json.load(open(file(b, two), encoding='utf8'))
    except Exception as e:
        print('cannot read the file:', e)
        sys.exit(1)
    elsewhere(b)
    (second if two else author)(b, d)
    print('\n'.join(P) if P else 'OK')
    sys.exit(bool(P))
