#!/usr/bin/env python3
"""across.py names | claims | heads | implications | facts | charts | questions   write the dossiers that compare the whole register at once.

consistency.py puts related reviews side by side. This script sorts one kind of statement from all of them by its subject, so
that a contradiction shows even where nobody saw a relation. Each dossier gets a name after the slices, S19 and up, and an entry
without pairs in consistency.json. CONSISTENCY.md, section "Across the slices", is the contract.
"""

import collections, json, math, os, re, sys
from consistency import HEAD, NOW, OUT, PLAN, ROOT, ROWS, SLICES, fam, short, words
from plan import B
from validate import file

CHARTS = ROOT / 'docs/review/charts'
FIRST = SLICES + 4  # S16 to S18 are the families


def bag(text, extra=()):
    c = collections.Counter(words(re.sub(r'\\operatorname|\\mathcal|\\mathbb|\\mathrm|[$\\{}]', ' ', text)))
    c.update(extra)
    return c


def order(bags):
    """Keys in an order that puts similar ones next to each other, and the similarity to the one before."""
    spread = collections.Counter(w for c in bags.values() for w in c)
    n = len(bags)
    vec = {}
    for k, c in bags.items():
        v = {w: (1 + math.log(m)) * math.log(1 + n / spread[w]) for w, m in c.items()}
        size = math.sqrt(sum(x * x for x in v.values())) or 1
        vec[k] = {w: x / size for w, x in v.items()}
    where = collections.defaultdict(list)
    for k, v in vec.items():
        for w, x in v.items():
            where[w].append((k, x))
    left, out, last = dict.fromkeys(bags), [], []
    while left:
        s = collections.Counter()
        for i, k in enumerate(reversed(last[-4:])):
            for w, x in vec[k].items():
                if spread[w] < n / 8:
                    for j, y in where[w]:
                        if j in left:
                            s[j] += x * y / (1 + i / 2)
        k, x = max(s.items(), key=lambda t: t[1]) if s else (next(iter(left)), 0)
        if x < 0.12:
            k = next(iter(left))
        out.append((k, x))
        last.append(k)
        del left[k]
    return out


def title(k):
    return re.search(r'(?m)^\*\*(.+?)\*\*', NOW[k][1])[1]


