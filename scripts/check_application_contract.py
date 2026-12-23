"""R05: the proposed contract for typed applications, tried on all six relations.

Review fixture only. No application is live and no inference is licensed. Every
condition has a broken copy that must fail, and the message names the
application, step or term it broke."""
from copy import deepcopy
import json
import re
from chart_packet import check, data, root


def need(ok, why):
    if not ok:
        raise ValueError(why)


def once(pairs):
    names = [k for k, _ in pairs]
    for n in names:
        need(names.count(n) == 1, f'{n} is written twice')
    return dict(pairs)


raw = (root / 'docs/review/r05-applications.json').read_text(encoding='utf-8')
packet = json.loads(raw, object_pairs_hook=once)
signatures = packet['signatures']
types = {f"{f['id']}.{s}" for f in json.loads((data / 'entities/edgetypes.json').read_text())['families'] for s in f['subtypes']}
notions = {n['id'] for n in json.loads((data / 'entities/sameness.json').read_text())['notions']}
records = {r['id'] for r in json.loads((data / 'entities/records.json').read_text())['records']}
edges = {e['id']: e for e in json.loads((data / 'relations/edges.json').read_text())['edges']}
claims = {c['id']: c for c in map(json.loads, (data / 'claims/claims.jsonl').read_text().splitlines())}
charts = {f.stem: json.loads(f.read_text(encoding='utf-8')) for f in (data / 'charts').glob('*.json')}
stops = json.loads((data / 'routes/prime-to-adele.json').read_text(encoding='utf-8'))['steps']
LEVELS = {'equality', 'isomorphism', 'equivalence', '2-cell'}
STAGES = ['positive', 'parallel', 'compact-parallel']          # each one includes those before it
STATUS = {'proposed', 'accepted', 'rejected', 'reopened'}
FREE = {'base-map', 'coefficient-field', 'group-element'}      # kinds without a base
APP = {'id', 'edge', 'display', 'status', 'reviewer', 'proposer', 'scope', 'terms', 'steps', 'result', 'reverse', 'limits'}
STEP = {'id', 'type', 'recipe', 'roles', 'out', 'witness', 'variance', 'notion', 'world', 'level', 'family'}
TERM = {'record', 'supplied', 'kind', 'base', 'source', 'target'}
listed = []


def words(value):
    return isinstance(value, str) and bool(value.strip())


def names(value):
    return value if isinstance(value, list) else [value]


def key(step):
    return step['type'] + (':' + step['recipe'] if 'recipe' in step else '')


def usable(w, step, seen):
    """The claim and everything it depends on must be established and at least reviewer-ready."""
    if w not in seen:
        seen.add(w)
        c = claims[w]
        need(c['mathStatus'] == 'established' and c['editStatus'] in ('reviewer-ready', 'accepted'),
             f"{step['id']} rests on {w}, which is {c['mathStatus']} and {c['editStatus']}")
        for p in c.get('dependsOn', []):
            usable(p, step, seen)


def meets(scope, selector, value):
    if selector == 'primeClass':
        return value == 'odd' and scope.get('prime', 2) % 2 == 1
    if selector == 'stage':
        return scope.get('stage') in STAGES[STAGES.index(value):]
    return scope.get(selector) == value


def witness(step, app, used, out):
    """used and out are the records of this step."""
    need(step.get('witness'), f"{step['id']} has no witness")
    for w in step['witness']:
        need(isinstance(w, str) and w in claims, f"{step['id']} unknown claim {w}")
        usable(w, step, set())
        subject, domain = claims[w]['subject'], dict(claims[w].get('domain') or {})
        about = f"{step['id']} cites {w} about {subject.get('ref')}"
        if subject['type'] == 'chart-edge':
            ident = charts[subject['chart']].get('identities', {}).get(domain.pop('identity', None), {'dots': {}, 'edges': []})
            ends = [(ident['dots'][e['a']]['ref'], ident['dots'][e['b']]['ref']) for e in ident['edges'] if e['over'] == subject['ref']]
            need(any(a in used and b == out for a, b in ends), f"{about}, whose arrow does not run through this step")
            listed.append(f"{app['id']} {step['id']}: {w}, arrow {subject['ref']}")
        elif subject['type'] == 'route-step':
            need(any(r and re.search(rf'\b{r}\b', stops[subject['ref']]['title']) for r in used | {out}), f'{about}, a stop without a record of this step')
            listed.append(f"{app['id']} {step['id']}: {w}, route step {subject['ref']}")
        else:
            need(subject['ref'] == app['edge'] or subject['ref'] in used | {out}, about)
        for selector, value in domain.items():
            need(meets(app['scope'], selector, value), f"{step['id']} uses {w} outside its scope, {selector} {value}")


