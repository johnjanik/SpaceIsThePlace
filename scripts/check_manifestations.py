"""R04: the draft roster behind realization breadth (LN-R01), and what it would count.

Review fixture only. Nothing here writes a lane value. The count exists only
once a named person has signed the roster. The table in the proposal must agree
with the calculation, and every rule has a broken copy that must fail."""
from copy import deepcopy
import json
from chart_packet import check, data, root

packet = json.loads((root / 'docs/review/manifestations.json').read_text(encoding='utf-8'))
records = {r['id']: r for r in json.loads((data / 'entities/records.json').read_text(encoding='utf-8'))['records']}
notions = {n['id'] for n in json.loads((data / 'entities/sameness.json').read_text(encoding='utf-8'))['notions']}
claims = {c['id']: c for c in map(json.loads, (data / 'claims/claims.jsonl').read_text(encoding='utf-8').splitlines())}
relations = {e['id']: (e['a'], e['b']) for e in json.loads((data / 'relations/edges.json').read_text(encoding='utf-8'))['edges']}
charts = {n: json.loads((data / f'charts/{n}.json').read_text(encoding='utf-8'))['identities'] for n in ('global', 'abelian')}
IDENTITY = {'E01': 'h1e', 'M04': 'm04'}
REASONS = {'choice', 'receptacle', 'home', 'same-world', 'no-comparison', 'source', 'no-record'}
# What each family record or indexed image needs before it is one object.
BIND = {'F02': {'n'}, 'F03': {'n', 'action'}, 'B01': {'G'}, 'fE': {'n'}, 'M07': {'n'}, 'M06': {'n'}, 'A10': {'p'}}


def need(ok, why):
    if not ok:
        raise ValueError(why)


# Records that are themselves a chart position. Their paths start at the record.
M = {v['ref'] for d in charts.values() for i in d.values() for v in i['dots'].values() if v}


def arrows(chart, identity):
    """The chart arrows of one identity as pairs of records."""
    d = charts[chart][identity]
    ref = {k: v['ref'] for k, v in d['dots'].items() if v}
    return {e['over']: (ref[e['a']], ref[e['b']]) for e in d['edges'] if e['a'] in ref and e['b'] in ref}


def joined(record):
    """Records that a relation or a chart position of the same identity joins to this one."""
    near = {b if a == record else a for a, b in relations.values() if record in (a, b)}
    for d in charts.values():
        near |= {v['ref'] for v in d.get(IDENTITY.get(record), {'dots': {}})['dots'].values() if v}
    return near - {record}


def usable(cid, seen):
    """The claim and all its prerequisites, or the first one that is not usable."""
    if cid in seen:
        return None
    seen.add(cid)
    c = claims.get(cid)
    if not c or c['mathStatus'] != 'established' or c['editStatus'] not in ('reviewer-ready', 'accepted'):
        return cid
    return next((bad for bad in (usable(d, seen) for d in c['dependsOn']) if bad), None)


def person(r):
    return isinstance(r, dict) and r.get('kind', 'human') == 'human' and bool(r.get('name')) and len(r.get('date', '')) == 10


