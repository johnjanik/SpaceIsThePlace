"""packet9b.py   the pages r-09b.md, r-09b-ledger.md and r-09b-lookups.md, and the lines on other pages that name the packet. Called by integrate.py."""

import re, json, collections, os
from dossier import SEC, OPEN, D
from plan import AUTO, BASE

WAYS = [
    ('widened', 'The review of the name now states the general definition. Its table keeps the worked model.'),
    ('linked', 'Another review already had the missing definition.'),
    ('new', 'The name got a review of its own.'),
    ('readings', 'Several meanings are in use. Each has a definition now, and the author chooses.'),
    ('open', 'Nobody has written down a definition, or the manuscript leaves a choice that changes the mathematics.'),
    ('parts', 'The entry repeats a whole heading and has the status of its least settled part.'),
    ('later', 'Not read again yet.'),
]
DOMAIN = {
    1: 'Sets, incidence and orders',
    2: 'Topology and point-free spaces',
    3: 'Homotopy and higher spaces',
    4: 'Smooth and generalized differential geometry',
    5: 'Metric and curvature geometry',
    6: 'Probability and information',
    7: 'Affine, projective and conformal geometry',
    8: 'Differential structures and holonomy',
    9: 'Singular and stratified spaces',
    10: 'Algebraic and birational geometry',
    11: 'Symmetry and quotients',
    12: 'Arithmetic and tropical bases',
    13: 'Analytic and p-adic geometry',
    14: 'Degeneration, logarithmic and absolute geometry',
    15: 'Stacks and topoi',
    16: 'Derived and categorical geometry',
    17: 'Moduli and gauge theory',
    18: 'Arithmetic moduli and shtukas',
    19: 'Noncommutative and quantum geometry',
    20: 'Operator algebras and spectral geometry',
    21: 'Dynamics and infinite dimensions',
    22: 'Motivic and absolute geometry',
}
QN = {
    1: 'Classifiers',
    2: 'Structure groups',
    3: 'Dimension measures',
    4: 'Dimension floors',
    5: 'Points',
    6: 'Langlands settings',
    7: 'Langlands instances',
    8: 'Physics',
    9: 'Factor types',
    10: 'Spectral constructions',
    11: 'Absolute program',
}


PARTS = [
    ('o01-o03', 'O01 to O03'),
    ('o04-o06', 'O04 to O06'),
    ('o07-o09', 'O07 to O09'),
    ('o10-o12', 'O10 to O12'),
    ('o13-o15', 'O13 to O15'),
    ('o16-o18', 'O16 to O18'),
    ('o19-o22', 'O19 to O22'),
    ('q01-q05', 'Q01 to Q05'),
    ('q06-q11', 'Q06 to Q11'),
    ('x', 'Supplementary names'),
    ('t', 'T01 to T45'),
    ('pages', 'Outside the reviews'),
]
SIDE = [
    ('side-o01-o09', 'Reviews side by side, O01 to O09'),
    ('side-o10-o18', 'Reviews side by side, O10 to O18'),
    ('side-o19-o22', 'Reviews side by side, O19 to O22'),
    ('side-q01-q11', 'Reviews side by side, Q01 to Q11'),
    ('side-other', 'Reviews side by side, other pages'),
]
VERDICTS = [
    ('same', 'Both say something about the same thing, and they agree.'),
    ('translated', 'They use different conventions, and the text says how to translate.'),
    ('conflict', 'They disagreed. A change settles it, or a question asks.'),
    ('apart', 'They share a name or a word and make no statement in common.'),
]
LOOKED = [  # how a line on a printed text was settled although nobody opened the text, from the weakest to the strongest
    ('excerpt', 'Only an abstract, a table of contents or a search excerpt of the listed text itself was seen.'),
    ('quoted', 'A later text states the same, as a quotation of the listed one or as a theorem of its own. The entry names it.'),
    ('derived', 'A proof or a calculation settles the statement, so that no text is needed for it.'),
]
ACROSS = [  # the first word of a slice without pairs in consistency.json, and what its lines are
    ('Names', 'the status of all {} names'),
    ('Claims', 'the {} claims'),
    ('Introductions,', 'the introductions of {} pages'),
    ('Implications', '{} implications'),
    ('Definitions,', '{} definitions, conventions, numbers, theorems and open statements'),
    ('Charts', 'the charts C01 to C13 with their [comparison](r-09-charts.md) ({} lines)'),
    ('Questions', 'the {} questions that wait for a person'),
    ('Settled', '{} settled questions and texts to look up'),
]


