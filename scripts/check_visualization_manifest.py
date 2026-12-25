#!/usr/bin/env python3
"""Generate the E01 source manifest for the visualization packets (VI00a).

Everything in the tables comes from the live data, the claim stream and the
review documents. MSC2020 codes are copied from the review that assigned them,
never inferred. The two authored lists (local terms, missing evidence) carry a
locator that must resolve. Use --write to regenerate."""
import argparse, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
OUT = ROOT / 'docs/review/visualization/E01_MANIFEST.md'
ANCHOR = ['E01', 'E02', 'E03', 'E04', 'E05', 'E06', 'h1E', 'fE', 'LEs']
RELATIONS = ['classif', 'intmodel', 'analytify']
CHART, IDENTITY = 'global', 'h1e'
# Intake records have no register row. Their context codes come from the linked review.
INTAKE_MSC = {'h1E': ('docs/OBJECTS_22_MOTIVES.md', 'MA12'),
              'fE': ('docs/CLASSIFIERS_07_ARITHMETIC.md', 'LI02'),
              'LEs': ('docs/CLASSIFIERS_07_ARITHMETIC.md', 'LI02')}

# term, meaning, packets, locator (file | text that must appear there)
LOCAL = [
    ('E_ℂ', 'E01 pulled back to ℂ, still algebraic, origin retained', 'VI03', 'docs/review/charts/r-05.md', 'EC is the origin-preserving algebraic pullback'),
    ('Curves with an origin, genus one, smooth projective curves, finite type, schemes', 'The five classes of the inclusions. They have no records of their own', 'VI01', 'docs/review/visualization/VI01_SIGNATURES.md', '`pointed` means the curves with an origin'),
    ('C, the curve of E01', 'Value of the functor that forgets the origin', 'VI01', 'docs/review/visualization/VI01_SIGNATURES.md', '| curve | E01→C |'),
    ('E(ℝ)', 'Real locus of E01, real dimension 1', 'VI04', 'data/claims/claims.jsonl', 'CLM-0087'),
    ('H¹ Betti of E02', 'First singular cohomology, a rank rather than a floor', 'VI03 VI04', 'data/claims/claims.jsonl', 'CLM-0063'),
    ('S = Spec ℚ', 'Test base of the pointed family', 'VI02', 'docs/review/classif.json', 'SpecQ'),
    ('f_E : S → M', 'Classifying map, opposite to the display tether', 'VI02', 'data/claims/claims.jsonl', 'CLM-0077'),
    ('(U → M, e)', 'Universal pointed family', 'VI02', 'docs/review/classif.json', 'tautological-section'),
    ('P/S and its 2-cell', 'Pulled-back family and pointed comparison', 'VI02', 'docs/review/classif.json', 'square-2-cell'),
    ('W, the Weierstrass chart', 'The plane of pairs (a, b) without 4a³ + 27b² = 0, with its cover of E04', 'VI02', 'docs/review/visualization/VI02_SIGNATURES.md', 'Let W be the plane with coordinates a and b'),
    ('The j-line', 'Coarse space of E04, one number for each geometric class', 'VI02', 'data/claims/claims.jsonl', 'CLM-0068'),
    ('E over ℚ̄', 'E01 pulled back to an algebraic closure, where étale H¹ is taken', 'VI03', 'docs/review/visualization/VI03_SIGNATURES.md', 'Q→Qbar'),
    ('F¹ and quotient of E05', 'The filtration drawn on the de Rham plate', 'VI03', 'data/claims/claims.jsonl', 'CLM-0223'),
    ('Identity h1e of the global chart', 'The positions and links of E there, bound to E01 by the circuit packet', 'VI06', 'docs/review/comparisons/langlands.json', '"identity": "h1e"'),
    ('Generic fiber of E03', 'Compared with E01 by a chosen identification', 'VI03', 'data/claims/claims.jsonl', 'CLM-0075'),
]
EXAMPLES = [
    ('y² = x³ − x', 'VI01 VI02 VI05 VI06', 'docs/review/PILOT_05.md', 'E:y^2=x^3-x'),
    ('y² = x³ − 4x', 'VI05 VI06', 'docs/review/PILOT_05.md', "E':y^2=x^3-4x"),
    ('ut = z², w² + u² + 4t² = 0', 'VI01', 'docs/review/visualization/VI01_SIGNATURES.md', 'Let D be the curve ut = z²'),
    ('Weierstrass lift (−16, 0)', 'VI02', 'docs/review/classif.json', '"lift": [-16, 0]'),
    ('y² = x³ − 16x', 'VI02', 'docs/review/visualization/VI02_SIGNATURES.md', 'y² = x³ − 16x'),
]
MISSING = [
    ('VI01', 'The seven signature rows of the inclusions are proposals. Nobody has reviewed them.', 'Independent signature review', 'docs/review/visualization/VI01_SIGNATURES.md', '| genus | genus-one→curves |'),
    ('VI01', 'CLM-0337 to CLM-0351 state the inclusions, the failed converses, the functor and the worked curves. Nobody has accepted them.', 'Mathematical reviewer', 'data/claims/claims.jsonl', 'CLM-0351'),
    ('VI02', 'The five square obligations are stated by CLM-0077 and CLM-0333 to CLM-0336. Nobody has reviewed them.', 'Independent R05 review', 'data/claims/claims.jsonl', 'CLM-0336'),
    ('VI02', 'The five signature rows of the square repeat the draft application of R05. Nobody has reviewed them.', 'Independent R05 review', 'docs/review/visualization/VI02_SIGNATURES.md', '| square | E01→U |'),
    ('VI02', 'CLM-0352 to CLM-0354 state the chart, the worked comparison and a square that only commutes. Nobody has accepted them.', 'Mathematical reviewer', 'data/claims/claims.jsonl', 'CLM-0354'),
    ('VI03', 'What analytification loses (rational form, preferred lattice basis) rests on R05 prose and the Pilot 5 twist pair. No claim on the relation says it.', 'Draft a claim on `analytify`', 'docs/review/charts/r-05.md', 'Neither rational descent nor a period basis follows'),
    ('VI03', 'E01 → E05 and E01 → E06 have no live relation. Their signature rows are proposals outside R05.', 'Independent signature review, then a relation', 'docs/review/visualization/VI03_SIGNATURES.md', 'derham'),
    ('VI04', 'LN-I02 (real = 2 × complex) is still marked evidence pending in the lane registry. CLM-0076 supports the E02 instance only.', 'Lane reviewer', 'docs/LANES.md', '| LN-I02 | LN-D01 = 2 · LN-D02 | smooth complex points | standard | 🔍 |'),
    ('VI04', 'E01 has no recorded reason for its empty complex lane, and the lane fixture still gives the real-lane reason that Pilot 5 corrected.', 'Lane reviewer', 'docs/review/PILOT_05.md', '**Lane correction.**'),
    ('VI04', 'LN-D04 is not a selectable lane. The relative dimension of E03 (CLM-0065) is shown in the E03 card and the dimension table instead.', 'Decide whether to add the lane', 'data/claims/claims.jsonl', 'CLM-0065'),
    ('VI05', 'The twist results are stated by CLM-0316 to CLM-0327 and match two calculations. Nobody has reviewed them.', 'Arithmetic reviewer', 'data/claims/claims.jsonl', 'CLM-0327'),
    ('VI06', 'The four signature rows of the circuit are proposals. Nobody has reviewed them.', 'Independent signature review', 'docs/review/visualization/VI06_SIGNATURES.md', 'h1E→LEs'),
    ('VI06', 'CLM-0328 states the continuation of L(E, s), from Diamond–Shurman, Theorem 5.10.2. Nobody has accepted it.', 'Arithmetic reviewer', 'docs/review/visualization/VI06_SIGNATURES.md', '| 0328 | Theorem 5.10.2, p. 204'),
    ('VI06', 'The conductors and newforms of the two worked curves (CLM-0329 to CLM-0332) match two calculations and a published table. Nobody has accepted them.', 'Arithmetic reviewer', 'docs/review/PILOT_05.md', '**CLM-0329–0332.**'),
    ('VI06', 'The dynamical position of h1e is deliberately empty. No comparison may be inherited from m04.', 'Keep empty', 'docs/review/PILOT_05.md', 'The dynamical socket remains empty'),
]


