"""Check the five columns against the actual cards and their supporting claims."""
import json
from chart_packet import check, data, root

records = {r['id']: r for r in json.loads((data/'entities/records.json').read_text())['records']}
claims = {c['id']: c for c in map(json.loads, (data/'claims/claims.jsonl').read_text().splitlines())}
keys = dict(S='structure', Sy='symmetry', D='dimension', C='classification', R='realization')


def verify(packet, roster):
    path = f'docs/review/charts/r-{packet}.md'
    seen = []
    own = set()
    for line in (root/path).read_text().splitlines():
        if not line.startswith('| ') or line.startswith('| ID '):
            continue
        rid, *cells = map(str.strip, line.strip('|').split('|'))
        seen.append(rid)
        for key, suffix in zip(keys, cells, strict=True):
            cid = 'CLM-' + suffix
            c = claims[cid]
            check(c['subject']['type'] == 'record' and c['subject']['ref'] == rid
                  and c['predicate'] == keys[key], cid + ' wrong cell')
            text = records[rid]['principles'][key]['text']
            check(text.strip(), rid + ' missing card text')
            if c['source'].startswith(path+'#'):
                own.add(cid)
                check(c['source'] == path+'#'+rid.lower() and text == c['value'], cid + ' card drift')
                if key == 'D':
                    check(c['domain']['measure'] and 'lane' not in c['subject'], cid + ' dimension scope')
    check(seen == roster.split(), path + ' roster')
    check(own == {i for i, c in claims.items() if c['source'].startswith(path+'#')}, path + ' missing rows')


verify(13, 'M03 M04 M05 M06 M07 M08 M09')
check(set(claims['CLM-0408']['dependsOn']) == {'CLM-0215', 'CLM-0216'}, 'both inertia cases')
check(claims['CLM-0398']['domain'] == dict(primeClass='odd', orientation='arithmetic'), 'M05 Frobenius scope')

verify(14, 'E02 E03 E04 E05 E06 h1E fE LEs')
for p, ids in [(3, ('0320', '0322')), (5, ('0321', '0323'))]:
    for a, suffix in zip((1, 4), ids):
        points = 1 + sum((y*y - x**3 + a*x) % p == 0 for x in range(p) for y in range(p))
        check(p + 1 - points == int(claims['CLM-'+suffix]['value']), 'CLM-'+suffix+' trace')
check({'CLM-0321', 'CLM-0323'} <= set(claims['CLM-0421']['dependsOn'])
      and claims['CLM-0421']['domain']['prime'] == 5
      and '−2 and +2' in claims['CLM-0421']['value'], 'CLM-0421 ordered fifth coefficients')
