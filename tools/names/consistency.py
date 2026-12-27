#!/usr/bin/env python3
"""consistency.py plan            fix which reviews are read side by side and cut them into slices: consistency.json
consistency.py write [S01 ...]  write the dossiers of the slices to work/consistency/
consistency.py check S01 [--second]   check the file of a reader, or of the second reader. Prints OK when nothing is wrong
consistency.py sample S01             print twelve pairs, or lines of a slice without pairs, that the second reader has to compare again
consistency.py asks S01 S02 ...       print the questions of these slices that asks.json does not have yet, after both readings
consistency.py together S01 S02 ...   apply the changes of several slices one after the other, name those that touch the same words, and
                                      write every changed review as it would stand then to work/consistency/together-<last>.md

Two reviews are read side by side if one links the other, if both define the same manuscript name, if one of them defines a name
that the other illustrates or compares, or if they share rare words. CONSISTENCY.md is the contract for the readers.
"""

import collections, json, math, os, random, re, sys
import validate
from validate import KNOWN, REL, D, bad, both, check_edit, elsewhere, file, implication, links_ok, run, shape, text_ok
from plan import B, ROOT, WORK

SLICES = 15
PLAN = D / 'consistency.json'
OUT = WORK / 'consistency'
# Sections that claims under outside review cite. They stay word for word as they are.
FIXED = ('LI02', 'MA12')
# Pages besides the register that a change may touch. Claims rest on the others, so a reader asks.
OPEN_PAGES = re.compile(
    r'COVERAGE_MATRIX|ONTOLOGY|(OBJECTS|CLASSIFIERS|SUPPLEMENTAL|FAMILIES)_\d\d_\w+|review/REVIEW_QUEUE|review/charts/r-0\w+-(ledger|names|charts)'
)
FAMILY = re.compile(r'T\d\d')
VERDICTS = ('same', 'apart', 'translated', 'conflict')
FACTS = ('def', 'conv', 'num', 'thm', 'open')
USES = ('one', 'variants', 'usual', 'asked', 'ambiguous')
JUDGE = ('agree', 'edit', 'ask', 'question', 'open')
AMENDS = {'new', 'fix', 'status', 'reason', 'maps', 'covers', 'text', 'old', 'at', 'state', 'how'}  # what an amendment can carry
NOW, HEAD = {}, {}  # the present sections, and what stands above the first one of a page
for p in sorted((ROOT / 'docs').glob('*_[0-9][0-9]_*.md')):
    if p.name.startswith(('FAMILIES', 'OBJECTS', 'CLASSIFIERS', 'SUPPLEMENTAL')):
        parts = p.read_text(encoding='utf8').split('\n## ')
        HEAD[p.stem] = parts[0]
        for part in parts[1:]:
            NOW[part.split('\n')[0].strip()] = (p.stem, '## ' + part)
ROWS = [json.loads(l) for l in (ROOT / 'data/review/crosswalk.jsonl').read_text(encoding='utf8').splitlines() if l.strip()]
short = lambda m: m['to'].split('#')[-1].upper() if '#' in m['to'] else m['to'].split(' · ')[-1]
fam = lambda k: bool(FAMILY.fullmatch(k))
of_page = {p: b for b, v in B.items() for p in v['pages']}
elsewhere('')
WRITER = {n['id']: b for b in B for n in json.load(open(file(b), encoding='utf8')).get('new', [])}
batch = lambda k: WRITER.get(k) or of_page[NOW[k][0]]


# ---------------------------------------------------------------- what is read side by side
def words(text):
    text = re.sub(r'\]\([^)]*\)', '] ', text)
    text = re.sub(r'[*`|#\[\]()“”,.;:!?=<>+/∖→↦≅⊗×·^_{}]', ' ', text.lower())
    out = []
    for w in text.split():
        if len(w) > 3 and not re.fullmatch(r'[\d.]+', w):
            out.append(w[:-3] + 'y' if w.endswith('ies') else re.sub(r'(?<=[a-z]{3})s$', '', w))
    return out + [f'{a} {b}' for a, b in zip(out, out[1:])]


