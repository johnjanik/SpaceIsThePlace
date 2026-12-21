#!/usr/bin/env python3
"""Check both readings of finite-order reciprocity and the M04 path."""
from chart_packet import check, packet

chart, edges, claims = packet('01', 'abelian', 'real reciprocity heckeL flow')
overlay = chart['identities']['m04']
for link in overlay['edges']:
    e = edges[link['over']]
    check(any(c['id'] in e['support']['refs'] and c['domain'].get('identity') == 'm04'
              for c in claims.values()), 'm04/'+link['over'])
    ends = (e['from'], e['to'])
    if e['id'] == 'reciprocity':
        check(e['both'], 'character descent')
        ends = ends[::-1]
    check((link['a'], link['b']) == ends, 'traversal '+link['over'])
check(claims['b']['domain']['direction'] == 'galchar-to-hecke' and
      claims['c']['domain']['direction'] == 'hecke-to-galchar', 'reciprocity directions')
check(claims['h']['domain']['primeClass'] == 'odd' and
      claims['i']['domain']['prime'] == 2, 'transport domain')
# A normalized uniformizer at p has unit coordinate p^-1 away from p.
def exponent(p, modulus):
    return pow(pow(p, -1, modulus), -1, modulus)


sign = {1: 1, 3: -1}
check([sign[exponent(p, 4)] for p in (3, 5)] == [-1, 1], 'quadratic returns')
check(sum(sign.values()) == 0, 'inertia average at 2')
chi = {pow(2, j, 5): 1j**j for j in range(4)}
check((chi[exponent(2, 5)], chi[pow(2, -1, 5)]) == (1j, -1j), 'arithmetic versus geometric')
print('C01: four M04 links, both character directions, ramification and orientation')
