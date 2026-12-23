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
IDENTITY = {'E01': 'h1e', 'M04': 'm04'}
REASONS = {'choice', 'receptacle', 'home', 'same-world', 'no-comparison', 'family', 'direction', 'construction'}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def validate(p):
    worlds = {w['id']: w for w in p['worlds']}
    need(len(worlds) == len(p['worlds']), 'a world is listed twice')
    names = [w['name'] for w in p['worlds'] + p['receptacles']]
    need(len(set(names)) == len(names), 'two worlds share a name')
    for w in p['worlds']:
        need(w['sameness'] in notions and w['objects'], f"{w['id']} has no notion of sameness")
    for rid, world in p['home'].items():
        need(rid in records and world in worlds, f'{rid} has no home world')
    for row in p['rows']:
        name = f"{row['record']} in {row['world']}"
        need(row['world'] in worlds, f'{name} is no world')
        need(row['record'] in p['home'] and row['image'] in records, f'{name} names no record')
        need(row['world'] != p['home'][row['record']], f'{name} is the home world')
        need(row['by'] in ('functor', 'theorem'), f'{name} rests on a choice')
        need(row['status'] in ('established', 'conjectural'), f'{name} status')
        need(not set(row.get('bind', {})) - {'n', 'k', 'G'}, f'{name} binding')
        need(row['witness'], f'{name} has no witness')
        for w in row['witness']:
            c = claims.get(w)
            need(c and c['editStatus'] in ('reviewer-ready', 'accepted'), f'{name} rests on {w}, which is not usable')
            need(row['status'] == 'conjectural' or c['mathStatus'] == 'established', f'{name} calls {w} established')
            s, identity = c['subject'], (c.get('domain') or {}).get('identity')
            about = {row['record'], row['image']} & {s['ref']} or s['type'] == 'edge' or identity == IDENTITY.get(row['record'])
            need(about, f"{name} cites {w} about {s['ref']}")
    counted = {(r['record'], r['image']) for r in p['rows']}
    for item in p['leftOut']:
        need(item['reason'] in REASONS and item['why'], f"{item['item']} is left out without a reason")
        need((item['record'], item['item']) not in counted, f"{item['item']} is counted and left out")
    need(not p['reviewer'] or p['status'] == 'accepted', 'a reviewer without a decision')
    need(p['reviewer'] or p['status'] == 'proposed', 'accepted without a reviewer')


def breadth(p, record, filter='established', preview=False):
    """Distinct worlds. No row, or no signature, gives no number."""
    allowed = {'established', 'conjectural'} if filter == 'inclusive' else {'established'}
    found = {r['world'] for r in p['rows'] if r['record'] == record and r['status'] in allowed}
    return len(found) if found and (p['reviewer'] or preview) else None


def rejects(change, expected):
    bad = deepcopy(packet)
    change(bad)
    try:
        validate(bad)
    except ValueError as error:
        check(expected in str(error), f'expected {expected!r}, got {str(error)!r}')
        return 1
    check(False, f'a broken copy passed, expected {expected!r}')


validate(packet)
# Unsigned, so no lane value follows and the nine claims stay blocked.
check(all(breadth(packet, r) is None for r in packet['home']), 'an unsigned roster gives a number')
blocked = {c['subject']['ref'] for c in claims.values() if c['subject'].get('lane') == 'LN-R01'}
check(all(c['editStatus'] == 'blocked' for c in claims.values() if c['subject'].get('lane') == 'LN-R01'), 'a breadth claim lost its block')
pinned = {i: (r.get('measurements') or {}).get('LN-R01') for i, r in records.items() if 'LN-R01' in (r.get('measurements') or {})}
check(blocked | set(pinned) == set(packet['home']), 'a record with a breadth value is missing from the roster')

# The two tables of the proposal state the same numbers and the same evidence.
def table(heading):
    text = (root / 'docs/review/PROPOSAL_R04_MANIFESTATIONS.md').read_text(encoding='utf-8')
    body = text.split(f'\n## {heading}\n')[1].split('\n## ')[0]
    rows = [[c.strip() for c in line.split('|')[1:-1]] for line in body.splitlines() if line.startswith('|')]
    return rows[2:]


check([r[0] for r in table('Finding')] == list(packet['home']), 'the first table misses a record')
for rid, demo, count, *_ in table('Finding'):
    shown = breadth(packet, rid, preview=True)
    check(count == ('none' if shown is None else str(shown)), f'{rid} counts {shown}, the table says {count}')
    check(demo.split()[0].strip(',') == str(pinned.get(rid, 'none')), f'{rid} demo value is {pinned.get(rid)}, the table says {demo}')
check([(r[0], r[3]) for r in table('Roster for review')]
      == [(r['record'], ', '.join(w[4:] for w in r['witness'])) for r in packet['rows']], 'the second table differs from the roster')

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
signed = {**deepcopy(packet), 'reviewer': 'A. Reader', 'status': 'accepted'}
validate(signed)
check(breadth(signed, 'E01') == 5 and breadth(signed, 'B04') is None, 'a signed roster')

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
    rejects(lambda p: p.update(status='accepted'), 'without a reviewer'),
))
print(f"R04 roster: {len(packet['worlds'])} worlds, {len(packet['rows'])} manifestations for {len({r['record'] for r in packet['rows']})} records, "
      f"{len(packet['leftOut'])} left out with a reason, {broken} broken copies rejected. Unsigned, so every breadth stays unknown.")