def part(row):
    """The page that holds the changes of a row, so that no page gets too long to open."""
    if row[0] in 'XT':
        return row[0].lower()
    return next(p for p, _ in PARTS if '-' in p and p[0] == row[0].lower() and int(p[1:3]) <= int(row[1:3]) <= int(p[5:7]))


def side(row):
    """The page that holds the changes made when the reviews were read side by side."""
    if row[0] in 'XTp':
        return 'side-other'
    return next(p for p, _ in SIDE if p[5] == row[0].lower() and int(p[6:8]) <= int(row[1:3]) <= int(p[10:12]))


def group(row):
    if row[0] == 'T':
        return 'T01 to T45 · Master families'
    n = int(row[1:3])
    return f'{row[:3]} · ' + (DOMAIN[n] if row[0] == 'O' else QN[n] if row[0] == 'Q' else 'supplementary names')


def pack(t):
    return re.sub(r'\]\((?!\w+:)([A-Z_0-9]+\.md)', r'](../../\1', t)


def seen(at, t):
    """The words of a change as the packet shows them. A page under docs/review has links of its own form, which start at its folder."""
    if not at.startswith('page:review/'):
        return pack(t)
    page = at[5:] + '.md'
    lead = lambda g: page + g[1] if g[1][0] == '#' else os.path.normpath(os.path.join(os.path.dirname(page), g[1]))
    return re.sub(r'\]\((?!\w+:)([^()\s]+)\)', lambda g: f"]({os.path.relpath(lead(g), 'review/charts')})", t)


def rank(row):
    return ('TOQX'.index(row[0]), row)


def number(n, one, many):
    return f'one {one}' if n == 1 else f'{n} {many}'


