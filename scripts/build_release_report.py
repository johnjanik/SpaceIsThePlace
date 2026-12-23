#!/usr/bin/env python3
"""Generate the release report and the per-ID matrix from the live data.

Typed, legacy, navigational, evidence-backed and accepted things are counted
apart, because each word answers a different question. The starting revision is
stored in docs/review/release-start.json, so the comparison works in a shallow
clone. --write refreshes both pages, --start SHA records another start."""
import argparse
import hashlib
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT, IDS, START = (ROOT / 'docs/review' / n for n in ('RELEASE_REPORT.md', 'RELEASE_IDS.md', 'release-start.json'))
MATRIX, OPEN, CLOSE = ROOT / 'docs/COVERAGE_MATRIX.md', '<!-- snapshot -->', '<!-- /snapshot -->'
PRINCIPLES = ['structure', 'symmetry', 'dimension', 'classification', 'realization']
FAMILY = {'O': 'Objects', 'Q': 'Classifiers and comparisons', 'T': 'Families', 'X': 'Further names'}
RESOLUTIONS = ['resolved', 'partial', 'ambiguous', 'missing', 'out-of-scope']


def cell(value):
    return str(value).replace('|', r'\|').replace('\n', ' ')


def table(headers, rows):
    return ['| ' + ' | '.join(map(cell, row)) + ' |' for row in [headers, ['---'] * len(headers), *rows]] + ['']


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:12]


def bucket(claim):
    return claim['editStatus'] if claim['editStatus'] in ('accepted', 'blocked') else 'proposed'


class Source:
    """Reads the working tree, a scratch data directory, or a past revision."""

    def __init__(self, data=None, sha=None):
        self.data, self.sha = Path(data) if data else ROOT / 'data', sha

    def text(self, path):
        if self.sha:
            return subprocess.check_output(['git', 'show', f'{self.sha}:{path}'], cwd=ROOT, text=True)
        path = Path(path)
        base = self.data / Path(*path.parts[1:]) if path.parts[0] == 'data' else ROOT / path
        return base.read_text(encoding='utf-8')

    def json(self, path):
        return json.loads(self.text(path))

    def lines(self, path):
        return [json.loads(line) for line in self.text(path).splitlines() if line.strip()]

    def docs(self):
        if self.sha:
            names = subprocess.check_output(['git', 'ls-tree', '--name-only', self.sha, 'docs/'], cwd=ROOT, text=True).split('\n')
        else:
            names = [f'docs/{p.name}' for p in (ROOT / 'docs').glob('*.md')]
        return sorted(n for n in names if re.match(r'docs/(OBJECTS|CLASSIFIERS|SUPPLEMENTAL|FAMILIES)_.*\.md$', n))


def load(source):
    s = dict(records={r['id']: r for r in source.json('data/entities/records.json')['records']},
             relations=source.json('data/relations/edges.json')['edges'],
             claims=source.lines('data/claims/claims.jsonl'),
             crosswalk=source.lines('data/review/crosswalk.jsonl'),
             decisions=source.lines('data/decisions/log.jsonl'),
             route=source.json('data/routes/prime-to-adele.json'),
             charts={c: source.json(f'data/charts/{c}.json') for c in source.json('data/charts/index.json')['order']},
             parents=re.findall(r'(?m)^\| ([OQTX]\d*(?:-\d{3})?) \|', source.text('docs/COVERAGE_MATRIX.md')),
             reviews={})
    s['parents'] = [p for p in dict.fromkeys(s['parents']) if re.fullmatch(r'[OQX]\d\d-\d{3}|T\d\d', p)]
    for name in source.docs():
        for part in source.text(name).split('\n## ')[1:]:
            key = part.split('\n', 1)[0].strip()
            if re.fullmatch(r'[A-Z]{1,2}\d\d', key):
                s['reviews'][key] = (name, part.strip())
    return s