def validate(p):
    worlds = {w['id']: w for w in p['worlds']}
    need(len(worlds) == len(p['worlds']), 'a world is listed twice')
    names = [w['name'] for w in p['worlds'] + p['receptacles']]
    need(len(set(names)) == len(names), 'two worlds share a name')
    for w in p['worlds']:
        need(w['sameness'] in notions and w['objects'], f"{w['id']} has no notion of sameness")
    need(not set(p['home']) & set(p['imageWorlds']), 'a record has two home worlds')
    for rid, world in {**p['home'], **p['imageWorlds']}.items():
        need(rid in records and world in worlds, f'{rid} has no home world')
    for row in p['rows']:
        name = f"{row['record']} in {row['world']}"
        need(row['world'] in worlds, f'{name} is no world')
        need(row['record'] in p['home'] and row['image'] in records, f'{name} names no record')
        need(row['world'] != p['home'][row['record']], f'{name} is the home world')
        need(row['by'] in ('functor', 'theorem'), f'{name} rests on a choice')
        need(row['status'] in ('established', 'conjectural'), f'{name} status')
        need(row['image'] in p['imageWorlds'], f"{name}, but {row['image']} has no home world")
        need(row['world'] == p['imageWorlds'][row['image']], f"{name}, but {row['image']} lives in {p['imageWorlds'][row['image']]}")
        need(records[row['image']]['status'] != 'ghost', f"{name} has the ghost {row['image']} as image")
        need(set(row.get('bind', {})) == BIND.get(row['image'], set()), f"{name} binding of {row['image']}")
        need(row['image'] != 'B01' or row['bind']['G'] == row['record'], f'{name} binds another group')
        need(row['on'] and row['how'], f'{name} names no functor and no class of objects')
        need(row['witness'], f'{name} has no witness')
        path, direct = set(), False
        for w in row['witness']:
            c = claims.get(w)
            need(c, f'{name} cites {w}, which does not exist')
            if row['status'] == 'established':
                bad = usable(w, set())
                need(not bad, f'{name} rests on {bad}, which is not usable')
            s, domain = c['subject'], c.get('domain') or {}
            if s['type'] == 'record':
                need(s['ref'] in (row['record'], row['image']), f"{name} cites {w} about {s['ref']}")
                direct |= s['ref'] == row['image']
            elif s['type'] == 'edge':
                need(relations[s['ref']] == (row['record'], row['image']), f"{name} cites {w} about {s['ref']}")
                direct = True
            else:
                need(domain.get('identity') and domain['identity'] == IDENTITY.get(row['record']), f"{name} cites {w} about {s['ref']}")
                need(row.get('bind', {}).get('p') != 'odd' or domain.get('prime') != 2, f'{name} cites {w} at the prime 2')
                path.add(arrows(s['chart'], domain['identity'])[s['ref']])
        # Chart arrows form one path that ends at the image. It starts at the record, or at another entry when the image is also cited directly.
        start = {row['record']} | ({r['image'] for r in p['rows'] if r['record'] == row['record']} - {row['image']} if direct and row['record'] not in M else set())
        reached = set(start)
        for _ in path:
            reached |= {y for x, y in path if x in reached}
        need(all(x in reached for x, _ in path) and (not path or row['image'] in reached), f'{name} cites no path of chart arrows to the image')
        need(all(y == row['image'] or any(y == x for x, _ in path) for _, y in path), f'{name} cites an arrow that leads elsewhere')
        need(direct or path, f"{name} cites nothing about {row['image']}")
        need(row['reviewer'] is None or person(row['reviewer']), f'{name} has no named reviewer')
    counted = {(r['record'], r['image']) for r in p['rows']}
    for item in p['leftOut']:
        need(item['reason'] in REASONS and item['why'], f"{item['item']} is left out without a reason")
        need((item['record'], item['item']) not in counted, f"{item['item']} is counted and left out")
        need((item['item'] in records) != bool(item.get('unregistered')), f"{item['item']} is no record, or a record marked as none")
    for rid in p['home']:
        open_ = joined(rid) - {r['image'] for r in p['rows'] if r['record'] == rid} - {i['item'] for i in p['leftOut'] if i['record'] == rid}
        need(not open_, f'{rid} says nothing about {sorted(open_)}')
    signed = [r for r in p['rows'] if r['reviewer']]
    need(p['status'] == ('accepted' if signed else 'proposed'), 'the status does not fit the signatures')
    need(not signed or p['release'], 'signed entries without a release hash')