def build(G, FS, byk, before, rows, newids, gone, left, done, count):
    cell, url, put, get, C = (G[k] for k in ('cell', 'url', 'put', 'get', 'C'))
    names = {x['key']: x for F in FS.values() for x in F['names']}
    link = lambda k: url(k, newids) if k in newids or k in SEC else k
    row_of = (
        lambda k: next((n['row'] for F in FS.values() for n in F.get('new', []) if n['id'] == k), None)
        or (re.search(r'· ([OQX]\d\d-\d{3}) ·', SEC[k][1]) or [0, k])[1]
    )
    short = lambda m: m['to'].split('#')[-1].upper() if '#' in m['to'] else m['to'].split(' · ')[-1]
    # ------------------------------------------------ one line per name
    way = {
        k: names[k]['how'] if k in names else 'parts' if k in AUTO and any(p['key'] in names for p in rows[OPEN[k]['parent']]) else 'later'
        for k in OPEN
    }
    more = sorted(
        {x['key'] for b, F in FS.items() if b[0] == 'S' for x in F['names']} - set(OPEN), key=lambda k: (rank(k.split('#')[0]), k)
    )
    way.update((k, names[k]['how']) for k in more)  # settled before this round, and touched when the reviews were read side by side

    def lines(keys):
        out = ['', '| Component | Name | Status | Way | Defined in | What the text covers |', '|---|---|---|---|---|---|']
        for k in keys:
            a, b = before[k]['resolution'], byk[k]['resolution']
            st = a if a == b else f'{a} → {b}'
            defs = ' '.join(dict.fromkeys(link(short(m)) for m in byk[k]['maps'] if m['rel'] == 'defines')) or 'none'
            says = names[k]['covers'] if k in names else byk[k].get('reason') or 'All names of the heading are settled.'
            if k in names and b != 'resolved':
                says = says.rstrip('.') + '. Open: ' + byk[k]['reason']
            out.append(f"| {k} | {cell(byk[k]['spelling'])} | {st} | {way[k]} | {defs} | {cell(pack(says))} |")
        return out + ['']

    led = [
        '# R09b · Ledger',
        '',
        'One line per name of [R09b](r-09b.md): the status before and after, the way it was settled, the reviews that define it and what their text covers. The proposed links of the new reviews and the implications follow. The [check](../../../scripts/check_names_again.py) compares every line with the crosswalk.',
        '',
    ]
    for g in dict.fromkeys(group(k.split('#')[0]) for k in sorted(OPEN, key=lambda k: rank(k.split('#')[0]))):
        led += [f'### {g}'] + lines(sorted((k for k in OPEN if group(k.split('#')[0]) == g), key=lambda k: rank(k.split('#')[0])))
    if more:
        led += [
            '### Names that were settled before',
            '',
            'R09 had counted these names as resolved. Their entries changed when the [reviews were read side by side](r-09b.md#reviews-side-by-side).',
        ] + lines(more)
    new = sorted((n for F in FS.values() for n in F.get('new', [])), key=lambda n: (rank(n['row']), n['id']))
    led += [
        '## Proposed links',
        '',
        'One main relation per new review, in the vocabulary of the registry. None of them is live.',
        '',
        '| From | Type | To | Map or construction | What the way back needs |',
        '|---|---|---|---|---|',
    ]
    led += [
        f"| {n['id']} | {n['link']['type']} | {n['link']['to']} | {cell(n['link']['text'])} | {cell(n['link']['reverse'])} |" for n in new
    ]
    imp = sorted((x for F in FS.values() for x in F.get('implications', [])), key=lambda x: rank(row_of(x['review'])))
    led += [
        '',
        '## Implications read in both directions',
        '',
        '| Review | If | Then | On | Converse | Witness |',
        '|---|---|---|---|---|---|',
    ]
    led += [
        f"| {x['review']} | {cell(pack(x['if']))} | {cell(pack(x['then']))} | {cell(pack(x['on']))} | {x['converse']} | {cell(pack(x['witness']))} |"
        for x in imp
    ]
    put(C + 'r-09b-ledger.md', '\n'.join(led).rstrip() + '\n')

    # ------------------------------------------------ the packet
    late = {b: F for b, F in FS.items() if b[0] == 'S'}  # the reviews side by side
    compared = [(b, e) for b, F in late.items() for e in F['edits']]
    n_after = collections.Counter(byk[k]['resolution'] for k in OPEN if way[k] != 'later')
    n_before = collections.Counter(before[k]['resolution'] for k in OPEN)
    read = sum(way[k] != 'later' for k in OPEN)
    wait = len(OPEN) - read
    edits = [(b, e) for b, F in FS.items() for e in F['edits'] if b not in late]
    ranges = sum('range' in e for _, e in edits)
    second = sum(bool(e.get('amended')) for _, e in edits)
    extra = sum(e.get('by') == 'second' for _, e in edits)
    mine = sum(e.get('by') == 'ruling' and e['at'] == 'page:COVERAGE_MATRIX' for _, e in edits)
    own = sum(e.get('by') == 'ruling' for _, e in edits) - mine
    amended_new = sum(bool(n.get('amended')) for n in new)
    ours = [
        f'{number(n, *w)} to {where}'
        for n, w, where in ((mine, ('note', 'notes'), 'the matrix'), (own, ('change', 'changes'), 'other pages'))
        if n
    ]
    notes = f' The integrator added {" and ".join(ours)}.' if ours else ''
    out = [
        '# R09b · Names, second round',
        '',
        'Assignee · Claude, integrator',
        '',
        f'Base SHA · `{BASE}`',
        '',
        'Reviewer · Independent human review pending',
        '',
        'State · ' + ('integration' if wait else 'published'),
        '',
        'Next dependency · [Review queue](../REVIEW_QUEUE.md).',
        '',
        '[Coverage matrix](../../COVERAGE_MATRIX.md) · [Work plan](../../POST_PILOT_WORK_PLAN.md) · [Ledger](r-09b-ledger.md) · [Open points](r-09-lists.md) · [Checks](../../../scripts/check_names_again.py) · [Exact examples](../../../scripts/examples_names.py) · [How these pages are made](../../../tools/names/README.md)',
        '',
        f"After [R09](r-09.md) {n_before['partial']} names of the manuscript were partial and {n_before['ambiguous']} ambiguous. In most cases a review worked one model and the manuscript used the name in general. This packet reads "
        + (f'{read} of these {len(OPEN)} names again, and the other {wait} follow.' if wait else f'all {len(OPEN)} names again.')
        + f" {n_after['resolved']} of them are resolved now, {n_after['partial']} partial and {n_after['ambiguous']} ambiguous. The [ledger](r-09b-ledger.md) has one line for each name. No claim, relation, record or decision is added.",
        '',
        '`resolved` and `partial` mean [the same as in R06](r-06.md#what-a-status-means). When authors use a name in several ways, it is `resolved` in three cases: the uses are variants of one definition and the review states the condition of each, the words around the name in the manuscript fit only the use that the review defines, or the manuscript asks for several notions and each of them is defined. When two or more uses are current, none is a case of another and the words around the name fit more than one, the name is `ambiguous`, and the author gets a question.',
        '',
        '## How the names were read',
        '',
        f'One reader wrote the missing definitions for a group of related names. A second reader got the names first, then the text, and derived every sentence again with the aim to refute it. Both were language models. A person has not read any of it. {len(edits)} changes went into the reviews, {ranges} of them as a line **Range** that stands above the table and gives the general definition. {number(len(new), "review is", "reviews are")} new. The second reader reworded {second} changes and {amended_new} of the new reviews and added {extra}.{notes} {count} exact examples run in the check script.',
        '',
        '| Way | Names | Meaning |',
        '|---|---|---|',
    ]
    c = collections.Counter(way[k] for k in OPEN)
    out += [f'| {w} | {c[w]} | {t} |' for w, t in WAYS if c[w]]
    still = [
        k
        for k in sorted([*OPEN, *more], key=lambda k: rank(k.split('#')[0]))
        if way[k] not in ('later', 'parts') and byk[k]['resolution'] != 'resolved'
    ]
    out += ['', '## Names that stay open', '']
    if still:
        out += ['| Component | Name | Status | Why |', '|---|---|---|---|'] + [
            f"| {k} | {cell(byk[k]['spelling'])} | {byk[k]['resolution']} | {cell(pack(byk[k]['reason']))} |" for k in still
        ]
    else:
        out.append('None of the names read so far.')
    if late:
        out += beside_section(late, byk, cell, pack)
    out += ['', '## New reviews', '', '| Review | Model | Row | Why the name needs it |', '|---|---|---|---|'] + [
        f"| {url(n['id'], newids)} | {cell(n['model'])} | {n['row']} | {cell(pack(n['why']))} |" for n in new
    ]
    if gone:
        out += [
            '',
            '## Open points of R09 that are settled now',
            '',
            f"{len(gone)} points left the [lists](r-09-lists.md). There remain {number(left['Names in the manuscript without a review'], 'name', 'names')} without a review, {number(left['Statements without a source'], 'statement', 'statements')} without a source and {number(left['Ambiguous names'], 'name that needs', 'names that need')} a choice.",
            '',
            '| Point | Answer |',
            '|---|---|',
        ]
        out += [f"| {cell(c[2])} | {cell(pack(how))} |" for _, _, c, how in gone]
    if done:
        out += [
            '',
            '## Questions that need no answer any more',
            '',
            'The text gives the wide meaning and says what each narrower convention adds. The [queue](../REVIEW_QUEUE.md#10-settled-since-a-packet-asked) keeps the entries.',
            '',
            '| Question | Where the answer stands |',
            '|---|---|',
        ]
        out += [f'| [{q}](../REVIEW_QUEUE.md#{q}) | {cell(pack(how))} |' for q, how in sorted(done.items())]
    where = lambda e: rank(row_of(e['at'])) if not e['at'].startswith('page:') else (9, e['at'])
    order = [(e, False) for e in sorted((e for _, e in edits), key=where)] + [
        (e, True) for e in sorted((e for _, e in compared), key=where)
    ]
    text = {}
    last = {}
    n_in = collections.Counter()
    for e, beside in order:
        page = e['at'].startswith('page:')
        f = (side if beside else part)(row_of(e['at'])) if not page else 'side-other' if beside else 'pages'
        g = title(get, e['at'][5:]) if page else group(row_of(e['at']))
        o = text.setdefault(f, [])
        n_in[f] += 1
        if g != last.get(f):
            o += ([''] if last.get(f) else []) + [f'## {g}', '']
            last[f] = g
        src = '' if e['source'].strip().lower().rstrip('.') == 'derivation' else f" Source: {pack(e['source']).strip().rstrip('.')}."
        if beside:
            src += ' Compared with ' + ', '.join(link(k) for k in e['with']) + '.' if e['with'] != ['own check'] else ''
        now = f"**Range.** {e['range']}" if 'range' in e else e['new']
        tail = ''
        if '\n' in now:
            lines = [p for p in now.split('\n') if p.strip()]
            now = lines[0]
            tail = ' The lines below it are new too.'
        head = f"- [{title(get, e['at'][5:])}](../../{e['at'][5:]}.md)" if page else f"- **{e['at']}**"
        was = 'range ·' if 'range' in e else f"{e['kind']} · “{seen(e['at'], ' '.join(e['old'].split()))}” ·"
        o.append(
            f"{head} {was} {pack(' '.join(e['why'].split())).rstrip('.')}.{tail} *Check:* {pack(' '.join(e['witness'].split())).rstrip('.')}.{src}\n  Now: “{seen(e['at'], now)}”"
        )
    out += [
        '',
        '## Corrections',
        '',
        'Each entry gives the earlier words, the reason and a check, then the words that now stand in the review. A Range line has no earlier words.',
        '',
        '| Part | Changes | Of them general definitions |',
        '|---|---|---|',
    ]
    for f, name in PARTS + SIDE:
        if f not in text:
            continue
        body = '\n'.join(text[f])
        out.append(f"| [{name}](r-09b-{f}.md) | {n_in[f]} | {len(re.findall(r'(?m)^- .+? range · ', body))} |")
        how = 'A Range line stands above the table of its review, gives the general definition and has no earlier words.'
        if f.startswith('side'):
            how = 'The reviews named at the end of an entry are those that disagreed or that a reader needs beside this one. [How the reviews were compared](r-09b.md#reviews-side-by-side).'
        put(
            C + f'r-09b-{f}.md',
            f'# R09b · Changes · {name}\n\n[Packet](r-09b.md) · [Ledger](r-09b-ledger.md) · [Coverage matrix](../../COVERAGE_MATRIX.md)\n\nEach entry gives the earlier words, the reason and a check, then the words that now stand in the review. {how}\n\n{body}\n',
        )
    ask, looked = open_lines(FS)
    out += ['', '## Open questions for a person', '']
    if looked:
        out += [
            f'{number(len(looked), "more line", "more lines")} named a printed text or a paper to compare. The statements are settled now, and nobody opened the texts. [Settled look-ups](r-09b-lookups.md) gives for each the proof, the later text or the excerpt.',
            '',
        ]
        put(C + 'r-09b-lookups.md', lookups(looked, link, pack, row_of))
    out += [
        f"- {' · '.join(link(r) for r in x['refs'])}: {pack(x['text'])} → [{x['queue']}](../REVIEW_QUEUE.md#{x['queue']})" for x in ask
    ] or ['None.']
    out.append(delta(G, before, byk, len(FS) - len(late), late))
    put(C + 'r-09b.md', '\n'.join(out).rstrip() + '\n')
    others(G, read, wait, n_after, len(new), len(edits), len(compared))


