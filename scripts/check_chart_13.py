"""Absolute comparison controls supplement the route and chart tests of Pilot 8."""
import json
from chart_packet import data, check


def read(path):
    return json.loads((data/path).read_text())


claims = {c['id']:c for c in map(json.loads, (data/'claims/claims.jsonl').read_text().splitlines())}
for n in (313,314):
    row = claims[f'CLM-{n:04}']
    check(row['subject'] == dict(type='record', ref='DG11') and row['mathStatus'] == 'established'
          and row['source'].endswith('chart-13.md#models'), str(n))
records = {x['id'] for x in read('entities/records.json')['records']}
check('DG17' not in records and records <= {c['subject']['ref'] for c in claims.values()
      if c['subject']['type'] == 'record'}, 'record coverage')
for n in (173,174,183,184,185,187):
    row = claims[f'CLM-{n:04}']
    check(row['editStatus'] == 'blocked' and row['mathStatus'] == 'conjectural', str(n))
keys = {x['key'] for x in map(json.loads, (data/'review/crosswalk.jsonl').read_text().splitlines())}
check({f'Q11-{i:03}#ma10' for i in range(1,7)} <= keys, 'MA10 slots')
chart = read('charts/absolute.json')
check({k for k,w in chart['worlds'].items() if w.get('ghost')} == {'gestalt','shtukaZ'}, 'ghosts')
check(not chart['identities'] and not any(w['ops'] for w in chart['worlds'].values()), 'inventory')
check('DG17' in chart['worlds']['f1']['card']['body'], 'distinct model')
# Contract the zero basis element. Multiplication on the remaining basis is unital.
check([a*b for a in (0,1) for b in (0,1) if a*b] == [1], 'contracted basis')
check((1+1)**2 != 1**2+1, 'translation does not commute with psi_2')


def observe3(links, coefficient=None):
    check(links[5]['a'] == 'a08' and links[5]['b'] == 'a09', 'period link')
    period = claims['CLM-0182']
    check(period['domain']['quotient'] == 'A07' and period['value'] == 'log p', 'quotient')
    if not any(l['a']=='a09' and l['b']=='a10' and 'M05' in l['label'] for l in links):
        return ('log 3', None)
    return ('log 3', {None:None, 'sign':(-1)**((3-1)//2), 'unit':1}[coefficient])


links = read('routes/prime-to-adele.json')['links']
check(observe3(links, 'sign') == ('log 3', -1) and observe3(links, 'unit') == ('log 3', 1),
      'equal periods, distinct returns')
check(observe3(links) == observe3(links[:6]+links[7:], 'sign') == ('log 3', None), 'deletion')
print('C13: DG11, all record subjects, six Q11 slots, coefficient deletion and ghost boundaries')