def save(s, name, text, items, **more):
    """items: the names, claims, pages or lines of the dossier, from which consistency.py sample draws a lot for the second reader.
    judge: those that need a verdict of the first reader. uses: the names whose word has several uses."""
    plan = json.load(open(PLAN, encoding='utf8'))
    plan[s] = {'about': name, 'own': [], 'guests': [], 'pairs': [], 'notes': [], 'items': list(items), **more}
    plan['rest'] = plan.pop('rest')
    new = PLAN.with_suffix('.tmp')  # a reader may be checking a file at this moment
    new.write_text(json.dumps(plan, ensure_ascii=False, indent=1) + '\n', encoding='utf8')
    os.replace(new, PLAN)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f'{s}.md').write_text(f'# Dossier {s} · {name}\n\n{text}\n', encoding='utf8')
    print(s, name, len(text.encode()) // 1000, 'kB')


def said(words_):
    """Notes and disputes of all readers that name one of these words."""
    out = []
    for f in [p for b in [*B, *(f'S{i:02}' for i in range(1, 60))] for p in (file(b), file(b, True)) if p.exists()]:
        d = json.load(open(f, encoding='utf8'))
        for x in (list(d.get('notes', [])) if isinstance(d.get('notes'), list) else []) + d.get('disputes', []):
            t = x if isinstance(x, str) else f"({' '.join(x['refs'])}) {x['text']}"
            if re.search(words_, t):
                out.append(f'- {f.stem}: {t}')
    return out


# ---------------------------------------------------------------- names and statuses
USES = re.compile(
    r'(?i)\b(?:(?:two|three|four|five|six|several|other|different|further|narrower|wider|both|another|second|third|neighboring) '
    r'(?:\w+ ){0,2}(?:uses?|meanings?|senses?|notions?|definitions?|readings?)\b|(?:words?|names?|terms?|phrase) (?:\S+ ){0,4}'
    r'(?:has|have|also|means?|covers?|is used|are used|belongs?)\b|(?:some|other|many) (?:authors|texts)|authors who|also called'
    r'|no standard definition|usual meaning|strict use|does not say which)'
)


def uses(t):
    """The sentences of a review that name several uses of its word."""
    s = [re.sub(r'\]\([^)]*\)', ']', x.strip()) for x in re.split(r'(?<=[.!?])\s+(?=[A-Z“])|\n', t) if USES.search(x)]
    return ' … '.join(x[:300] for x in s[:5])


def names(s):
    r06 = (CHARTS / 'r-06.md').read_text(encoding='utf8').split('## What a status means')[1].split('\n## ')[0].strip()
    t = [
        '## What a status means',
        '',
        r06,
        '',
        'When authors use a name in several ways, it is `resolved` in three cases: the uses are variants of one definition and the review states the condition of each, the words around the name in the manuscript fit only the use that the review defines, or the manuscript asks for several notions and each of them is defined. When two or more uses are current, none is a case of another and the words around the name fit more than one, the name is `ambiguous`, and the author gets a question.',
        '',
    ]

    def line(c):
        by = collections.defaultdict(list)
        for m in c['maps']:
            by[m['rel']].append(('record ' if m['type'] == 'record' else '') + short(m))
        where = ' · '.join(f"{r} {' '.join(v)}" for r, v in by.items())
        return f"- **{c['key']}** “{c['spelling']}” · {c['resolution']} · {where}" + (f" · {c['reason']}" if c.get('reason') else '')

    t += ['## Notes of earlier readers on a status', ''] + said(r'\b(status|resolved|ambiguous|partial)\b')
    t += [
        '',
        '## Names whose defining review speaks of several uses',
        '',
        'One verdict for each of them goes into `uses`: `one`, `variants`, `usual`, `asked` or `ambiguous`, with the reason. The review names its uses in the sentences quoted here and often in a table below them.',
        '',
    ]
    byk = {c['key']: c for c in ROWS}
    several = {
        k: {short(m): uses(NOW[short(m)][1]) for m in c['maps'] if m['rel'] == 'defines' and short(m) in NOW} for k, c in byk.items()
    }
    several = {k: {r: x for r, x in v.items() if x} for k, v in several.items() if not k.endswith('#scope')}
    several = {k: v for k, v in several.items() if v}
    for k, v in several.items():
        t.append(f"- **{k}** “{byk[k]['spelling']}” · {byk[k]['resolution']} · " + ' '.join(f'**{r}:** {x}' for r, x in v.items()))
    t += ['', '## All names of the intake, similar ones together', '']
    bags = {
        k: bag(
            c['spelling'] + ' ' + ' '.join(title(short(m)) for m in c['maps'] if short(m) in NOW and m['rel'] == 'defines'),
            [short(m) for m in c['maps']],
        )
        for k, c in byk.items()
    }
    for k, x in order(bags):
        t += ([''] if x < 0.12 else []) + [line(byk[k])]
    save(s, 'Names and statuses', '\n'.join(t), sorted(byk), uses=sorted(several))


# ---------------------------------------------------------------- claims and records
def claims(slots):
    C = [json.loads(l) for l in (ROOT / 'data/claims/claims.jsonl').read_text(encoding='utf8').splitlines() if l.strip()]
    R = {r['id']: r for r in json.load(open(ROOT / 'data/entities/records.json', encoding='utf8'))['records']}
    near = collections.defaultdict(set)
    for c in ROWS:
        ids = [short(m) for m in c['maps']]
        for m in c['maps']:
            if m['type'] == 'record':
                near[m['to']] |= {i for i in ids if i in NOW and not fam(i)}
    by = collections.defaultdict(list)
    for c in C:
        by[f"{c['subject']['type']} {c['subject']['ref']}"].append(c)
    reviews = lambda refs: list(dict.fromkeys(k for r in refs for k in sorted(near[r])))
    size = lambda refs: sum(len(NOW[k][1]) for k in reviews(refs))
    parts, refs = [[]], []
    for k in by:
        refs.append(k.split()[1])
        if size(refs) > size([x.split()[1] for x in by]) / len(slots) * len(parts):
            parts.append([])
        parts[-1].append(k)
    for s, part in zip(slots, parts):
        subjects(s, part, by, R, near, reviews)


def subjects(s, part, by, R, near, reviews):
    t = ['## Records, their claims and the reviews that a name of the manuscript puts beside them', '']
    for k in part:
        l, ref = by[k], k.split()[1]
        r = R.get(ref)
        t.append(f"### {k}" + (f" · {r['name']} · {r['kind']}" if r else ''))
        if r:
            t += [r.get('text', ''), 'Reviews: ' + (' '.join(sorted(near[ref])) or 'none')]
        for c in l:
            v = c['value'] if isinstance(c['value'], str) else json.dumps(c['value'], ensure_ascii=False)
            lane = f" [{c['subject']['lane']}]" if c['subject'].get('lane') else ''
            t.append(f"- {c['id']}{lane} {c['predicate']}: {v} · {c['hypotheses']} · {c['mathStatus']}, {c['editStatus']}")
        t.append('')
    t += ['## The reviews', '']
    for k in reviews([k.split()[1] for k in part]):
        t.append(f'<!-- {NOW[k][0]}.md -->\n{NOW[k][1].rstrip()}\n')
    ids = sorted(c['id'] for k in part for c in by[k])
    save(s, f'Claims and records, {part[0]} to {part[-1]}', '\n'.join(t), ids, judge=ids)


# ---------------------------------------------------------------- introductions of the pages, matrix paragraphs, register tables
def heads(s, pages, more):
    m = (ROOT / 'docs/COVERAGE_MATRIX.md').read_text(encoding='utf8')
    paras = [p for p in m.split('\n\n') if not p.startswith(('|', '<!--', '#', '**['))]
    t = ['## Paragraphs of COVERAGE_MATRIX.md that name a review of these pages', '']
    ids = {k for k in NOW if NOW[k][0] in pages}
    for p in paras:
        if set(re.findall(r'\b[A-Z]{1,2}\d\d\b', p)) & ids or any(q in p for q in pages):
            t += [p, '']
    t += said(r'COVERAGE_MATRIX')
    for f in more:
        t += ['', f'## {f}.md', '', (ROOT / f'docs/{f}.md').read_text(encoding='utf8').split('\n', 1)[1].strip()]
    t += ['', '## The pages: the introduction, then title and general part of each review', '']
    for p in pages:
        t += [f'### {p}', '', '\n'.join(l for l in HEAD[p].splitlines()[1:] if l.strip() and not l.startswith('[Coverage]')), '']
        for k in NOW:
            if NOW[k][0] == p:
                x = NOW[k][1]
                g = re.search(r'(?m)^\*\*Range\.\*\* .+$', x)
                row = re.search(r'(?m)^\| Structure \| (.+) \|$', x)
                scope = re.search(r'(?m)^\*\*Scope\.\*\* .+$', x)
                model = [l for l in x.split('\n| ')[0].splitlines()[4:] if l.strip() and not l.startswith('**Range.**')]
                t.append(f'- **{k}** {title(k)} · {" ".join(model)[:400]} · Structure: {row[1] if row else "none"}')
                t += [f'  {y[0]}' for y in (g, scope) if y]
        t.append('')
    save(s, 'Introductions, ' + pages[0] + ' to ' + pages[-1], '\n'.join(t), pages, judge=pages)


# ---------------------------------------------------------------- implications
def implications(s):
    rows = {}
    for p in sorted(CHARTS.glob('r-0*-ledger.md')):
        for l in p.read_text(encoding='utf8').split('## Implications read in both directions')[1].splitlines()[4:]:
            c = [x.strip() for x in re.split(r'(?<!\\)\|', l)[1:-1]]
            if len(c) == 6:
                rows[f'{p.stem[:-7]} {c[0]} {len(rows)}'] = c
    t = [
        'Each line: its number, the packet, the review, the implication, where it holds, and whether the converse holds. The witness stands in the ledger of the packet, `docs/review/charts/<packet>-ledger.md`. Similar implications follow each other.',
        '',
    ]
    ids = []
    for k, x in order({k: bag(' '.join(c[1:4]), [c[0]]) for k, c in rows.items()}):
        c = [re.sub(r'\]\([^)]*\)', ']', y) for y in rows[k]]
        ids.append(f'imp-{len(ids) + 1:03}')
        t += ([''] if x < 0.12 else []) + [f"- {ids[-1]} {k.split()[0]} **{c[0]}** {c[1]} ⇒ {c[2]} · on {c[3]} · converse {c[4]}"]
    save(s, 'Implications', '\n'.join(t), ids)


# ---------------------------------------------------------------- the thirteen charts, and the questions for a person
def cited(text):
    """Reviews that a text names, also in a range like LC01 to LC05."""
    out = []
    for a, b in re.findall(r'\b([A-Z]{1,2}\d\d)\b(?:\](?:\([^)]*\))? to \[?([A-Z]{1,2}\d\d))?', text):
        run = [f'{a[:-2]}{i:02}' for i in range(int(a[-2:]), int(b[-2:]) + 1)] if b and a[:-2] == b[:-2] else [a]
        out += [k for k in run if k in NOW]
    return list(dict.fromkeys(out))


def with_reviews(s, name, t, ids, items):
    t += ['', '## The reviews', ''] + [f'<!-- {NOW[k][0]}.md -->\n{NOW[k][1].rstrip()}\n' for k in ids]
    save(s, name, '\n'.join(t), items, judge=items)


def charts(slots):
    files = sorted(CHARTS.glob('chart-*.md'))
    both = (CHARTS / 'r-09-charts.md').read_text(encoding='utf8').split('\n', 1)[1].strip().replace('\n## ', '\n### ')
    floor = {k: re.search(r'\*\* · (Q(?:06|07|10)-\d{3}) · ', NOW[k][1]) for k in NOW}
    ids = {f: cited(f.read_text(encoding='utf8')) for f in files}
    for l in both.splitlines():  # a row of the comparison puts its reviews beside its charts
        for n in re.findall(r'\bC(\d\d)\b', l):
            ids[files[int(n) - 1]] += cited(l)
    for k, g in floor.items():
        if g and g[1][:3] == 'Q07':  # the intake row of a chart has its number
            ids[files[min(int(g[1][4:]), len(files)) - 1]].append(k)
    rows, lines, table = [[], []], [], False
    for l in both.splitlines():  # every row of the comparison gets a number and belongs to the half of the first chart that it names
        if table and l.startswith('| '):
            n = re.search(r'\bC(\d\d)\b', l)
            i = f'row-{sum(map(len, rows)) + 1:03}'
            rows[bool(n) and int(n[1]) > 7].append(i)
            l = f'{i} {l}'
        table = l.startswith('|---') or (table and l.startswith(('| ', 'row-')))
        lines.append(l)
    half = [files[:7], files[7:]]
    rest = [k for k, g in floor.items() if g and not any(k in v for v in ids.values())]
    for s, fs, mine in zip(slots, half, rows):
        t = [
            y
            for f in fs
            for y in (f'## {f.stem}.md', '', f.read_text(encoding='utf8').split('\n', 1)[1].strip().replace('\n## ', '\n### '), '')
        ]
        t += ['## r-09-charts.md', '', f'A verdict is wanted for the charts above and for these rows: {" ".join(mine)}', '', *lines]
        own = [k for f in fs for k in ids[f]] + [k for k in rest if (k[:2] == 'SC') == (fs is half[1])]
        name = f'Charts C{fs[0].stem[-2:]} to C{fs[-1].stem[-2:]} and the reviews of the same settings'
        with_reviews(s, name, t, list(dict.fromkeys(own)), [f.stem for f in fs] + mine)


def questions(slots):
    q = (ROOT / 'docs/review/REVIEW_QUEUE.md').read_text(encoding='utf8')
    a, b = q.split('\n## 10. ')
    b = b.split('\n## 11. ')[0]
    asks = (CHARTS / 'r-09b.md').read_text(encoding='utf8').split('\n## Open questions for a person\n')[1].split('\n## ')[0]
    t = ['## REVIEW_QUEUE.md, sections 1 to 9', '', a.split('\n', 1)[1].strip()]
    with_reviews(slots[0], 'Questions that wait for a person', t, cited(a), re.findall(r'<a id="([\w-]+)">', a))
    t = [
        '## REVIEW_QUEUE.md, section 10',
        '',
        b,
        '',
        '## Open questions of r-09b.md, each with the sentences of its reviews that share its words',
        '',
    ]
    ids = re.findall(r'<a id="([\w-]+)">', b)
    spread = collections.Counter(w for k in NOW for w in set(words(NOW[k][1])))
    for l in asks.strip().splitlines():
        rare = {w for w in words(l) if spread[w] < 12}
        ids.append(f'line-{len(t):04}')
        t.append(f'- {ids[-1]} {l[2:]}')
        for k in cited(l.split(': ')[0]):
            for x in re.split(r'(?<=[.!?]) (?=[A-Z])|\n', NOW[k][1]):
                if len(rare & set(words(x))) > 1:
                    t.append(f'  - {k}: {x.strip()}')
    with_reviews(slots[1], 'Settled questions, and the texts to look up', t, cited(b), ids)


# ---------------------------------------------------------------- facts of all slices
def facts(first, n):
    F, seen = {}, set()
    for i in range(1, SLICES + 4):
        if file(f'S{i:02}').exists():
            for x in json.load(open(file(f'S{i:02}'), encoding='utf8')).get('facts', []):
                if (x[0], x[2], x[3]) not in seen:
                    seen.add((x[0], x[2], x[3]))
                    F[len(F)] = x
    done = {frozenset(e.split()) for v in json.load(open(PLAN, encoding='utf8')).values() for e in v.get('pairs', [])}
    seq = order({i: bag(f'{x[2]} {x[2]} {x[3]}') for i, x in F.items()})
    total, size = sum(len(' '.join(F[i])) for i, _ in seq), 0
    parts = [[]]
    for i, x in seq:
        if size > total / n * len(parts) and x < 0.2:
            parts.append([])
        size += len(' '.join(F[i]))
        parts[-1].append((i, x))
    for j, part in enumerate(parts):
        t = [
            'Each line: its number, the review, the kind of statement, the notion and what the review says about it. Similar ones follow each other, and a blank line separates groups. A pair that a reader has already compared is no new find. The facts were written down before the changes of the first slices, so the present text of a review can already say more.',
            '',
        ]
        for i, x in part:
            k, kind, notion, text = F[i]
            t += ([''] if x < 0.2 else []) + [f'- fact-{i:04} **{k}** {kind} · {notion} · {text}']
        name = f'Definitions, conventions and numbers, part {j + 1} of {len(parts)}'
        save(f'S{first + j:02}', name, '\n'.join(t), [f'fact-{i:04}' for i, _ in part])
    print(len(F), 'facts,', len(done), 'pairs compared before')


if __name__ == '__main__':
    what = sys.argv[1:] or ['help']
    slot = lambda i: f'S{FIRST + i}'
    pages = sorted(HEAD, key=lambda p: ('OCSF'.index(p[0]), int(re.search(r'\d+', p)[0]), p))
    cut = [next(i for i, p in enumerate(pages) if p.startswith(x)) for x in ('OBJECTS_01', 'OBJECTS_16', 'CLASSIFIERS_01')] + [len(pages)]
    more = [['FOUNDATIONS', 'DIMENSIONS'], ['ARITHMETIC'], ['ONTOLOGY']]
    todo = {
        'names': lambda: names(slot(0)),
        'claims': lambda: claims([slot(1), slot(2)]),
        'heads': lambda: [heads(slot(3 + i), pages[cut[i] : cut[i + 1]], more[i]) for i in range(3)],
        'implications': lambda: implications(slot(6)),
        'facts': lambda: facts(FIRST + 7, 4),
        'charts': lambda: charts([slot(11), slot(12)]),
        'questions': lambda: questions([slot(13), slot(14)]),
    }
    for w in what:
        todo.get(w, lambda: print(__doc__))()