def open_lines(FS):
    """The questions for a person in asks.json, after what the consistency readers changed in the older ones, and the lines on
    printed texts that are settled. A reader who drops one gives a reason, a third reader tests it, and lookups.json has the result."""
    lines = [x for x in json.load(open(D / 'asks.json', encoding='utf8')) if x['batch'] in FS]
    third = {x['text']: x for x in json.load(open(D / 'lookups.json', encoding='utf8'))}
    was = {id(x): x['text'] for x in lines}
    looked = []
    for b, F in FS.items():
        for o in F.get('oldAsks', []):
            hit = [x for x in lines if x['text'].startswith(o['text'])]
            if len(hit) != 1:
                raise SystemExit(f'{b}: oldAsks "{o["text"][:80]}" is the beginning of {len(hit)} lines')
            x = hit[0]
            if o.get('new'):
                x['text'] = o['new']
                continue
            found = third.get(was[id(x)], {}) if x['queue'] == 'src-names' else {'says': None}
            if 'new' in found:
                x['text'] = found['new']
            elif 'says' in found:
                lines.remove(x)
                looked += [{**x, **found}] if found['says'] else []
            else:
                raise SystemExit(f'{b}: lookups.json does not say how “{x["text"][:80]}” was settled')
    return lines, looked


def lookups(looked, link, pack, row_of):
    """The page of the lines on printed texts that need nobody any more, the weakest evidence first."""
    n = collections.Counter(x['way'] for x in looked)
    out = [
        '# R09b · Settled look-ups',
        '',
        '[Packet](r-09b.md) · [Lines that stay open](r-09b.md#open-questions-for-a-person) · [Review queue](../REVIEW_QUEUE.md#src-names)',
        '',
        'Each entry names a printed text or a paper that could not be opened when a review was written, and what a person should compare there. At least three readers, all of them language models, found that the statement can stand without it. None of these texts was opened for that. The entry says what takes its place, so that a mathematician can judge it. One more reader tested the words of each entry.',
        '',
        '| Settled by | Entries | Meaning |',
        '|---|---|---|',
        *[f'| {w} | {n[w]} | {t} |' for w, t in LOOKED if n[w]],
    ]
    for w, t in LOOKED:
        if n[w]:
            out += ['', f'## {w.capitalize()}', '']
        for x in sorted((x for x in looked if x['way'] == w), key=lambda x: (rank(row_of(x['refs'][0])), x['refs'][0])):
            out.append(f"- {' · '.join(link(r) for r in x['refs'])}: {pack(x['text'])}\n  *Settled:* {pack(x['says'])}")
    return '\n'.join(out) + '\n'