def snapshot(s, sha):
    return dict(revision=sha, records=sorted(s['records']),
                claims={c['id']: [bucket(c), digest([c['value'], c.get('hypotheses'), c.get('domain')])] for c in s['claims']},
                components={c['key']: [c['resolution'], digest(c['maps'])] for c in s['crosswalk']},
                supported=sorted(f'{n}/{e["id"]}' for n, c in s['charts'].items() for e in c['edges'] if e.get('support', {}).get('kind') == 'claims'),
                decisions=[d['event'] for d in s['decisions']],
                reviews={k: digest(t) for k, (_, t) in s['reviews'].items()})


def connections(s):
    """One row per kind of connection. The columns are separate questions and do not add up."""
    claims = {c['id']: c for c in s['claims']}
    by_edge, by_step = defaultdict(list), defaultdict(list)
    for c in s['claims']:
        if c['subject']['type'] == 'edge':
            by_edge[c['subject']['ref']].append(c)
        if c['subject']['type'] == 'route-step':
            by_step[c['subject']['ref']].append(c)

    def row(label, items):
        """items: (typed, navigational, claims)"""
        good = [any(bucket(c) != 'blocked' and c['mathStatus'] == 'established' for c in cs) for _, _, cs in items]
        return [label, len(items), sum(t for t, _, _ in items), sum(not t for t, _, _ in items), sum(n for _, n, _ in items),
                sum(bool(cs) for _, _, cs in items), sum(good), sum(any(bucket(c) == 'accepted' for c in cs) for _, _, cs in items)]

    chart = [(e, [claims[r] for r in e.get('support', {}).get('refs', [])]) for c in s['charts'].values() for e in c['edges']]
    overlays = []
    for c in s['charts'].values():
        edges = {e['id']: e for e in c['edges']}
        for identity, obj in c.get('identities', {}).items():
            for link in obj['edges']:
                refs = [claims[r] for r in edges[link['over']].get('support', {}).get('refs', [])]
                overlays.append((False, False, [x for x in refs if (x.get('domain') or {}).get('identity') == identity]))
    return [
        row('Relations between records', [(bool(e.get('etypes')), False, by_edge[e['id']]) for e in s['relations']]),
        row('Chart arrows', [(False, e.get('support', {}).get('kind') == 'navigation', cs) for e, cs in chart]),
        row('Paths of one object through a chart', overlays),
        row('Route steps', [(False, False, by_step[i]) for i in range(len(s['route']['steps']))]),
        row('Route links', [(False, True, []) for _ in s['route']['links']]),
    ]


def intake(s):
    rank = {r: i for i, r in enumerate(['resolved', 'out-of-scope', 'partial', 'ambiguous', 'missing'])}
    of = defaultdict(list)
    for c in s['crosswalk']:
        of[c['parent']].append(c['resolution'])
    rows, whole = [], Counter()
    for letter, name in FAMILY.items():
        mine = [p for p in s['parents'] if p[0] == letter]
        count = Counter(max(of[p], key=rank.get) if of[p] else 'none' for p in mine)
        count.update(parts=sum(len(of[p]) for p in mine), rows=len(mine))
        whole.update(count)
        rows.append([name, count['rows'], count['parts'], *(count[r] for r in RESOLUTIONS), count['none']])
    rows.append(['All', whole['rows'], whole['parts'], *(whole[r] for r in RESOLUTIONS), whole['none']])
    return rows


def changes(then, now):
    gone = lambda key: sorted(set(then[key]) - set(now[key]))
    new = lambda key: sorted(set(now[key]) - set(then[key]))
    other = lambda key, i: sorted(k for k in set(then[key]) & set(now[key]) if then[key][k][i] != now[key][k][i])
    reworded = sorted(k for k in set(then['reviews']) & set(now['reviews']) if then['reviews'][k] != now['reviews'][k])
    return [
        ['Records', len(then['records']), len(now['records']), len(new('records')), len(gone('records')), 0],
        ['Decisions', len(then['decisions']), len(now['decisions']), len(new('decisions')), len(gone('decisions')), 0],
        ['Claims', len(then['claims']), len(now['claims']), len(new('claims')), len(gone('claims')), len(set(other('claims', 0)) | set(other('claims', 1)))],
        ['Chart arrows with claims', len(then['supported']), len(now['supported']), len(new('supported')), len(gone('supported')), 0],
        ['Name components', len(then['components']), len(now['components']), len(new('components')), len(gone('components')),
         len(set(other('components', 0)) | set(other('components', 1)))],
        ['Register reviews', len(then['reviews']), len(now['reviews']), len(new('reviews')), len(gone('reviews')), len(reworded)],
    ]


