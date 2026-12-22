"""Neutral stratum, WD information loss and the local leg."""
from fractions import Fraction
import json
from chart_packet import check, data, packet

ch, edges, c = packet('07', 'localarith', 'fsparam geomize')
check(c['a']['domain']['target'] == 'semisimple-Weil' and 'omits monodromy'
      in edges['fsparam']['card']['body'], 'scope')
check(c['c']['domain']['stratum'] == 'b' and c['d']['domain']['stratum'] == 'neutral'
      and 'G_b' in c['c']['value'], 'stratum')
for q in (3, 5):
    # N maps e2 to n*e1. Only n=0 retains e2 in the kernel.
    phi = (Fraction(1,q), 1)
    denominators = []
    for n in (0, 1):
        check(phi[0]*n/phi[1] == Fraction(n,q), 'WD relation')
        t = Fraction(1,2)
        denominators.append((1-t*phi[0])*(1-t if n == 0 else 1))
    check(denominators[0]*2 == denominators[1], 'lost monodromy')
claims = {x['id']: x for x in map(json.loads, (data/'claims/claims.jsonl').read_text().splitlines())}
for cid in ['CLM-0295', 'CLM-0296', 'CLM-0297']:
    x = claims[cid]
    check(x['subject'] == dict(type='record', ref='Z20') and x['domain']['legs'] == 1
          and x['domain']['convention'] == 'untwisted', cid)
route = json.loads((data/'routes/prime-to-adele.json').read_text())
check('Z20' in route['steps'][8]['text'] and set(c['e']['dependsOn']) ==
      {'CLM-0180','CLM-0295'}, 'route gap')
check('0 and 1' in claims['CLM-0297']['value'], 'modification order')
print('C07: semisimple collision, neutral stratum, Z20 and route boundary')