def breadth(p, record, filter='established', preview=False):
    """Distinct worlds of the signed entries, a lower bound. No signed entry gives no number."""
    allowed = {'established', 'conjectural'} if filter == 'inclusive' else {'established'}
    found = {r['world'] for r in p['rows'] if r['record'] == record and r['status'] in allowed and (r['reviewer'] or preview)}
    return len(found) or None


def rejects(change, expected):
    bad = deepcopy(unsigned)
    change(bad)
    try:
        validate(bad)
    except ValueError as error:
        check(expected in str(error), f'expected {expected!r}, got {str(error)!r}')
        return 1
    check(False, f'a broken copy passed, expected {expected!r}')


validate(packet)
signed_now = any(r['reviewer'] for r in packet['rows'])
# The broken copies start from the roster without signatures.
unsigned = {**deepcopy(packet), 'status': 'proposed', 'release': None}
for r in unsigned['rows']:
    r['reviewer'] = None
blocked = {c['subject']['ref'] for c in claims.values() if c['subject'].get('lane') == 'LN-R01'}
# A breadth claim is blocked, or it states the number of the signed entries.
for c in claims.values():
    if c['subject'].get('lane') == 'LN-R01':
        check(c['editStatus'] == 'blocked' or str(breadth(packet, c['subject']['ref'])) == c['value'], f"{c['id']} is unblocked and differs from the signed roster")
pinned = {i: (r.get('measurements') or {}).get('LN-R01') for i, r in records.items() if 'LN-R01' in (r.get('measurements') or {})}
check(blocked | set(pinned) == set(packet['home']), 'a record with a breadth value is missing from the roster')

# The two tables of the proposal state the same numbers and the same evidence.
def table(heading):
    text = (root / 'docs/review/PROPOSAL_R04_MANIFESTATIONS.md').read_text(encoding='utf-8')
    body = text.split(f'\n## {heading}\n')[1].split('\n## ')[0]
    rows = [[c.strip() for c in line.split('|')[1:-1]] for line in body.splitlines() if line.startswith('|')]
    return rows[2:]


page = (root / 'docs/review/PROPOSAL_R04_MANIFESTATIONS.md').read_text(encoding='utf-8')
name = {w['id']: w['name'] for w in packet['worlds']}
check(f"The roster lists {len(packet['worlds'])} worlds" in page, 'the page gives another number of worlds')
check([r[0] for r in table('Finding')] == list(packet['home']), 'the first table misses a record')
for rid, home, demo, count, listed, _ in table('Finding'):
    check(home == name[packet['home'][rid]], f"{rid} lives in {name[packet['home'][rid]]}, the table says {home}")
    shown = breadth(packet, rid, preview=True)
    check(count == ('none' if shown is None else str(shown)), f'{rid} counts {shown}, the table says {count}')
    wanted = [str(v) for v in (pinned.get(rid, 'none'), (records[rid].get('conjectural') or {}).get('LN-R01')) if v is not None]
    check([w.strip(',') for w in demo.split() if w.strip(',').isdigit() or w == 'none'] == wanted, f'{rid} demo values are {wanted}, the table says {demo}')
    worlds = dict.fromkeys(name[r['world']] for r in packet['rows'] if r['record'] == rid)
    check(listed.lower() == ', '.join(worlds).lower(), f'{rid} lies in {list(worlds)}, the table says {listed}')
label = lambda i: records[i].get('label', i)
check([(r[0], r[1], r[2].split()[0].strip(','), r[3], r[4]) for r in table('Roster for review')]
      == [(r['record'], name[r['world']], label(r['image']), ', '.join(w[4:] for w in r['witness']), r['keeps']) for r in packet['rows']], 'the second table differs from the roster')

# A second row in the same world adds nothing, a conjectural row only counts when asked for.
more = deepcopy(packet)
more['rows'].append({**next(r for r in packet['rows'] if r['image'] == 'M07'), 'image': 'M06', 'witness': ['CLM-0212']})
more['leftOut'] = [i for i in more['leftOut'] if i['item'] != 'M06']
validate(more)
check(breadth(more, 'M04', preview=True) == breadth(packet, 'M04', preview=True), 'a second description of one world was counted')
for row in more['rows']:
    if row['image'] == 'A10':
        row['status'] = 'conjectural'