def person(value):
    return isinstance(value, dict) and set(value) == {'name', 'date'} and words(value['name']) and bool(re.fullmatch(r'\d{4}-\d\d-\d\d', str(value['date'])))


def validate(app):
    name, edge, terms, steps, scope = app['id'], edges.get(app['edge']), app['terms'], app['steps'], app['scope']
    need(edge and name.startswith(app['edge'] + '/'), f'{name} is not local to a relation')
    for s in steps:
        need({'id', 'type', 'roles', 'out'} <= set(s) <= STEP, f"{name} {s.get('id')} fields {sorted(set(s) ^ {'id', 'type', 'roles', 'out'})}")
    need(APP <= set(app) <= APP | {'reason'}, f'{name} fields {sorted(APP ^ set(app))}')
    need(app['display'] == [edge['a'], edge['b']], f"{name} display {app['display']}")
    maker, judge, status = app['proposer'], app['reviewer'], app['status']
    need(isinstance(maker, dict) and set(maker) == {'kind', 'name', 'date'} and all(map(words, maker.values())), f'{name} proposer {maker}')
    need(status in STATUS and (status == 'proposed') == (judge is None), f'{name} status {status} with reviewer {judge}')
    need(judge is None or person(judge) and judge['name'] != maker['name'], f'{name} reviewer {judge}')
    need(status != 'reopened' or words(app.get('reason')), f'{name} reopened without a reason')
    need(isinstance(app['limits'], list) and app['limits'] and all(map(words, app['limits'])), f'{name} states no limit')
    need(words(app['reverse']), f'{name} states no reverse reading')

    kinds = FREE | {k for s in signatures.values() for v in [*s['roles'].values(), s['out']] for n in names(v) for k in n.split('|')}
    outputs = [s['out'] for s in steps]
    for t, v in terms.items():
        need(v.get('kind') in kinds, f"{t} has the unknown kind {v.get('kind')}")
        need(('base' in v) != (v['kind'] in FREE), f"{t} is a {v['kind']} {'with' if 'base' in v else 'without'} a base")
        need('record' not in v or v['record'] == t and t in records, f"{t} is not the record {v.get('record')}")
        need('supplied' not in v or 'record' not in v and t not in outputs and words(v['supplied']), f'{t} is both supplied and something else')
        need('supplied' in v or 'record' in v or t in outputs, f'{t} is never constructed')
        for k in set(v) - TERM:
            need(scope.get(k) == v[k], f'{t} has {k} {v[k]}, the scope {scope.get(k)}')
    need(set(app['display']) <= set(terms), f"{name} does not bind {sorted(set(app['display']) - set(terms))}")
    need(scope.get('base') == terms[app['display'][0]]['base'], f"{name} scope base {scope.get('base')}")
    for i, s in enumerate(steps):
        need(outputs.count(s['out']) == 1, f"{s['id']} binds {s['out']} a second time")
        need([x['id'] for x in steps].count(s['id']) == 1, f"{s['id']} names two steps")
        need(i == len(steps) - 1 or any(s['out'] in names(v) for x in steps[i + 1:] for v in x['roles'].values()), f"{s['id']} builds {s['out']}, which no later step uses")
    spoken = {n for s in steps for v in s['roles'].values() for n in names(v)} | set(outputs)
    need(set(terms) <= spoken, f'{sorted(set(terms) - spoken)} is never used')
    need(app['result'] in outputs, f"{name} result {app['result']}")

    ready, made = set(terms) - set(outputs), {}
    for step in steps:
        name, roles, sig = step['id'], step['roles'], signatures.get(key(step))
        need(step['type'] in types, f"{name} type {step['type']}")
        need(sig, f'{name} has no signature {key(step)}')
        need(set(roles) == set(sig['roles']), f'{name} roles')
        need(step.get('variance') == sig.get('variance'), f'{name} variance')
        used, given = [], []
        for role, want in sig['roles'].items():
            got = roles[role]
            need(isinstance(got, list) == isinstance(want, list), f'{name} {role} shape')
            need(len(names(got)) == len(names(want)), f'{name} {role} length')
            for term, allowed in zip(names(got), names(want)):
                need(term in terms, f'{name} {role} unbound {term}')
                need(terms[term]['kind'] in allowed.split('|'), f"{name} {role} kind {terms[term]['kind']}")
                need(term == step['out'] if role == sig.get('chosen') else term in ready, f'{name} uses {term} before it is built')
                used.append(terms[term])
                if role != sig.get('chosen'):
                    given.append(terms[term])
        need(step['out'] in terms and terms[step['out']]['kind'] == sig['out'], f'{name} output')
        out, rule = terms[step['out']], sig['base']
        bases = {t['base'] for t in given if 'base' in t}
        if rule == 'same':
            need(bases | {out['base']} == {out['base']}, f"{name} mixes bases {sorted(bases | {out['base']})}")
        elif rule == 'along':
            need((given[0]['base'], out['base']) == (given[1]['source'], given[1]['target']), f'{name} base change')
        elif 'as' in rule:
            need(out['base'] == terms[roles[rule['as']]]['base'], f"{name} base {out['base']}")
        else:
            need((bases, out['base']) == ({rule['from']}, rule['to']), f"{name} leads from {sorted(bases)} to {out['base']}")
        carrier = terms[roles[sig['coefficients']]].get('coefficients') if 'coefficients' in sig else None
        need(out.get('coefficients') == carrier, f"{name} coefficients {out.get('coefficients')}")
        need(step.get('notion') in sig.get('notion', [None]), f"{name} notion of sameness {step.get('notion')}")
        need(words(step.get('world')) == ('notion' in sig), f'{name} names no world')
        need(step.get('level') in sig.get('level', [None]), f"{name} level of equality {step.get('level')}")
        need(not step['type'].startswith('ET05') or words(step.get('family')), f'{name} names no family')
        need('from' not in roles or roles['from'] != roles['to'], f"{name} compares {roles.get('from')} with itself")
        if 'paths' in roles:
            need(made.get(roles['pullback'], {}).get('legs') == roles['paths'], f"{name}: {roles['pullback']} is not the pullback of the two paths")
            need(made.get(roles['paths'][0], {}).get('family') == roles['family'], f"{name}: {roles['paths'][0]} does not classify {roles['family']}")
            ends = made.get(roles['comparison'], {})
            need((ends.get('from'), ends.get('to')) == (roles['family'], roles['pullback']), f"{name}: {roles['comparison']} does not run from {roles['family']} to {roles['pullback']}")
        witness(step, app, {t['record'] for t in used if 'record' in t}, out.get('record'))
        ready.add(step['out'])
        made[step['out']] = roles
    cited = {w for s in steps for w in s['witness']} | set(re.findall(r'CLM-\d{4}', ' '.join(app['limits'])))
    left = {c['id'] for c in claims.values() if c['subject'] == {'type': 'edge', 'ref': app['edge']} and c['mathStatus'] == 'established'} - cited
    need(not left, f"{app['id']} leaves out {sorted(left)}")