def read(path):
    return (ROOT / path).read_text(encoding='utf-8')


def cell(v):
    return str(v).replace('|', r'\|').replace('\n', ' ')


def table(headers, rows):
    return ['| ' + ' | '.join(map(cell, r)) + ' |' for r in [headers, ['---'] * len(headers), *rows]] + ['']


def located(path, needle):
    if needle not in read(path):
        raise SystemExit(f'Manifest locator lost: {path} no longer contains {needle!r}')
    return f'[{Path(path).name}](../../../{path})'


def msc():
    codes = {}
    for line in read('docs/DIMENSIONS.md').splitlines():
        parts = [p.strip() for p in line.split('|')]
        if len(parts) > 4 and parts[1] in ANCHOR:
            codes[parts[1]] = parts[3], 'docs/DIMENSIONS.md'
    for rid, (path, section) in INTAKE_MSC.items():
        body = read(path).split(f'## {section}\n', 1)[1].split('\n## ', 1)[0]
        codes[rid] = re.search(r'MSC2020 ([0-9A-Z ]+)', body).group(1).strip() + f' (context of {section})', path
    return codes


def build():
    records = {r['id']: r for r in json.loads(read('data/entities/records.json'))['records']}
    edges = {e['id']: e for e in json.loads(read('data/relations/edges.json'))['edges']}
    chart = json.loads(read(f'data/charts/{CHART}.json'))
    claims = {c['id']: c for c in map(json.loads, read('data/claims/claims.jsonl').splitlines())}
    codes = msc()
    used = set()

    def supporting(test):
        ids = [i for i, c in claims.items() if test(c['subject'], c.get('domain', {}))]
        used.update(ids)
        return ids

    def short(ids):
        return ', '.join(i[4:] + ('' if claims[i]['editStatus'] != 'blocked' else ' blocked') for i in ids) or 'none'

    def blockers(ids, *extra):
        return '; '.join([claims[i]['reason'] for i in ids if claims[i]['editStatus'] == 'blocked'] + [e for e in extra if e]) or 'human acceptance'

    recs = []
    for rid in ANCHOR:
        r = records[rid]
        ids = supporting(lambda s, d: s['type'] == 'record' and s['ref'] == rid)
        lanes = ', '.join(f'{k} = {v}' for k, v in r.get('measurements', {}).items() if k.startswith('LN-D')) or 'no floor'
        recs.append([rid, r['status'], codes[rid][0], lanes, short(ids),
                     blockers(ids, 'registration pending' if r['status'] == 'intake' else '')])
    r05 = {p[1]: p for p in ([x.strip() for x in l.split('|')] for l in read('docs/review/charts/r-05.md').splitlines()) if len(p) > 7}
    rels = []
    for eid in RELATIONS:
        e, row = edges[eid], r05[eid]
        ids = supporting(lambda s, d: s['type'] == 'edge' and s['ref'] == eid)
        rels.append([eid, f"{e['a']} → {e['b']}", row[3], row[5], row[6], short(ids),
                     'legacy, untyped' if not e.get('etypes') else 'typed', 'R05 signature proposed, reviewer unassigned'])
    apps = []
    for path in [ROOT / 'docs/review/classif.json', *sorted((ROOT / 'docs/review/applications').glob('*.json'))]:
        a = json.loads(path.read_text(encoding='utf-8'))
        rel = path.relative_to(ROOT).as_posix()
        apps.append([a.get('id', a['edge']), a['edge'] or 'none live', ' then '.join(s['type'] for s in a['steps']),
                     f'[{path.name}](../../../{rel})', 'in the viewer preview' if '/applications/' in rel else 'review fixture only'])
    ident = chart['identities'][IDENTITY]
    occ = [[f'{IDENTITY}.dots.{w}', dot['ref'] if dot else 'empty', '—',
            records[dot['ref']]['status'] if dot else 'no comparison exists; keep empty'] for w, dot in ident['dots'].items()]
    for link in ident['edges']:
        ids = supporting(lambda s, d: s['type'] == 'chart-edge' and s.get('chart') == CHART and s['ref'] == link['over'] and d.get('identity') == IDENTITY)
        a, b = (ident['dots'][link[k]]['ref'] for k in 'ab')
        occ.append([f"{IDENTITY}.edges.{link['over']}", f'{a} → {b}', short(ids), 'identity-scoped' if ids else 'UNSUPPORTED'])
    # Prerequisite closure of every claim used above.
    queue = list(used)
    while queue:
        for dep in claims[queue.pop()].get('dependsOn', []):
            if dep not in used:
                used.add(dep); queue.append(dep)
    facts = []
    for i in sorted(used):
        c, s = claims[i], claims[i]['subject']
        subject = s['ref'] if s['type'] != 'chart-edge' else f"{s['chart']}/{s['ref']}"
        facts.append([i[4:], subject + (f" · {s['lane']}" if s.get('lane') else '')
                      + (' · ' + ', '.join(map(str, c['domain'].values())) if c.get('domain') else ''), c['predicate'], c['value'],
                      c['hypotheses'], ', '.join(d[4:] for d in c.get('dependsOn', [])) or '—',
                      c['source'], f"{c['mathStatus']} / {c['editStatus']}"])
    accepted = sum(claims[i]['editStatus'] == 'accepted' for i in used)
    blocked = sum(claims[i]['editStatus'] == 'blocked' for i in used)
    head = (f'{len(ANCHOR)} records ({sum(records[r]["status"] == "intake" for r in ANCHOR)} intake) · {len(RELATIONS)} relations · '
            f'{len(occ)} chart occurrences · {len(used)} claims with prerequisites ({accepted} accepted, {blocked} blocked) · '
            f'{len(LOCAL)} local terms · {len(MISSING)} evidence gaps.')
    lines = ['# E01 source manifest', '', head, '',
             'Generated by [check_visualization_manifest.py](../../../scripts/check_visualization_manifest.py) with --write, for the '
             '[visualization work plan](../../VISUALIZATION_INTEGRATION_WORK_PLAN.md). Claim numbers omit the CLM- prefix. '
             'Listing a claim here neither accepts it nor widens its scope.', '', '## Records', '',
             'MSC2020 codes are copied from the [dimension register](../../DIMENSIONS.md). Intake records carry only the context codes of their linked review.', '']
    lines += table(['ID', 'Status', 'MSC2020', 'Floors', 'Claims', 'Outstanding'], recs)
    lines += ['## Relations', '', 'The stored arrow is a display link. Signatures are quoted from [R05](../charts/r-05.md) and are proposals.', '']
    lines += table(['ID', 'Display', 'Proposed steps', 'Result', 'Scope', 'Claims', 'Live type', 'Outstanding'], rels)
    lines += ['## Applications', ''] + table(['ID', 'Relation', 'Steps', 'Source', 'Use'], apps)
    lines += [f'## Chart occurrences · {CHART}', '', f'Record `h1E` and chart identity `{IDENTITY}` are different keys. Paths are under `identities`.', '']
    lines += table(['Path', 'Record or link', 'Claims', 'State'], occ)
    lines += ['## Local terms', '', 'These explain a diagram. They have no permanent identity, no floor and no claim of registration.', '']
    lines += table(['Term', 'Meaning', 'Packets', 'Locator'], [[t, m, p, located(f, n)] for t, m, p, f, n in LOCAL])
    lines += ['## Example bindings', '', 'E01 stays general. A calculation binds one of these explicitly.', '']
    lines += table(['Curve', 'Packets', 'Locator'], [[t, p, located(f, n)] for t, p, f, n in EXAMPLES])
    lines += ['## Missing evidence', ''] + table(['Packet', 'Gap', 'Next action', 'Locator'], [[p, g, a, located(f, n)] for p, g, a, f, n in MISSING])
    lines += ['## Facts', ''] + table(['Claim', 'Subject', 'Predicate', 'Value', 'Assumptions', 'Depends on', 'Source', 'Mathematics / review'], facts)
    return '\n'.join(lines), head


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    text, head = build()
    if args.write:
        OUT.write_text(text, encoding='utf-8')
    elif not OUT.exists() or OUT.read_text(encoding='utf-8') != text:
        raise SystemExit('Stale E01_MANIFEST.md. Run check_visualization_manifest.py --write')
    print(head)