def report(s, start):
    status = Counter(bucket(c) for c in s['claims'])
    math = Counter((bucket(c), c['mathStatus']) for c in s['claims'])
    signed = [d for d in s['decisions'] if d['status'] == 'accepted']
    identities = sorted({i for d in signed for i in d['successors']} & set(s['records']))
    accepted = sorted(c['id'] for c in s['claims'] if bucket(c) == 'accepted')
    lines = ['# Release report', '', 'Generated by [build_release_report.py](../../scripts/build_release_report.py). '
             'Each table answers one question. No count stands for approval unless it says accepted. '
             'The matrix per ID is in [RELEASE_IDS.md](RELEASE_IDS.md).', '']
    lines += ['## What a release would contain now', '',
              f"**Accepted:** {len(identities)} record identities ({', '.join(d['event'] for d in signed)}) and {len(accepted)} claims{': ' + ', '.join(accepted) if accepted else ''}.", '',
              f"**Pending:** {status['proposed']} proposed and {status['blocked']} blocked claims, "
              'every relation signature, every chart card and every register review. '
              'An accepted identity says that the ID names one object. It accepts no statement about that object.', '']
    lines += ['## Connections', '', 'Typed and legacy describe the format. Navigational means that the drawing makes no assertion. '
              'Backed means that an unblocked claim with established mathematics is attached. The columns do not add up.', '']
    lines += table(['Kind', 'Total', 'Typed', 'Legacy or untyped', 'Navigational', 'With claims', 'Backed', 'Accepted'], connections(s))
    lines += ['## Claims', '']
    kinds = ['established', 'conjectural', 'contested', 'unknown']
    lines += table(['State of the entry', 'Total', *(k.capitalize() for k in kinds)],
                   [[b.capitalize(), status[b], *(math[b, k] for k in kinds)] for b in ('accepted', 'proposed', 'blocked')])
    lines += ['## Names from the manuscript', '', 'A row counts once, with its least settled component. Resolved identifies what the name refers to.', '']
    lines += table(['Family', 'Rows', 'Components', *(r.capitalize().replace('-', ' ') for r in RESOLUTIONS), 'Without a component'], intake(s))
    lines += ['## Decisions', '']
    lines += table(['Event', 'Date', 'Action', 'IDs', 'Proposed by', 'Decided by', 'Status'],
                   [[d['event'], d['date'], d['action'], len(d['successors']), d['proposer']['name'], (d.get('reviewer') or {}).get('name', 'none'), d['status']] for d in s['decisions']])
    lines += ['## Changes since the starting revision', '', f"Start: `{start['revision']}`. Changed counts entries whose status, text or links differ.", '']
    lines += table(['', 'Then', 'Now', 'New', 'Removed', 'Changed'], changes(start, snapshot(s, None)))
    return '\n'.join(lines)


LANE = {'S': 'LN-S01', 'Sy': 'LN-SY01', 'C': 'LN-C01', 'R': 'LN-R01'}


def demo(record):
    """Lane values whose own card calls them provisional."""
    marked = [LANE[p] for p, v in (record.get('principles') or {}).items() if p in LANE and isinstance(v, dict) and 'provisional' in v.get('rank', '')]
    return [f'{lane} = {record["measurements"][lane]}' for lane in marked if lane in (record.get('measurements') or {})]