for sig in signatures.values():
    check(set(sig.get('notion', [])) <= notions and set(sig.get('level', [])) <= LEVELS, 'a signature admits an unknown notion or level')
apps = {a['id']: a for a in packet['applications']}
check(len(apps) == len(packet['applications']), 'an application ID occurs twice')
check({a['edge'] for a in apps.values()} >= {'classif', 'analytify', 'intmodel', 'mapstack', 'holonomy', 'flowglue'}, 'a legacy relation has no application')
check(set(signatures) == {key(s) for a in apps.values() for s in a['steps']}, 'unused or missing signature')
# The steps of the proposed R05 table must reappear in the same order. R05 itself has no reviewer yet.
for line in (root / 'docs/review/charts/r-05.md').read_text(encoding='utf-8').splitlines():
    cells = [c.strip() for c in line.split('|')[1:-1]]
    for app in apps.values():
        if cells and cells[0] == app['edge']:
            steps = iter(s['type'] for s in app['steps'])
            check(all(any(t == s for s in steps) for t in cells[2].split()), f'{cells[0]} differs from its R05 row')
            allowed = {f'CLM-{int(n):04}' for n in cells[6].split()}
            used = {w for s in app['steps'] for w in s['witness']}
            check(used <= allowed, f'{cells[0]} cites {sorted(used - allowed)} outside its R05 row')
