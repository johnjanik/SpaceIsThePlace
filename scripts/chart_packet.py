"""Checks shared by published chart packets. Labels come from the packet itself."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
data = root / 'data'


def check(ok, context):
    if not ok:
        raise SystemExit('Chart evidence: '+context)


def packet(number, name, owned):
    doc = root / f'docs/review/charts/chart-{number}.md'
    text = doc.read_text(encoding='utf-8')
    chart = json.loads((data / f'charts/{name}.json').read_text(encoding='utf-8'))
    edges = {e['id']: e for e in chart['edges']}
    claims = {c['id']: c for c in map(json.loads, (data / 'claims/claims.jsonl').read_text().splitlines())}
    result = {}
    covered = set()
    for line in text.splitlines():
        if not line.startswith('| c'+number+'-'):
            continue
        _, label, cid, edge, predicate, _ = map(str.strip, line.split('|'))
        c = claims[cid]
        check(c['subject'] == dict(type='chart-edge', chart=name, ref=edge), cid+' endpoint')
        check(cid in edges[edge]['support']['refs'] and c['predicate'] == predicate, cid+' support')
        path, anchor = c['source'].split('#', 1)
        check(root / path == doc and '## '+anchor.replace('-', ' ')+'\n' in text.lower(), cid+' source')
        check(label not in result, label)
        result[label.split('-')[1]] = c
        covered.add(edge)
    check(covered == set(owned.split()), name+' edge inventory')
    return chart, edges, result
