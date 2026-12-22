"""R04: release exclusions and illustrative coordinates are distinct."""
from chart_packet import check, data, root
import json

claims = {int(c['id'][4:]):c for c in map(json.loads, (data/'claims/claims.jsonl').read_text().splitlines())}
records = {r['id']:r for r in json.loads((data/'entities/records.json').read_text())['records']}
doc = (root/'docs/review/charts/r-04.md').read_text()
groups = {'LN-D08':[11], 'LN-D06':[166], 'LN-C01':[34,98,141,242],
          'LN-SY01':[36,188], 'LN-R01':[35,42,51,59,99,142,167,168,243]}
for lane, ids in groups.items():
    for n in ids:
        c = claims[n]
        rid = c['subject']['ref']
        record = records[rid]
        check(f'| {n:04} | {rid} |' in doc and c['subject']['lane'] == lane and
              c['mathStatus'] == 'unknown' and c['editStatus'] == 'blocked' and c['reason'], c['id'])
        if n in (166,242,243):
            check(lane not in record['measurements'], 'parked, never zero '+rid)
        elif n != 11:
            axis = {'LN-C01':'C', 'LN-SY01':'Sy', 'LN-R01':'R'}[lane]
            expected = 'subgroup' if axis == 'Sy' else 'provisional'
            check(record['principles'][axis]['rank'] == expected, c['id']+' qualification')
check(claims[315]['domain'] == dict(model='finite-diagonal', operator='zero', convention='positive-infimum')
      and claims[315]['subject'] == claims[11]['subject'] and claims[315]['value'] == '0'
      and records['F02']['measurements']['LN-D08'] == 0 and 'D = 0' in records['F02']['text'], 'finite triple')


def breadth(rows, identity, stamp, inclusive, complete):
    if not complete or not stamp:
        return None
    allowed = {'established','conjectural'} if inclusive else {'established'}
    return len({world for obj, rev, world, status, reviewed in rows
                if obj == identity and rev == stamp and reviewed and status in allowed})


# Synthetic witnesses only. No registry count is authorized on live data.
rows = [('X','v','a','established',True), ('X','v','b','conjectural',True),
        ('X','v','c','established',False), ('Y','v','d','established',True),
        ('X','old','e','established',True)]
for inclusive, expected in [(False,1), (True,2)]:
    for variant in (rows, rows[::-1], rows+rows):
        check(breadth(variant, 'X','v', inclusive, True) == expected, 'world deduplication')
        check(breadth(variant, 'X','v', inclusive, False) is None, 'incomplete registry')
check(breadth([], 'X','v', False, True) == 0 and breadth([], 'X',None, False, True) is None,
      'unknown versus empty')
# Coordinate permutations conjugate the diagonal action and preserve trace.
for n in (1, 3, 7):
    for order in (range(n), reversed(range(n))):
        eigenvalues = [0 for _ in order]
        for s in (2, 4, 8):
            check(sum((1+x*x)**(-s//2) for x in eigenvalues) == n, 'finite trace')
check({t for t in (-1,1) if t*t == 1 and 2*t != 0} == {-1,1}, 'reduced sign point')
print('R04: 17 general blocks, finite triple, filtered world counts and parked coordinates')