for app in apps.values():
    validate(app)
    reordered = deepcopy(app)
    for step in reordered['steps']:
        step['roles'] = dict(reversed(list(step['roles'].items())))
    validate(reordered)
printed = sorted(set(listed))

# ---------- broken copies ----------
broken = 0


def rejects(app, change, expected):
    global broken
    bad = deepcopy(app)
    change(bad)
    try:
        validate(bad)
    except ValueError as error:
        check(expected in str(error), f"{app['id']}: expected {expected!r}, got {str(error)!r}")
        broken += 1
        return
    check(False, f"{app['id']}: a broken copy passed, expected {expected!r}")


def at(app, i):
    return next(s for s in app['steps'] if s['id'] == i)


for app in apps.values():
    for i, step in enumerate(app['steps']):
        n = step['id']
        rejects(app, lambda a: a['steps'][i].pop('witness'), f'{n} has no witness')
        rejects(app, lambda a: a['steps'][i].update(witness=[{'locator': 'docs/review/PROPOSAL_R05_CLASSIF.md#the-square-to-check'}]), f'{n} unknown claim')
        rejects(app, lambda a: a['steps'][i].update(witness=['CLM-9999']), f'{n} unknown claim')
        rejects(app, lambda a: a['steps'][i].update(type='ET99.unknown'), f'{n} type')
        rejects(app, lambda a: a['steps'][i].update(recipe='unknown'), f'{n} has no signature')
        rejects(app, lambda a: a['steps'][i].update(varianc='x'), f'{n} fields')
        rejects(app, lambda a: a['steps'][i].pop('out'), f'{n} fields')
        rejects(app, lambda a: a['steps'][i].update(variance='none'), f'{n} variance')
        rejects(app, lambda a: a['steps'][i]['roles'].update(extra='x'), f'{n} roles')
        for role, value in step['roles'].items():
            if isinstance(value, list):
                rejects(app, lambda a: a['steps'][i]['roles'][role].reverse(), f'{n} {role} kind')
                rejects(app, lambda a: a['steps'][i]['roles'][role].append('x'), f'{n} {role} length')
    if len(app['steps']) > 1:
        rejects(app, lambda a: a['steps'].reverse(), 'which no later step uses')
    for t, v in app['terms'].items():
        rejects(app, lambda a: a['terms'][t].update(kind='x'), f'{t} has the unknown kind')
        if 'base' in v:
            rejects(app, lambda a: a['terms'][t].pop('base'), f'{t} is a')
        if 'record' in v:
            rejects(app, lambda a: a['terms'][t].update(record='X01'), f'{t} is not the record')
c, an, im, ms, ho, fl = (apps[i] for i in ('classif/pointed-family', 'analytify/complex-points', 'intmodel/regular-model',
                                           'mapstack/genus-two', 'holonomy/parallel-form', 'flowglue/three'))