def matrix(s):
    claims, dots, ends, names = defaultdict(list), defaultdict(list), defaultdict(list), defaultdict(list)
    for c in s['claims']:
        if c['subject']['type'] == 'record':
            claims[c['subject']['ref']].append(c)
    for n, c in s['charts'].items():
        for identity, obj in c.get('identities', {}).items():
            for world, dot in obj['dots'].items():
                if dot:
                    dots[dot['ref']].append(f'{n}/{world}')
    for e in s['relations']:
        ends[e['a']].append(e['id'])
        ends[e['b']].append(e['id'])
    for c in s['crosswalk']:
        for m in c['maps']:
            if m['type'] == 'record':
                names[m['to']].append(c['parent'])
    event = {i: d['event'] for d in s['decisions'] if d['status'] == 'accepted' for i in d['successors']}
    rows = []
    for rid in sorted(s['records'], key=lambda i: (re.match(r'\D*', i)[0], i)):
        mine = claims[rid]
        count = Counter(bucket(c) for c in mine)
        cells = [' '.join(c['id'][4:] + ('*' if bucket(c) == 'blocked' else '') for c in mine if c['predicate'] == p) or 'none' for p in PRINCIPLES]
        rows.append([rid, s['records'][rid]['name'], event.get(rid, 'none'), *cells,
                     ' '.join(c['id'][4:] + ('*' if bucket(c) == 'blocked' else '') for c in mine if c['predicate'] not in PRINCIPLES) or 'none',
                     f"{count['accepted']} / {count['proposed']} / {count['blocked']}",
                     ', '.join(dict.fromkeys(ends[rid])) or 'none', ', '.join(dict.fromkeys(dots[rid])) or 'none',
                     ', '.join(demo(s['records'][rid])) or 'none', len(set(names[rid]))])
    return '\n'.join(['# Matrix per ID', '', 'Generated by [build_release_report.py](../../scripts/build_release_report.py). '
                      'Numbers in the five principle columns are [claims](../../data/claims/claims.jsonl) without the CLM- prefix, a star marks a blocked one. '
                      'Identity names the signed decision that admits the ID. It accepts no claim. '
                      'Demo values are lane numbers that only illustrate the wheel.', ''] +
                     table(['ID', 'Name', 'Identity', *(p.capitalize() for p in PRINCIPLES), 'Further claims', 'Accepted / proposed / blocked',
                            'Relations', 'Chart dots', 'Demo values', 'Manuscript names'], rows))


def headline(s):
    """The snapshot that stands in the coverage matrix."""
    status = Counter(bucket(c) for c in s['claims'])
    total = intake(s)[-1]
    named = dict(zip(RESOLUTIONS, total[3:-1]))
    states = ', '.join(f"{n} {r.replace('-', ' ')}" for r, n in named.items() if n)
    return (f"**[Component crosswalk](review/CROSSWALK.md)** · [{total[2]} components](../data/review/crosswalk.jsonl) for {total[1] - total[-1]} of {total[1]} rows. "
            f"By row: {states}, {total[-1]} without a component. These are mapping counts, independent of acceptance.\n\n"
            f"**[Release report](review/RELEASE_REPORT.md)** · [matrix per ID](review/RELEASE_IDS.md) · {len(s['claims'])} claims: "
            f"{status['accepted']} accepted, {status['proposed']} proposed, {status['blocked']} blocked.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--start', metavar='SHA')
    args = parser.parse_args()
    if args.start:
        sha = subprocess.check_output(['git', 'rev-parse', args.start], cwd=ROOT, text=True).strip()
        START.write_text(json.dumps(snapshot(load(Source(sha=sha)), sha), ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
    s = load(Source())
    start = json.loads(START.read_text(encoding='utf-8'))
    old = MATRIX.read_text(encoding='utf-8')
    if old.count(OPEN) != 1 or old.count(CLOSE) != 1:
        raise SystemExit('Check snapshot markers in the coverage matrix')
    block = old[:old.index(OPEN)] + OPEN + '\n' + headline(s) + '\n' + old[old.index(CLOSE):]
    for path, text in ((REPORT, report(s, start)), (IDS, matrix(s)), (MATRIX, block)):
        if args.write:
            path.write_text(text, encoding='utf-8')
        elif not path.exists() or path.read_text(encoding='utf-8') != text:
            raise SystemExit(f'Stale {path.name}. Run build_release_report.py --write')
    print(f"Release report: {len(s['records'])} records, {len(s['claims'])} claims, {len(s['crosswalk'])} components, {len(s['reviews'])} reviews")


if __name__ == '__main__':
    main()