def similar():
    """Review -> its nearest reviews by rare words and word pairs, with the cosine and the words they share."""
    count = {k: collections.Counter(words(t)) for k, (_, t) in NOW.items()}
    spread = collections.Counter(w for c in count.values() for w in c)
    vec = {}
    for k, c in count.items():
        v = {w: (1 + math.log(n)) * math.log(len(count) / spread[w]) for w, n in c.items() if 2 <= spread[w] <= 60}
        size = math.sqrt(sum(x * x for x in v.values())) or 1
        vec[k] = {w: x / size for w, x in v.items()}
    where = collections.defaultdict(list)
    for k, v in vec.items():
        for w, x in v.items():
            where[w].append((k, x))
    near = {}
    for k, v in vec.items():
        s = collections.Counter()
        for w, x in v.items():
            for j, y in where[w]:
                if j != k:
                    s[j] += x * y
        near[k] = [
            (j, x, sorted(vec[k].keys() & vec[j].keys(), key=lambda w: -vec[k][w] * vec[j][w])[:4]) for j, x in s.most_common(6) if x > 0.09
        ]
    return near


def links(k):
    return {i.upper() for i in re.findall(r'\]\([A-Z_0-9]+\.md#([a-z]{1,2}\d\d)\)', NOW[k][1])} & set(NOW) - {k}


def pairs():
    """Pair of reviews -> (weight, reasons)."""
    why = collections.defaultdict(dict)
    for r in ROWS:
        rel = {}
        for m in r['maps']:
            if short(m) in NOW:
                rel[short(m)] = m['rel']
        for a in rel:
            for b in rel:
                if a < b and 'defines' in (rel[a], rel[b]):
                    both = rel[a] == rel[b]
                    if both or len(rel) <= 6:
                        why[a, b].setdefault('name', []).append(r['key'])
                        why[a, b]['both'] = why[a, b].get('both', False) or both
    for k in NOW:
        for i in links(k):
            why[tuple(sorted((k, i)))].setdefault('link', set()).add(k)
    for k, l in similar().items():
        for j, x, w in l:
            why[tuple(sorted((k, j)))]['words'] = (x, w)
    out = {}
    for (a, b), y in why.items():
        s = 2 * ('link' in y) + ('name' in y) + 2 * y.get('both', False) + 20 * y.get('words', [0])[0]
        out[a, b] = (s * (1.5 if batch(a) != batch(b) else 1), y)
    return out


def cut(P, n, seed):
    """Annealing: related reviews into the same slice, about the same length for each."""
    rnd = random.Random(seed)
    keys = [k for k in NOW if not fam(k)]
    size = {k: len(NOW[k][1]) for k in keys}
    total = sum(size.values())
    adj = {k: {} for k in keys}
    for (a, b), (w, _) in P.items():
        adj[a][b] = adj[b][a] = w
    at, load, done = {}, collections.Counter(), 0
    for k in sorted(keys, key=lambda k: (batch(k), NOW[k][0], k)):
        at[k] = min(n - 1, int(done / total * n))
        load[at[k]] += size[k]
        done += size[k]
    heat = 6.0
    for _ in range(700000):
        k = rnd.choice(keys)
        j = at[rnd.choice(list(adj[k])) if adj[k] and rnd.random() < 0.9 else rnd.choice(keys)]
        i = at[k]
        heat = max(0.05, heat * 0.999992)
        if j == i or load[j] + size[k] > total / n * 1.1 or load[i] - size[k] < total / n * 0.8:
            continue
        gain = sum(w if at[b] == j else -w if at[b] == i else 0 for b, w in adj[k].items())
        if gain > 0 or rnd.random() < math.exp(gain / heat):
            load[i] -= size[k]
            load[j] += size[k]
            at[k] = j
    own = [{k for k in keys if at[k] == i} for i in range(n)]
    # every pair goes to one slice. A review of another slice comes along as a guest
    guest, got = [set() for _ in range(n)], [[] for _ in range(n)]
    long = [sum(size[k] for k in o) for o in own]
    rest = sorted(P, key=lambda e: (-P[e][0], e))
    while rest:
        left = []
        for a, b in rest:
            c = [i for i in range(n) if {a, b} <= own[i] | guest[i]]
            if c:
                got[min(c, key=lambda i: (len(got[i]), i))].append((a, b))
            else:
                left.append((a, b))
        want = collections.Counter()
        for a, b in left:
            for i in range(n):
                if a in own[i] | guest[i]:
                    want[i, b] += P[a, b][0]
                if b in own[i] | guest[i]:
                    want[i, a] += P[a, b][0]
        if left:
            i, k = max(want, key=lambda x: (want[x] / size[x[1]] ** 0.6 / (1 + max(0, long[x[0]] - total / n * 1.5) / 20000), x))
            guest[i].add(k)
            long[i] += size[k]
        rest = left
    return own, guest, got, long


