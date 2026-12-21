#!/usr/bin/env python3
"""Keep the two function-field bridges distinct even on the same endpoints."""
from chart_packet import check, packet

chart, edges, c = packet('04', 'funcfield', 'gln excursion shtukacoh')
check(edges['gln']['both'] and not edges['excursion'].get('both'), 'excursion inverse')
for key, direction in [('a', 'auto-to-gal'), ('b', 'gal-to-auto')]:
    check(c[key]['domain'] == dict(group='GLn', direction=direction) and
          'irreducible' in c[key]['hypotheses'] and 'finite-order determinant' in c[key]['hypotheses'],
          c[key]['id']+' excludes 1 ⊕ 1 even though its determinant is trivial')
check(c['f']['predicate'] == 'inverse-scope' and 'no inverse' in c['f']['value'] and
      c['f']['domain']['direction'] == 'gal-to-auto', 'excursion scope')
check(c['d']['domain'] == dict(group='split-reductive', direction='auto-to-gal') and
      c['g']['id'] in c['d']['dependsOn'] and c['d']['id'] in c['e']['dependsOn'],
      'cohomology → excursion → Satake')
check(c['c']['domain']['frobenius'] == c['e']['domain']['frobenius'] == 'geometric',
      'Frobenius normalization')
# Constant-field rank-one character sending arithmetic Frobenius to i.
# At a place of degree d, geometric Frobenius gives i^(-d).
for d, expected in [(1,-1j), (2,-1), (3,1j), (4,1)]:
    alpha = (1j)**(-d)
    check(alpha == expected and 1-alpha*0.25 == 1-expected/4, f'degree {d}')
print('C04: GLn classes, one-way excursion parameters, cohomology and geometric clock')