def beside_section(late, byk, cell, pack):
    """How related reviews were read next to each other, and what came out of it."""
    v = collections.Counter(t.split(':')[0] for F in late.values() for l in F.get('pairs', {}).values() for t in l.values())
    edits = [e for F in late.values() for e in F['edits']]
    kinds = collections.Counter('link' if e['kind'] == 'reference' else 'other' for e in edits)
    slices = sum(bool(F.get('pairs')) for F in late.values())
    plan = json.load(open(D / 'consistency.json', encoding='utf8'))
    n = collections.Counter()
    for s in (plan.get(b, {}) for b in late):
        if s.get('items'):  # a slice without pairs
            n[s['about'].split()[0]] += len(s['items'])
    kind = [t.format(n[w]) for w, t in ACROSS if n[w]]
    across = (
        f" Then each kind of statement was sorted by its subject and compared across the groups: {', '.join(kind[:-1])} and {kind[-1]}."
        if kind
        else ''
    )
    again = collections.Counter(t.split(':')[0] for F in late.values() for t in F.get('reread', {}).values())
    third = [x['verdict'] for k, x in json.load(open(D / 'third.json', encoding='utf8')).items() if k[:3] in late]
    tested = (
        f' In {len(third)} changes only one reader had seen the present words, mostly the second one. Another reader tested them, and {number(third.count("wrong"), "of them was", "of them were") if "wrong" in third else "none was"} corrected once more.'
        if third
        else ''
    )
    out = [
        '',
        '## Reviews side by side',
        '',
        f'After the names every review was read once more, this time next to the reviews of the same object. Two reviews form a pair if one links the other, if both define the same name, if one defines a name that the other illustrates or compares, or if they share rare words. {sum(v.values())} pairs were read in {slices} groups.{across} A second reader tried to refute each change, compared {sum(again.values())} pairs{" or lines" if kind else ""} again, twelve of each group drawn by lot, and found {number(again["missed"], "contradiction", "contradictions")} that the first reader had not seen.{tested}',
        '',
        '| Verdict | Pairs | Meaning |',
        '|---|---|---|',
        *[f'| {k} | {v[k]} | {t} |' for k, t in VERDICTS if v[k]],
        '',
        f'{number(len(edits), "change", "changes")} came out of it, {number(kinds["link"], "of them only adds or corrects a link", "of them only add or correct a link")}. They have pages of their own in the [list of corrections](#corrections).',
    ]
    first, last = {}, {}
    for x in (x for F in late.values() for x in F['names']):
        first.setdefault(x['key'], x['was'])
        last[x['key']] = x
    moved = [k for k in sorted(last, key=lambda k: (rank(k.split('#')[0]), k)) if first[k] != byk[k]['resolution']]
    if last:
        out += [
            '',
            f'{number(len(last), "name", "names")} got new links or a new reason, and {number(len(moved), "of them has", "of them have") if moved else "none of them has"} another status now.',
        ]
    if moved:
        out += ['', '| Component | Name | Status | Why it changed |', '|---|---|---|---|']
        out += [f"| {k} | {cell(byk[k]['spelling'])} | {first[k]} → {byk[k]['resolution']} | {cell(pack(last[k]['why']))} |" for k in moved]
    return out