check((breadth(more, 'M04', preview=True), breadth(more, 'M04', 'inclusive', True)) == (2, 3), 'the two filters')
# Only the signed entries count, and only with a stamp.
signed = {**deepcopy(packet), 'status': 'accepted', 'release': '0' * 64}
for r in signed['rows']:
    r['reviewer'] = {'kind': 'human', 'name': 'A. Reader', 'date': '2026-12-23'} if r['record'] == 'E01' else None
validate(signed)
check(breadth(signed, 'E01') == 5 and breadth(signed, 'M04') is None and breadth(signed, 'B04') is None, 'a partly signed roster')

row = lambda p, image: next(r for r in p['rows'] if r['image'] == image)
broken = sum((
    rejects(lambda p: p['worlds'].append(dict(p['worlds'][0])), 'listed twice'),
    rejects(lambda p: p['worlds'].append({**p['worlds'][0], 'id': 'RW99'}), 'share a name'),
    rejects(lambda p: p['worlds'][0].update(sameness='SN99'), 'no notion of sameness'),
    rejects(lambda p: p['home'].pop('E01'), 'names no record'),
    rejects(lambda p: row(p, 'M05').update(world='RW12'), 'is the home world'),
    rejects(lambda p: row(p, 'M07').update(world='RQ01', image='M08'), 'is no world'),
    rejects(lambda p: row(p, 'E05').update(by='choice', image='E03'), 'rests on a choice'),
    rejects(lambda p: row(p, 'E02').update(witness=[]), 'has no witness'),
    rejects(lambda p: row(p, 'E02').update(witness=['CLM-0059']), 'not usable'),
    rejects(lambda p: row(p, 'fE').update(witness=['CLM-0116']), 'cites CLM-0116'),
    rejects(lambda p: row(p, 'M05').update(witness=['CLM-0078']), 'cites CLM-0078'),
    rejects(lambda p: row(p, 'A10').update(image='A99'), 'names no record'),
    rejects(lambda p: p['leftOut'][0].update(reason='taste'), 'left out without a reason'),
    rejects(lambda p: p['leftOut'].append(dict(record='E01', item='E02', reason='choice', why='x')), 'counted and left out'),
    rejects(lambda p: p.update(status='accepted'), 'does not fit the signatures'),
    rejects(lambda p: row(p, 'E02').update(world='RW10'), 'lives in RW09'),
    rejects(lambda p: row(p, 'B01').update(witness=['CLM-0005']), 'cites CLM-0005'),
    rejects(lambda p: row(p, 'M07').update(witness=['CLM-0116', 'CLM-0254']), 'no path of chart arrows'),
    rejects(lambda p: row(p, 'F03').update(bind={'n': 3}), 'binding of F03'),
    rejects(lambda p: row(p, 'B01').update(bind={'G': 'H03'}), 'binds another group'),
    rejects(lambda p: row(p, 'E02').update(reviewer='x'), 'no named reviewer'),
    rejects(lambda p: row(p, 'E02').update(reviewer={'kind': 'llm', 'name': 'x', 'date': '2026-12-23'}), 'no named reviewer'),
    rejects(lambda p: p.update(leftOut=[i for i in p['leftOut'] if i['item'] != 'E03']), "says nothing about ['E03']"),
))
print(f"R04 roster: {len(packet['worlds'])} worlds, {len(packet['rows'])} manifestations for {len({r['record'] for r in packet['rows']})} records, "
      f"{len(packet['leftOut'])} left out with a reason, {broken} broken copies rejected. " + ('Signed entries give a number.' if signed_now else 'Unsigned, so every breadth stays unknown.'))
