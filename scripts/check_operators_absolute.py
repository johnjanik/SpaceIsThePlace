"""R08. Reviews of O19 to O22 and Q09 to Q11, the names attached to them, and the six conjectural claims."""
from copy import deepcopy
import json
import re

import examples_operators_absolute
from chart_packet import check, data
from intake_packet import charts, must_fail, run

SIX = ['CLM-0173', 'CLM-0174', 'CLM-0183', 'CLM-0184', 'CLM-0185', 'CLM-0187']
claims = {c['id']: c for c in map(json.loads, (data / 'claims/claims.jsonl').read_text(encoding='utf-8').splitlines())}
route = json.loads((data / 'routes/prime-to-adele.json').read_text(encoding='utf-8'))
edges = json.loads((data / 'relations/edges.json').read_text(encoding='utf-8'))
table = {row[0]: re.findall(r'CLM-\d{4}', row[-1]) for row in (
    [cell.strip() for cell in line.strip('| ').split(' | ')]
    for line in (charts / 'r-08.md').read_text(encoding='utf-8').splitlines() if re.match(r'\| CLM-\d{4} \|', line))}


def conjectural(claims, table):
    """The six claims stay conjectural and blocked, and the table names everything that waits for them."""
    check(sorted(table) == SIX, 'the table does not list the six claims')
    for key in SIX:
        claim = claims[key]
        check(claim['mathStatus'] == 'conjectural' and claim['editStatus'] == 'blocked' and claim['reason'], f'{key} is no longer blocked')
        waiting = sorted(c['id'] for c in claims.values() if key in c.get('dependsOn', []))
        check(waiting == sorted(table[key]), f'{key} waiting list')
        check(set(waiting) <= set(SIX), f'{key} is used outside the table')
    used = json.dumps([route, edges])
    check(not any(key in used for key in SIX), 'a route step or a relation rests on a conjectural claim')


conjectural(claims, table)
for key, field, value in (('CLM-0174', 'editStatus', 'reviewer-ready'), ('CLM-0187', 'mathStatus', 'established')):
    copy = deepcopy(claims)
    copy[key][field] = value
    must_fail(key, conjectural, copy, table)
copy = deepcopy(claims)
copy['CLM-0001']['dependsOn'] = ['CLM-0185']
must_fail('CLM-0185', conjectural, copy, table)
must_fail('six claims', conjectural, claims, {k: v for k, v in table.items() if k != 'CLM-0183'})
run('08', r'(O19|O2[0-2]|Q09|Q1[01])', examples_operators_absolute)