def title(get, page):
    return re.match(r'# (.+)', get(f'docs/{page}.md'))[1]


def delta(G, before, byk, batches, late):
    ORDER = G['ORDER']

    def count(cs):
        r = collections.defaultdict(list)
        for c in cs.values():
            r[c['parent']].append(c['resolution'])
        st = collections.Counter(max(v, key=ORDER.index) for v in r.values())
        co = collections.Counter(c['resolution'] for c in cs.values())
        return {
            'Names resolved': co['resolved'],
            'Names partial': co['partial'],
            'Names ambiguous': co['ambiguous'],
            'Rows resolved': st['resolved'],
            'Rows partial': st['partial'],
            'Rows ambiguous': st['ambiguous'],
        }

    a, b = count(before), count(byk)
    return (
        '\n## Coverage delta\n\n| Count | Before | After |\n|---|---|---|\n'
        + '\n'.join(f'| {k} | {a[k]} | {b[k]} |' for k in a)
        + f'\n\n**Effort.** {batches} groups of names with two readings each, then one integration{f", then {len(late)} readers side by side with a second reading" if late else ""}. **Consumers.** The reviews, the matrix, the crosswalk, the ledgers of R02b to R09 and the links in `check_coverage.py`. The viewer shows none of them. **Next consumer.** The [review queue](../REVIEW_QUEUE.md).'
    )


