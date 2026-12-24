#!/usr/bin/env python3
"""Critical centers, oper reductions and the boundary of spherical transport."""
import json
from fractions import Fraction
from chart_packet import check, data, packet

chart, edges, c = packet('08', 'localgeom', 'ffcenter locprog')
center, program = edges['ffcenter'], edges['locprog']
check(center['scope'] and not center['dashed'] and not center.get('both'), 'scoped center')
check(program['both'] and program['dashed'] and 'conjectural' in program['card']['status'],
      'general transport must remain dashed')
for edge, keys in [(center, 'abcd'), (program, 'efg')]:
    check(set(edge['support']['refs']) == {c[k]['id'] for k in keys}, edge['id'])
for key in 'abcdefg':
    claim = c[key]
    expected = ('conjectural', 'blocked') if key == 'g' else ('established', 'reviewer-ready')
    check((claim['mathStatus'], claim['editStatus']) == expected, claim['id']+' status')
    domain = claim['domain']
    if key != 'e':
        check(domain['shiftedLevel'] == 0, claim['id']+' critical shift')
    if key != 'a':
        check(domain['base'] == ('formal-disc' if key == 'c' else 'punctured-disc'),
              claim['id']+' disc')
for key, algebra, disc in [('b', 'completed-enveloping', '(D×)'), ('c', 'vacuum-vertex', '(D)')]:
    check(c[key]['domain']['algebra'] == algebra and c[key]['value'].endswith(disc), algebra)
check(c['d']['dependsOn'] == [c['b']['id']], 'evaluation uses completed center')
check(c['f']['domain']['subgroup'] == 'positive-loops' and '^unr' in c['f']['value']
      and c['g']['domain']['subgroup'] == 'unrestricted', 'spherical versus unrestricted')

rows = {r['key']: r for r in map(json.loads, (data/'review/crosswalk.jsonl').read_text().splitlines())}
for key, anchor, definition in [
    ('X09-003#critical-modules', 'centers', '08_QUANTUM.md#ph13'),
    ('X06-024#formal-opers', 'collision', '10_GEOMETRIC.md#sc13'),
]:
    row = rows[key]
    check(row['resolution'] == 'resolved' and {(m['rel'], m['to']) for m in row['maps']} == {
        ('qualifies', 'docs/review/charts/chart-08.md#'+anchor),
        ('defines', 'docs/CLASSIFIERS_'+definition),
    }, key+' formal complex input, no LI05 substitution')

# sl2 has dual Coxeter number two. An unshifted zero is noncritical.
u = c['a']['domain']['shiftedLevel']
check(c['a']['domain']['normalization'] == 'long-root-square-two' and
      [k for k in (-2, 0) if k+2 == u] == [-2], 'sl2 critical level')


def dual_w(shift, lacing):
    return Fraction(1, lacing * shift)


for m in (1, 2, 3):
    try:
        dual_w(u, m)
    except ZeroDivisionError:
        pass
    else:
        check(False, 'no reciprocal at critical level')
    v = dual_w(2, m)
    check(v == Fraction(1, 2*m) and dual_w(v, m) == 2, 'dual lacing')
check(dual_w(2, 1) != Fraction(-1, 2), 'opposite global form')

# y'' = coefficient/t² y. Two Laurent bases with constant nonzero Wronskians
# trivialize the underlying connections despite distinct oper potentials.
for coefficient, a, b, wronskian in [(0, 0, 1, 1), (2, -1, 2, 3)]:
    check(a*(a-1) == b*(b-1) == coefficient, 'solution exponents')
    check(a+b-1 == 0 and b-a == wronskian != 0, 'invertible fundamental matrix')
check(c['e']['value'] == 'false' and c['e']['domain']['group'] == 'PGL2'
      and c['e']['domain']['forget'] == 'Borel-reduction', 'oper collision')
print('C08: critical shift, dual levels, two centers, oper collision and spherical boundary')