def notes():
    """What the readers of the 22 batches wrote for others: their notes and their disputes."""
    out = []
    for b in B:
        for t, two in (
            (x, two)
            for two in (False, True)
            for x in json.load(open(file(b, two), encoding='utf8')).get('disputes' if two else 'notes', [])
        ):
            refs, text = ([], t) if isinstance(t, str) else (t['refs'], t['text'])
            refs = [r for r in dict.fromkeys(list(refs) + re.findall(r'\b[A-Z]{1,2}\d\d\b', text)) if r in NOW]
            out.append({'id': f'N{len(out) + 1:03}', 'from': b + (' second reader' if two else ' author'), 'refs': refs, 'text': text})
    return out


def plan():
    P = {e: x for e, x in pairs().items() if not fam(e[0]) and not fam(e[1])}
    tries = [cut(P, SLICES, s) for s in (1, 2, 3)]
    own, guest, got, long = min(tries, key=lambda t: sum(t[3]) + 3 * max(t[3]))
    slices = {
        f'S{i + 1:02}': {'own': sorted(own[i]), 'guests': sorted(guest[i]), 'pairs': [f'{a} {b}' for a, b in sorted(got[i])], 'notes': []}
        for i in range(SLICES)
    }
    rest = []
    for x in notes():
        real = [r for r in x['refs'] if not fam(r)]
        if real and not re.search(r'COVERAGE_MATRIX|is new and need|are new and need', x['text']):
            s = max(slices, key=lambda s: (len(set(real) & set(slices[s]['own'])), len(set(real) & set(slices[s]['guests']))))
            slices[s]['notes'].append(x)
        else:
            rest.append(x)
    groups, size = [[]], lambda ts: sum(len(NOW[k][1]) for k in {k for t in ts for k in links(t)} | set(ts))
    families = sorted(k for k in NOW if fam(k))
    for t in families:
        if size(groups[-1] + [t]) > size(families) / 2.4:
            groups.append([])
        groups[-1].append(t)
    for i, own in enumerate(groups):  # a family is read against the reviews that its text links
        s = f'S{SLICES + 1 + i:02}'
        to = {t: sorted(k for k in links(t) if k not in own) for t in own}
        slices[s] = {
            'own': own,
            'guests': sorted({k for l in to.values() for k in l}),
            'pairs': [f'{t} {k}' for t in own for k in to[t]] + [f'{t} {k}' for t in own for k in links(t) if k in own and t < k],
            'notes': [x for x in rest if any(r in own for r in x['refs'])],
        }
        rest = [x for x in rest if x not in slices[s]['notes']]
    slices['rest'] = {'notes': rest}
    PLAN.write_text(json.dumps(slices, ensure_ascii=False, indent=1) + '\n', encoding='utf8')
    print(len(P), 'pairs')
    for s, v in slices.items():
        if s != 'rest':
            c = collections.Counter(map(batch, v['own']))
            size = lambda ks: sum(len(NOW[k][1]) for k in ks) // 1000
            print(
                s,
                len(v['own']),
                'own',
                size(v['own']),
                'kB',
                len(v['guests']),
                'guests',
                size(v['guests']),
                'kB',
                len(v['pairs']),
                'pairs',
                len(v['notes']),
                'notes',
                dict(c.most_common(5)),
            )
    print('notes left', len(slices['rest']['notes']))