LL = {'kind': 'llm', 'name': 'Claude', 'date': '2026-12-23'}
rejects(c, lambda x: x.update(id='intmodel/x'), 'is not local')
rejects(c, lambda x: x.pop('proposer'), 'fields')
rejects(c, lambda x: x['display'].reverse(), 'display')
rejects(c, lambda x: x.update(proposer={'name': 'x'}), 'proposer')
rejects(c, lambda x: x.update(status='accepted'), 'status accepted')
rejects(c, lambda x: x.update(status='accepted', reviewer=LL), 'reviewer')
rejects(c, lambda x: x.update(status='accepted', reviewer={'name': 'Claude', 'date': '2026-12-23'}), 'reviewer')
rejects(c, lambda x: x.update(status='accepted', reviewer={'name': ' ', 'date': '2026-12-23'}), 'reviewer')
rejects(c, lambda x: x.update(status='reopened', reviewer={'name': 'A person', 'date': '2026-12-23'}), 'without a reason')
rejects(c, lambda x: x.update(limits=['']), 'states no limit')
rejects(c, lambda x: x.update(reverse=''), 'no reverse reading')
rejects(c, lambda x: x.update(result='U2'), 'result U2')
rejects(c, lambda x: x['terms'].update(Z={'kind': 'pointed-curve', 'base': 'ℚ'}), 'Z is never constructed')
rejects(c, lambda x: x['terms'].update(Z={'supplied': 'a spare curve', 'kind': 'pointed-curve', 'base': 'ℚ'}), "['Z'] is never used")
rejects(c, lambda x: x['terms']['P'].update(supplied='a curve'), 'P is both supplied')
rejects(c, lambda x: x['terms'].pop('E01'), "does not bind ['E01']")
rejects(c, lambda x: x['scope'].update(base='ℂ'), 'scope base')
rejects(c, lambda x: x['steps'].insert(3, dict(deepcopy(at(x, 'restrict')), id='again')), 'a second time')
rejects(c, lambda x: at(x, 'identify').update(id='restrict'), 'names two steps')
rejects(c, lambda x: at(x, 'classify').update(witness=['CLM-0075']), 'about intmodel')
rejects(c, lambda x: at(x, 'identify').pop('notion'), 'notion of sameness')
rejects(c, lambda x: at(x, 'identify').update(notion='SN11'), 'notion of sameness SN11')
rejects(c, lambda x: at(x, 'identify').pop('world'), 'names no world')
rejects(c, lambda x: at(x, 'identify').update(witness=['CLM-0317']), 'CLM-0317 outside its scope')
rejects(c, lambda x: at(x, 'identify')['roles'].update(to='E01'), 'compares E01 with itself')
rejects(c, lambda x: at(x, 'identify')['roles'].update({'from': 'P', 'to': 'E01'}), 'does not run from E01 to P')
rejects(c, lambda x: at(x, 'square')['roles'].update(pullback='E01'), 'is not the pullback')
rejects(c, lambda x: at(x, 'square')['roles'].update(family='P'), 'f does not classify P')
rejects(c, lambda x: at(x, 'square').update(level='equality'), 'level of equality equality')
rejects(c, lambda x: at(x, 'square').pop('level'), 'level of equality')
rejects(c, lambda x: x['terms']['f'].update(base='ℂ'), 'classify mixes bases')
rejects(an, lambda x: x['terms']['ℚ→ℂ'].update(target='ℝ'), 'extend base change')
rejects(an, lambda x: x['terms']['E_ℂ'].update(base='ℚ'), 'extend base change')
rejects(an, lambda x: (x['terms']['ℚ→ℂ'].update(target='ℝ'), x['terms']['E_ℂ'].update(base='ℝ'), x['terms']['E02'].update(base='ℝ')), 'analytify leads from')
rejects(an, lambda x: at(x, 'analytify')['roles'].update(input=['E_ℂ']), 'analytify input shape')
rejects(fl, lambda x: at(x, 'project')['roles'].update(projection=['A10', 'A99']), 'unbound A99')
rejects(an, lambda x: x['terms']['E02'].update(kind='curve'), 'analytify output')
rejects(im, lambda x: x['terms']['E03'].update(base='𝔽₅'), 'choose leads from')
rejects(im, lambda x: at(x, 'identify').update(notion='SN99'), 'notion of sameness SN99')
rejects(im, lambda x: (x['terms'].update(E03x={'kind': 'integral-model', 'base': 'ℤ'}), at(x, 'choose').update(out='E03x')), 'choose builds E03x')
rejects(im, lambda x: (x['terms'].update(E03x={'supplied': 'another model', 'kind': 'integral-model', 'base': 'ℤ'}), at(x, 'choose')['roles'].update(model='E03x')), 'choose uses E03x')
rejects(ms, lambda x: at(x, 'compare').update(witness=['CLM-0042']), 'rests on CLM-0042')
rejects(ms, lambda x: x['terms']['X'].update(base='ℂ'), 'mixes bases')
rejects(ms, lambda x: at(x, 'compare')['roles'].update(to='B03'), "['B04'] is never used")
rejects(ms, lambda x: x['limits'].pop(0), "leaves out ['CLM-0050']")
rejects(ho, lambda x: at(x, 'transport').update(witness=['CLM-0153']), 'example flat-T7')
rejects(ho, lambda x: at(x, 'transport').update(witness=['CLM-0152']), 'stage compact-parallel')
rejects(ho, lambda x: x['scope'].update(stage='positive'), 'stage parallel')
rejects(ho, lambda x: x['scope'].pop('stage'), 'stage positive')
rejects(fl, lambda x: (x['scope'].update(prime=7), x['terms']['Frob₃'].update(prime=7)), 'outside its scope, prime 3')
rejects(fl, lambda x: x['scope'].update(prime=7), 'Frob₃ has prime 3')
rejects(fl, lambda x: (x['scope'].update(prime=2), x['terms']['Frob₃'].update(prime=2)), 'primeClass odd')
rejects(fl, lambda x: (x['scope'].pop('prime'), x['terms']['Frob₃'].pop('prime')), 'primeClass odd')
rejects(fl, lambda x: x['scope'].update(frobenius='geometric'), 'Frob₃ has frobenius arithmetic')
rejects(fl, lambda x: x['scope'].update(coefficients='ℚ₇'), 'has coefficients ℚ₅')
rejects(fl, lambda x: x['terms']['M05'].pop('coefficients'), 'realize coefficients')
rejects(fl, lambda x: x['terms']['A10'].update(base='ℤ'), 'glue base ℤ')
rejects(fl, lambda x: at(x, 'realize').update(witness=['CLM-0078']), 'does not run through this step')
rejects(fl, lambda x: at(x, 'realize').update(witness=['CLM-0123']), 'a stop without a record')
# a prerequisite, two applications on one relation, a name written twice, an ET05 step
for w, a, i in (('CLM-0114', fl, 'glue'), ('CLM-0150', ho, 'transport'), ('CLM-0054', c, 'classify')):
    keep = claims[w]
    claims[w] = dict(keep, editStatus='blocked')
    rejects(a, lambda x: None, f'{i} rests on {w}')
    claims[w] = keep
try:
    json.loads(raw.replace('"classifier": "E04"', '"classifier": "E04", "classifier": "E04"', 1), object_pairs_hook=once)
    check(False, 'a name written twice passed')
except ValueError as error:
    check('classifier is written twice' in str(error), str(error))
    broken += 1
signatures['ET05.compactifies'] = signatures['ET08.reduces-structure']
rejects(ho, lambda x: at(x, 'reduce').update(type='ET05.compactifies'), 'reduce names no family')
five = deepcopy(ho)
at(five, 'reduce').update(type='ET05.compactifies', family='a named family')
validate(five)
del signatures['ET05.compactifies']
second = deepcopy(fl)
second.update(id='flowglue/again')
validate(second)
print(f"R05 contract: {len(apps)} applications, {sum(len(x['steps']) for x in apps.values())} steps, {len(signatures)} signatures, {broken} broken copies rejected")
print('For the reviewer:', *printed, sep='\n  ')