def others(G, read, wait, n, new, edits, beside):
    """Lines on other pages that lead to the packet."""
    swap = G['swap']
    changes = f'{edits} changes' + (f', then {beside} changes after all reviews were read side by side' if beside else '')
    m = 'docs/COVERAGE_MATRIX.md'
    t = G['get'](m)
    line = f"**[R09b · Names, second round](review/charts/r-09b.md)** · {read} names read again after R09: {n['resolved']} resolved, {n['partial']} partial and {n['ambiguous']} ambiguous. {new} new reviews and {changes}. No claims, relations or decisions. Independent review pending."
    if '**[R09b · Names, second round]' in t:
        t = re.sub(r'\*\*\[R09b · Names, second round\].*', lambda _: line, t)
    else:
        a = '**[R09 · Cross-family sweep](review/charts/r-09.md)**'
        assert t.count(a) == 1
        t = t.replace(a, line + '\n\n' + a)
    G['put'](m, t)
    f = 'scripts/check_review_queue.py'
    swap(f, "'r-08.md', 'r-09.md']", "'r-08.md', 'r-09.md', 'r-09b.md']")
    swap(G['C'] + 'README.md', 'R02b, R03b and R06 to R09, have a second file', 'R02b, R03b, R06 to R09 and R09b, have a second file')
    a = '| [R03b](review/charts/r-03b.md) |'
    f = 'docs/POST_PILOT_WORK_PLAN.md'
    rest = f' The other {wait} names follow.' if wait else ''
    swap(
        f,
        a,
        f"| [R09b](review/charts/r-09b.md) | {read} names that R09 left open, read again: {n['resolved']} resolved, {n['partial']} partial, {n['ambiguous']} ambiguous. {new} new reviews and {changes}, each with a reason and a check.{rest} | Read the general definitions and decide the [open questions](review/charts/r-09b.md#open-questions-for-a-person). |\n{a}",
    )
    swap(
        G['C'] + 'r-10.md',
        "- Names: [287 intake rows are partial and 21 ambiguous]",
        "- 24 December 2026: [R09b](r-09b.md) reads the open names again. The next line keeps the numbers from before.\n- Names: [287 intake rows are partial and 21 ambiguous]",
    )
    swap(
        G['C'] + 'r-09-lists.md',
        'and points that a later packet settled are left out.',
        'and points that a later packet settled are left out. [R09b](r-09b.md#open-points-of-r09-that-are-settled-now) names the points it settled.',
    )
    swap(
        G['C'] + 'r-09-names.md',
        'They compare the names of all intake rows with each other, also across physics, Langlands and operator geometry.',
        'They compare the names of all intake rows with each other, also across physics, Langlands and operator geometry. The status column follows [R09b](r-09b.md).',
    )
