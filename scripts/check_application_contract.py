"""R05: the proposed contract for typed applications, tried on all six relations.

Review fixture only. Nothing here is live and no inference is licensed. Every
rule has a broken copy that must fail and name the step or term it broke."""
from copy import deepcopy
import json
import re
from chart_packet import check, data, root

packet = json.loads((root / 'docs/review/r05-applications.json').read_text(encoding='utf-8'))
signatures = packet['signatures']
types = {f"{f['id']}.{s}" for f in json.loads((data / 'entities/edgetypes.json').read_text())['families'] for s in f['subtypes']}
notions = {n['id'] for n in json.loads((data / 'entities/sameness.json').read_text())['notions']}
records = {r['id'] for r in json.loads((data / 'entities/records.json').read_text())['records']}
edges = {e['id']: e for e in json.loads((data / 'relations/edges.json').read_text())['edges']}
claims = {c['id']: c for c in map(json.loads, (data / 'claims/claims.jsonl').read_text().splitlines())}
LEVELS = {'equality', 'isomorphism', 'equivalence', '2-cell'}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def heading(ref):
    path, anchor = ref.split('#')
    names = re.findall(r'^#+ (.+)$', (root / path).read_text(encoding='utf-8'), re.M)
    return anchor in {re.sub(r'\s', '-', re.sub(r'[^\w\s-]', '', n.lower()).strip()) for n in names}


def witness(step, app, bound):
    """Claims must concern this relation or a record the step uses, in the same scope."""
    need(step.get('witness'), f"{step['id']} has no witness")
    for w in step['witness']:
        if isinstance(w, dict):
            need(heading(w['locator']), f"{step['id']} locator {w['locator']}")
            continue
        need(w in claims, f"{step['id']} unknown claim {w}")
        claim = claims[w]
        subject = claim['subject']
        need(claim['editStatus'] in ('reviewer-ready', 'accepted') and claim['mathStatus'] == 'established',
             f"{step['id']} rests on {w}, which is {claim['editStatus']}")
        need(subject.get('ref') == app['edge'] or subject.get('ref') in bound or subject['type'] in ('chart-edge', 'route-step'),
             f"{step['id']} cites {w} about {subject.get('ref')}")
        domain, scope = claim.get('domain') or {}, app['scope']
        need('prime' not in domain or domain['prime'] == scope.get('prime'), f"{step['id']} uses {w} at another prime")
        need(domain.get('primeClass') != 'odd' or scope.get('prime', 1) % 2 == 1, f"{step['id']} uses {w} outside odd primes")
        need('example' not in domain, f"{step['id']} generalizes the example in {w}")


def validate(app):
    edge, terms = edges.get(app['edge']), app['terms']
    need(edge and app['id'].startswith(app['edge'] + '/'), f"{app['id']} is not local to a relation")
    need(app['display'] == [edge['a'], edge['b']], f"{app['id']} display {app['display']}")
    need(app['status'] == 'accepted' if app['reviewer'] else app['status'] == 'proposed', f"{app['id']} status without a reviewer")
    need(app['limits'], f"{app['id']} states no limit")
    made = {name for name, t in terms.items() if 'record' not in t and 'supplied' not in t}
    for name, t in terms.items():
        need('record' not in t or t['record'] in records, f'{name} is not a record')
    outputs = [s['out'] for s in app['steps']]
    need(len(set(outputs)) == len(outputs), f"{app['id']} binds a term twice")
    need(made <= set(outputs), f'{sorted(made - set(outputs))} is never constructed')
    ready = set(terms) - set(outputs)
    chosen = {s['roles'][signatures[key(s)]['chosen']] for s in app['steps'] if key(s) in signatures and 'chosen' in signatures[key(s)]}
    for step in app['steps']:
        name, sig = step['id'], signatures.get(key(step))
        need(step['type'] in types, f"{name} type {step['type']}")
        need(sig, f'{name} has no signature')
        need(set(step['roles']) == set(sig['roles']), f'{name} roles')
        need(step.get('variance') == sig.get('variance'), f'{name} variance')
        used = []
        for role, want in sig['roles'].items():
            got = step['roles'][role]
            need(isinstance(got, list) == isinstance(want, list), f'{name} {role} shape')
            got, want = (got, want) if isinstance(want, list) else ([got], [want])
            need(len(got) == len(want), f'{name} {role} length')
            for term, kinds in zip(got, want):
                need(term in terms, f'{name} {role} unbound {term}')
                need(terms[term]['kind'] in kinds.split('|'), f"{name} {role} kind {terms[term]['kind']}")
                need(term in ready or term in chosen and term == step['out'], f'{name} uses {term} before it is built')
                used.append(terms[term])
        out = terms.get(step['out'])
        need(out and out['kind'] == sig['out'], f'{name} output')
        bases = [t['base'] for t in used if 'base' in t]
        if sig['base'] == 'same':
            need(len(set(bases) | {out.get('base')}) == 1, f'{name} mixes bases {bases}')
        if sig['base'] == 'first':
            need(out['base'] == bases[0], f'{name} base {out["base"]}')
        if sig['base'] == 'second':
            need(out['base'] == bases[1], f'{name} base {out["base"]}')
        if sig['base'] == 'along':
            need((used[0]['base'], out['base']) == (used[1]['source'], used[1]['target']), f'{name} base change')
        if sig.get('needs') == 'notion':
            need(step.get('notion') in notions, f'{name} names no notion of sameness')
        if sig.get('needs') == 'level':
            need(step.get('level') in LEVELS, f'{name} names no level of equality')
        need(not step['type'].startswith('ET05') or step.get('family', '').strip(), f'{name} names no family')
        witness(step, app, {t.get('record') for t in used} | {out.get('record')})
        ready.add(step['out'])


