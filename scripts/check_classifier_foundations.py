"""R03 scope and mathematical counterexamples."""
import json
import re
from chart_packet import check, data, root

docs = root / 'docs'
ledger = (docs / 'review/charts/r-03.md').read_text()
matrix = (docs / 'COVERAGE_MATRIX.md').read_text()
parents = set(re.findall(r'^\| (Q0[1-5]-\d{3}) ', matrix, re.M))
cross = {x['key']: x for x in map(json.loads, (data/'review/crosswalk.jsonl').read_text().splitlines())}
seen, covered = set(), set()
for line in ledger.splitlines():
    if not line.startswith('| Q0'):
        continue
    _, q, link, codes, scope, state, _ = map(str.strip, line.split('|'))
    tag, path, anchor = re.fullmatch(r'\[(\w+)\]\(../../(CLASSIFIERS_\w+.md)#(\w+)\)', link).groups()
    section = (docs/path).read_text().split('## '+tag+'\n')[1].split('\n## ')[0]
    check(tag.lower() == anchor and tag not in seen and q in section and 'MSC2020 '+codes in section, link)
    check(scope and state in ('new','existing'), q)
    if state == 'new':
        x = cross[q+'#'+anchor]
        check(any(m['to'] == f'docs/{path}#{anchor}' for m in x['maps']), q+' review')
    seen.add(tag)
    covered.add(q)
check(covered == parents and len(covered) == 73 and len(seen) == 99, 'Q01–05 coverage')
check(parents <= {x['parent'] for x in cross.values()}, 'missing parent')
# C2 acts on two points. The identity and the swap have distinct fixed sets.
actions = [(0, 1), (1, 0)]
check([sum(i == a[i] for i in range(2)) for a in actions] == [2, 0], 'group versus action')
# Distinct k[ε]/ε²-valued points reduce to one k-point.
points = {(0, 0), (0, 1)}
check(len({p[0] for p in points}) < len(points), 'residue lost tangent data')
claims = {c['id']: c for c in map(json.loads, (data/'claims/claims.jsonl').read_text().splitlines())}
claim = claims['CLM-0077']
check(claim['subject']['ref'] == 'classif' and 'Spec ℚ → E04' in claim['value'], 'classifying direction')
check(claims["CLM-0227"]["value"].startswith("No uniform finite"), "B01 family")
check({"B01","B02"} <= set(json.loads((data/"views/scaffold.json").read_text())["gutter"]), "classifier gutter")
print('R03: 73 parents, 99 reviews, action, infinitesimal point and classifying map')