# ---------------------------------------------------------------- dossiers
def chain(keys, P):
    """An order that keeps related reviews next to each other."""
    left, out = set(keys), []
    w = collections.defaultdict(dict)
    for (a, b), (x, _) in P.items():
        w[a][b] = w[b][a] = x
    while left:
        near = [(sum(w[k].get(o, 0) / (1 + i) for i, o in enumerate(reversed(out[-6:]))), k) for k in left]
        best = max(near)[1] if out and max(near)[0] else min(left, key=lambda k: (batch(k), k))
        out.append(best)
        left.remove(best)
    return out


def write(ids):
    slices = json.load(open(PLAN, encoding='utf8'))
    P = pairs()
    OUT.mkdir(parents=True, exist_ok=True)
    for s in ids or [s for s in slices if s != 'rest']:
        v = slices[s]
        own, guests = set(v['own']), set(v['guests'])
        t = [
            f'# Dossier {s}',
            '',
            f"**Own reviews** ({len(own)}): {' '.join(v['own'])}",
            '',
            f"**Guests** ({len(guests)}): {' '.join(v['guests'])}",
            '',
        ]
        t += [
            '## Pairs',
            '',
            'For each review its partners with the reason: `→` it links the partner, `←` the partner links it, `=` both define the same manuscript name, `~` one defines a name that the other illustrates or compares, “…” rare words they share. Every pair stands here once.',
            '',
        ]
        by = collections.defaultdict(list)
        for e in v['pairs']:
            a, b = e.split()
            if a not in own:
                a, b = b, a
            y = P.get(tuple(sorted((a, b))), (0, {}))[1]
            m = ('→' if a in y.get('link', ()) else '') + ('←' if b in y.get('link', ()) else '')
            m += ' ' + ('=' if y.get('both') else '~') + ' ' + ', '.join(y['name'][:3]) if 'name' in y else ''
            m += ' “' + '”, “'.join(y['words'][1]) + '”' if 'words' in y else ''
            by[a].append(f'  - {b} {m.strip()}')
        for a in chain(by, P):
            t += [f'- **{a}**' + ('' if a in own else ' (guest)'), *by[a]]
        t += ['', '## Notes that earlier readers left for others', '']
        t += [f"- **{x['id']}** ({x['from']}; {' '.join(x['refs'])}) {x['text']}" for x in v['notes']] or ['None.']
        if any(map(fam, own)):
            t += [
                '',
                '## Reviews that name a family in their heading',
                '',
                'The family has to cover them: its Range line or its table names the kind of object.',
                '',
            ]
            for f in sorted(own):
                t.append(f'- **{f}**')
                for k in NOW:
                    line = next((l for l in NOW[k][1].splitlines()[3:8] if f'#{f.lower()})' in l), None)
                    if line and not fam(k):
                        t.append(f"  - {k} {re.sub(r' · .[T]..].*', '', line)}")
        order = chain(own | guests, P)
        t += ['', '## Heads of the pages', '']
        for p in dict.fromkeys(NOW[k][0] for k in order if k in own):
            t.append(f"**{p}** {' '.join(l for l in HEAD[p].splitlines()[1:] if l.strip() and not l.startswith('[Coverage]'))}\n")
        t += [
            '',
            '## Reviews',
            '',
            'In an order that keeps related ones together. A guest belongs to another slice and is here for its pairs.',
            '',
        ]
        for k in order:
            t.append(f"<!-- {NOW[k][0]}.md{'' if k in own else ' · guest'} -->\n{NOW[k][1].rstrip()}\n")
        text = '\n'.join(t)
        (OUT / f'{s}.md').write_text(text, encoding='utf8')
        print(s, len(text.encode()) // 1000, 'kB')


# ---------------------------------------------------------------- the files of the readers
def from_docs(at, t):
    """A change of a page under docs/review writes its links as that page does. The check wants them from docs/."""
    folder = os.path.dirname(at[5:]) if at.startswith('page:review/') else ''
    return re.sub(r'\]\((?!\w+:|#)([^()\s]+)\)', lambda g: f']({os.path.normpath(os.path.join(folder, g[1]))})', t) if folder else t


def apply_now(d):
    """The present sections and page texts with the edits of a file. Reports an edit that does not fit."""
    S = {k: t for k, (_, t) in NOW.items()}
    pages = {}
    for i, e in enumerate(d.get('edits', [])):
        at, c = e.get('at', ''), f"edit {i} ({e.get('at')})"
        if at in FIXED:
            bad(c, 'has to stay as it is, write an ask')
        elif at.startswith('page:'):
            path = ROOT / 'docs' / f'{at[5:]}.md'
            if not path.exists() or not OPEN_PAGES.fullmatch(at[5:]):
                bad(c, 'unknown page' if not path.exists() else 'claims rest on this page, write an ask')
                continue
            t = pages.setdefault(at[5:], path.read_text(encoding='utf8'))
            inside = any(e.get('old', '\0') in S[k] for k, (p, _) in NOW.items() if p == at[5:])
            if t.count(e.get('old') or '\0') != 1:
                bad(c, f"\"old\" occurs {t.count(e.get('old') or chr(0))} times on the page")
            elif inside:
                bad(c, 'stands in a review, name the review in "at"')
            else:
                pages[at[5:]] = t.replace(e['old'], e['new'])
        elif at not in S:
            bad(c, 'unknown section')
        elif 'range' in e:
            if '**Range.**' in S[at]:
                bad(c, 'has a Range line already, change it with old and new')
            else:
                S[at] = validate.put_range(S[at], e['range'])
        elif S[at].count(e.get('old') or '\0') != 1:
            bad(c, f"\"old\" occurs {S[at].count(e.get('old') or chr(0))} times in {at}")
        else:
            S[at] = S[at].replace(e['old'], e['new'])
    return S


def reader(s, d):
    slices = json.load(open(PLAN, encoding='utf8'))
    v = slices.get(s, {'own': [], 'pairs': [], 'notes': []})
    if d.get('batch') != s:
        bad('batch must be', s)
    ids = {k: p for k, (p, _) in NOW.items()}
    for i, e in enumerate(d.get('edits', [])):
        check_edit(e, f"edit {i} ({e.get('at')})")
        links_ok(from_docs(e.get('at') or '', e.get('range') or e.get('new') or ''), f'edit {i}', ids, {})
        for f in ('old', 'new'):  # the packet quotes these words, and half a link cannot be quoted
            if re.search(r'\]\(|\.md#|\.md\)', re.sub(r'\[[^\[\]]*\]\([^()\s]*\)', '', e.get(f) or '')):
                bad(f'edit {i}: {f} begins or ends inside a link, take the whole link')
        if not e.get('with'):
            bad(f'edit {i} needs "with", the reviews or places it was compared with')
    S = apply_now(d)
    for k in {e.get('at') for e in d.get('edits', [])} & set(S):
        g = re.search(r'\*\* · ([OQX]\d\d-\d{3}) · MSC', S[k])
        shape(S[k] if S[k].endswith('\n') else S[k] + '\n', k, g[1] if g else k)
        g = re.search(r'(?m)^\*\*Range\.\*\* (.+)$', S[k])
        if g and len(g[1]) > 1100:
            bad(k, f'Range line is longer than 1100 characters ({len(g[1])})')
    have = {(a, b): t for a, l in d.get('pairs', {}).items() for b, t in l.items()}
    want = {frozenset(e.split()) for e in v['pairs']}
    if {frozenset(e) for e in have} != want or len(have) != len(want):
        miss = [' '.join(sorted(e)) for e in want - {frozenset(e) for e in have}]
        bad(
            'pairs: one verdict each. Missing',
            len(miss),
            miss[:12],
            'extra',
            [' '.join(e) for e in have if frozenset(e) not in want][:12],
            'given',
            len(have),
            'of',
            len(want),
        )
    seen = json.dumps([d.get('edits', []), d.get('asks', [])], ensure_ascii=False)
    for (a, b), t in have.items():
        if not isinstance(t, str) or t.split(':')[0] not in VERDICTS:
            bad(f'pair {a} {b} must start with one of', VERDICTS)
        elif t.startswith('conflict') and not (a in seen and b in seen):
            bad(f'pair {a} {b} is a conflict without an edit or an ask that names both')
    if set(d.get('notes', {})) != {x['id'] for x in v['notes']}:
        bad('notes: one answer each, wanted', sorted({x['id'] for x in v['notes']} ^ set(d.get('notes', {}))))
    for k, t in d.get('notes', {}).items():
        if not isinstance(t, str) or t.split(':')[0] not in ('done', 'edit', 'declined', 'ask'):
            bad(k, 'must start with done, edit, declined or ask')
    facts = d.get('facts', [])
    for x in facts:
        if not (isinstance(x, list) and len(x) == 4 and x[0] in NOW and x[1] in FACTS and all(isinstance(y, str) and y.strip() for y in x)):
            bad('fact must be [review, kind, notion, statement]', x)
        elif len(x[3]) > 260:
            bad('fact is longer than 260 characters', x[0], x[2])
    none = [k for k in v['own'] if k not in {x[0] for x in facts if isinstance(x, list) and x}]
    if none:
        bad('no fact for', len(none), 'own reviews', none[:12])
    byk = {r['key']: r for r in ROWS}
    if set(d.get('uses', {})) != set(v.get('uses', [])):
        bad('uses: one verdict for each name of the list, wanted', sorted(set(v.get('uses', [])) ^ set(d.get('uses', {})))[:12])
    if set(d.get('verdicts', {})) != set(v.get('judge', [])):
        miss = sorted(set(v.get('judge', [])) - set(d.get('verdicts', {})))
        bad(
            'verdicts: one for each claim, page, chart, row or entry. Missing',
            len(miss),
            miss[:12],
            'extra',
            sorted(set(d.get('verdicts', {})) - set(v.get('judge', [])))[:12],
        )
    for k, t in d.get('verdicts', {}).items():
        if not isinstance(t, str) or t.split(':')[0] not in JUDGE or len(t) < 12:
            bad('verdicts', k, 'must start with one of', JUDGE, 'and name what it was compared with')
    after = {k: r['resolution'] for k, r in byk.items()} | {x.get('key'): x.get('status') for x in d.get('names', [])}
    for k, t in d.get('uses', {}).items():
        if not isinstance(t, str) or t.split(':')[0] not in USES or len(t) < 20:
            bad('uses', k, 'must start with one of', USES, 'and give the reason')
        elif (t.split(':')[0] == 'ambiguous') != (after.get(k) == 'ambiguous'):
            bad('uses', k, 'is', t.split(':')[0], 'and the status of the name is', after.get(k), '. Change one of the two')
    for x in d.get('names', []):
        k = x.get('key')
        if k not in byk:
            bad('unknown name', k)
            continue
        if x.get('status') not in ('resolved', 'partial', 'ambiguous') or x.get('how') not in (
            'linked',
            'widened',
            'new',
            'readings',
            'open',
        ):
            bad(k, 'needs status and how')
        rel = {short(m): m['rel'] for m in byk[k]['maps']} | {m[0]: m[1] for m in x.get('maps', [])}
        if set(rel.values()) - set(REL) or not set(m[0] for m in x.get('maps', [])) <= KNOWN:
            bad(k, 'maps must be [ID, relation]')
        if x.get('status') == 'resolved' and 'defines' not in rel.values():
            bad(k, 'resolved needs a review that defines the name')
        if x.get('status') != 'resolved':
            text_ok(x.get('reason'), k + ' reason', 274)
        text_ok(x.get('covers'), k + ' covers')
        text_ok(x.get('why'), k + ' why')
    for i, x in enumerate(d.get('asks', [])):
        if not x.get('refs'):
            bad(f'ask {i} needs refs')
        text_ok(x.get('text'), f'ask {i}')
    queue = (ROOT / 'docs/review/REVIEW_QUEUE.md').read_text(encoding='utf8')
    for q, x in d.get('questions', {}).items():
        if f'<a id="{q}"></a>' not in queue or x.get('state') not in ('answered', 'needed'):
            bad('question', q, 'is not in the queue, or its state is neither answered nor needed')
        text_ok(x.get('how'), f'question {q}')
    lines = json.load(open(D / 'asks.json', encoding='utf8'))
    for i, x in enumerate(d.get('oldAsks', [])):
        if sum(y['text'].startswith(x.get('text') or '\0') for y in lines) != 1:
            bad(f'oldAsks {i}: "text" has to be the beginning of one line of r-09b.md, after the colon')
        text_ok(x.get('why'), f'oldAsks {i} why')
        if x.get('new'):
            text_ok(x['new'], f'oldAsks {i} new')
    for i, x in enumerate(d.get('implications', [])):
        implication(x, i, ids)
    for i, t in enumerate(d.get('tests', [])):
        if t.get('review') not in NOW or not t.get('title') or 'assert' not in t.get('code', '') or len(t['code'].splitlines()) > 25:
            bad(f'test {i} needs review, title and at most 25 lines of code with an assertion')
        else:
            run(t['code'], f'test {i}')


def together(ids):
    S = {k: t for k, (_, t) in NOW.items()}
    P, touched, clash = {}, collections.defaultdict(list), 0
    done = {l.split()[0] for l in (D / 'published.txt').read_text(encoding='utf8').splitlines() if l.strip()} & set(ids)
    if done:
        print(' '.join(sorted(done)), 'published, so the present text has these changes')
    for s in [s for s in ids if s not in done]:
        d = json.load(open(file(s), encoding='utf8'))
        if file(s, True).exists():
            try:
                d = both(d, json.load(open(file(s, True), encoding='utf8')))
            except (ValueError, KeyError):
                print(s, 'has an unfinished second reading, taken as the first reader left it')
        for i, e in enumerate(d['edits']):
            at, box = e['at'], S
            if at.startswith('page:'):
                P.setdefault(at, (ROOT / 'docs' / f'{at[5:]}.md').read_text(encoding='utf8'))
                box = P
            new = f"**Range.** {e['range']}" if 'range' in e else e['new']
            if 'range' in e and '**Range.**' not in S[at]:
                S[at] = validate.put_range(S[at], e['range'])
            elif 'old' in e and box[at].count(e['old']) == 1:
                box[at] = box[at].replace(e['old'], e['new'])
            else:
                clash += 1
                print(f"CLASH {s} {i} {at}\n  old: {e.get('old', 'a Range line')[:300]}\n  new: {new[:300]}")
                for q, j, f in touched[at]:
                    print(f"  before it {q} {j}: {(f.get('new') or f.get('range'))[:300]}")
            touched[at].append((s, i, e))
    t = ['# Every changed review as it would stand', '']
    for at in sorted(touched, key=lambda k: (k.startswith('page:'), NOW.get(k, ('',))[0], k)):
        t += [f"<!-- {at}: " + ', '.join(f'{s} edit {i}' for s, i, _ in touched[at]) + ' -->', S[at].rstrip() if at in S else '', '']
    f = OUT / f'together-{ids[-1]}.md'
    f.with_suffix('.tmp').write_text('\n'.join(t), encoding='utf8')
    f.with_suffix('.tmp').replace(f)
    several = [at for at, l in touched.items() if len({s for s, _, _ in l}) > 1]
    print(
        sum(map(len, touched.values())),
        'changes in',
        len(touched),
        'places,',
        len(several),
        'places changed by several slices:',
        ' '.join(several),
    )
    print(clash, 'changes do not fit any more')


def sample(s):
    """Pairs without a finding, chosen by lot, so that the share of missed contradictions can be estimated. A slice that compares the
    whole register has items instead of pairs: names, claims, pages, implications, facts, charts or questions."""
    d = json.load(open(file(s), encoding='utf8'))
    items = json.load(open(PLAN, encoding='utf8')).get(s, {}).get('items')
    if items:
        found = json.dumps([d.get(f) for f in ('edits', 'names', 'asks', 'questions', 'oldAsks')], ensure_ascii=False)
        free = [i for i in items if not re.search(rf'(?<![\w-]){re.escape(i)}(?![\w-])', found)]
        return random.Random(s).sample(free, min(12, len(free)))
    said = sorted((' '.join(sorted((a, b))), t.split(':')[0]) for a, l in d.get('pairs', {}).items() for b, t in l.items())
    rnd = random.Random(s)
    near, far = [e for e, t in said if t in ('same', 'translated')], [e for e, t in said if t == 'apart']
    few = rnd.sample(far, min(3, len(far)))
    return rnd.sample(near, min(12 - len(few), len(near))) + few


def second(s, x):
    d = json.load(open(file(s), encoding='utf8'))
    again = {' '.join(sorted(e.split())): t for e, t in x.get('reread', {}).items()}
    if set(sample(s)) - set(again):
        bad('reread: a word on each pair or line of the sample, missing', sorted(set(sample(s)) - set(again)))
    more = [y for f in ('names', 'questions', 'oldAsks') for y in x.get(f, []) if y.get('verdict') == 'add']
    for e, t in again.items():
        if t.split(':')[0] not in ('agree', 'missed'):
            bad('reread', e, 'must start with agree or missed')
        elif t.startswith('missed') and not (x.get('added') or x.get('addedAsks') or more):
            bad('reread', e, 'is missed without an entry in added or addedAsks, or one with the verdict add')
    for f, want in (
        ('edits', range(len(d['edits']))),
        ('names', [n['key'] for n in d.get('names', [])]),
        ('asks', range(len(d.get('asks', [])))),
        ('questions', list(d.get('questions', {}))),
        ('oldAsks', range(len(d.get('oldAsks', [])))),
    ):
        have = [y.get('index', y.get('key')) for y in x.get(f, []) if y not in more]
        if {y.get('key') for y in more if f != 'oldAsks' and y in x.get(f, [])} & set(want):
            bad(f, ': the first reader has this entry, amend it in place of adding it')
        if sorted(map(str, have)) != sorted(map(str, want)):
            bad(f, ': one verdict each, missing', sorted(set(want) - set(have), key=str), 'extra', sorted(set(have) - set(want), key=str))
        for y in x.get(f, []):
            if y.get('verdict') not in ('accept', 'amend', 'reject') + (('add',) if y in more else ()) or not y.get('why'):
                bad(f, y.get('index', y.get('key')), 'needs a verdict and why')
            if y.get('verdict') == 'amend' and not AMENDS & set(y):
                bad(f, y.get('index', y.get('key')), 'amend needs the corrected text')
    known = {frozenset((a, b)) for a, l in d.get('pairs', {}).items() for b in l}
    for e, t in x.get('pairs', {}).items():
        if frozenset(e.split()) not in known or t.split(':')[0] not in VERDICTS:
            bad('pairs', e, 'is no pair of this slice, or its verdict is not one of', VERDICTS)
    if validate.P:
        return
    reader(s, both(d, x))
    if any('is a conflict without' in y for y in validate.P):
        bad('If the edit of a pair is rejected, give the right verdict of the pair in "pairs": {"A B": "same: ..."}')


def asks(slices):
    """A question gets into the packet through asks.json. The integrator reads the text before it is added there."""
    have = {(x['batch'], x['text']) for x in json.load(open(D / 'asks.json', encoding='utf8'))}
    out = []
    for s in slices:
        d = json.load(open(file(s), encoding='utf8'))
        two = file(s, True)
        d = both(d, json.load(open(two, encoding='utf8'))) if two.exists() else d
        out += [dict(batch=s, refs=x['refs'], text=x['text'], queue=x['queue']) for x in d.get('asks', []) if (s, x['text']) not in have]
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else ''
    if what == 'plan':
        plan()
    elif what == 'write':
        write(sys.argv[2:])
    elif what == 'sample':
        print('\n'.join(sample(sys.argv[2])))
    elif what == 'asks':
        asks(sys.argv[2:])
    elif what == 'together':
        together(sys.argv[2:])
    elif what == 'check':
        s, two = sys.argv[2], '--second' in sys.argv
        try:
            d = json.load(open(file(s, two), encoding='utf8'))
        except Exception as e:
            sys.exit(f'cannot read the file: {e}')
        (second if two else reader)(s, d)
        print('\n'.join(validate.P) if validate.P else 'OK')
        sys.exit(bool(validate.P))
    else:
        print(__doc__)