def key(step):
    return step['type'] + (':' + step['recipe'] if 'recipe' in step else '')


def rejects(app, change, expected):
    bad = deepcopy(app)
    change(bad)
    try:
        validate(bad)
    except ValueError as error:
        check(expected in str(error), f"{app['id']}: expected {expected!r}, got {str(error)!r}")
        return 1
    check(False, f"{app['id']}: a broken copy passed, expected {expected!r}")


apps = {a['edge']: a for a in packet['applications']}
check(set(apps) == set(edges) and len(apps) == len(packet['applications']), 'one application per relation')
check(set(signatures) == {key(s) for a in apps.values() for s in a['steps']}, 'unused or missing signature')
# The steps of the reviewed R05 table must reappear in the same order.
for line in (root / 'docs/review/charts/r-05.md').read_text(encoding='utf-8').splitlines():
    cells = [c.strip() for c in line.split('|')[1:-1]]
    if cells and cells[0] in apps:
        steps = iter(s['type'] for s in apps[cells[0]]['steps'])
        check(all(any(t == s for s in steps) for t in cells[2].split()), f'{cells[0]} differs from its R05 row')
        cited = {f'CLM-{int(n):04}' for n in cells[6].split()}
        used = {w for s in apps[cells[0]]['steps'] for w in s['witness'] if isinstance(w, str)}
        check(used <= cited, f'{cells[0]} cites {sorted(used - cited)} outside its R05 row')
broken = 0
for app in apps.values():
    validate(app)
    reordered = deepcopy(app)
    for step in reordered['steps']:
        step['roles'] = dict(reversed(list(step['roles'].items())))
    validate(reordered)
    for i, step in enumerate(app['steps']):
        name = step['id']
        broken += rejects(app, lambda a: a['steps'][i].pop('witness'), f'{name} has no witness')
        broken += rejects(app, lambda a: a['steps'][i].update(type='ET99.unknown'), f'{name} type')
        broken += rejects(app, lambda a: a['steps'][i]['roles'].update(extra='x'), f'{name} roles')
        for role, value in step['roles'].items():
            if isinstance(value, list):
                broken += rejects(app, lambda a: a['steps'][i]['roles'][role].reverse(), f'{name} {role} kind')
                broken += rejects(app, lambda a: a['steps'][i]['roles'][role].pop(), f'{name} {role} length')
        if 'variance' in step:
            broken += rejects(app, lambda a: a['steps'][i].update(variance='none'), f'{name} variance')
    if len(app['steps']) > 1:
        broken += rejects(app, lambda a: a['steps'].reverse(), 'before it is built')
a = apps
broken += rejects(a['classif'], lambda x: x['steps'][3].pop('notion'), 'notion of sameness')
broken += rejects(a['classif'], lambda x: x['steps'][4].pop('level'), 'level of equality')
broken += rejects(a['classif'], lambda x: x['display'].reverse(), 'display')
broken += rejects(a['analytify'], lambda x: x['terms']['ℚ→ℂ'].update(target='ℝ'), 'extend base change')
broken += rejects(a['analytify'], lambda x: x['terms']['E_ℂ'].update(base='ℚ'), 'extend base change')
broken += rejects(a['intmodel'], lambda x: x['steps'][2].update(notion='SN99'), 'notion of sameness')
broken += rejects(a['mapstack'], lambda x: x['steps'][1].update(witness=['CLM-0042']), 'which is blocked')
broken += rejects(a['mapstack'], lambda x: x['terms']['X'].update(base='ℂ'), 'mixes bases')
broken += rejects(a['holonomy'], lambda x: x['steps'][1].update(witness=['CLM-0153']), 'generalizes the example')
broken += rejects(a['flowglue'], lambda x: x['scope'].update(prime=7), 'at another prime')
broken += rejects(a['flowglue'], lambda x: x['terms']['A10'].update(record='A99'), 'is not a record')
broken += rejects(a['flowglue'], lambda x: x.update(status='accepted'), 'status without a reviewer')
print(f"R05 contract: {len(apps)} relations, {sum(len(x['steps']) for x in apps.values())} steps, {len(signatures)} signatures, {broken} broken copies rejected")
