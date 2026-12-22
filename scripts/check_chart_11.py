"""C11: two disjoint mathematical comparisons. Scalars cannot witness equivalences."""
from fractions import Fraction as F
from chart_packet import check, packet

chart, edges, c = packet('11', 'quantum', 'qgl walg')
global_pair = ('tk', 'tdual')
vertex_pair = ('principal', 'principalDual')
q, w = edges['qgl'], edges['walg']


def ends(edge):
    return edge['from'], edge['to']


def licensed(edge, claim, pair):
    # Potential mathematical scope only. Review acceptance is a separate gate.
    return (claim['id'] in edge['support']['refs'] and
            claim['mathStatus'] == 'established' and
            claim['predicate'] == 'vertex-algebra-isomorphism' and
            claim['domain']['endpoints'] == 'principal-W' and
            ends(edge) == pair == vertex_pair)


check(ends(q) == global_pair and ends(w) == vertex_pair, 'two endpoint pairs')
check(all(chart['worlds'][x]['tag'] == 'vertex algebra' for x in vertex_pair)
      and all(chart['worlds'][x]['tag'] == 'twisted D-modules' for x in global_pair), 'endpoint kinds')
check(q['dashed'] and q['both'] and not w['dashed'] and w['scope'], 'scope markers')
check(c['b']['editStatus'] == 'blocked' and c['b']['mathStatus'] == 'conjectural'
      and c['b']['dependsOn'] == [c['a']['id']], 'global block')
check(licensed(w, c['c'], vertex_pair), 'W theorem scope')
wrong = dict(w, **{'from': 'tk', 'to': 'tdual'})
check(not any(licensed(edge, claim, global_pair) for edge in (q, w, wrong)
              for claim in c.values()), 'no global theorem')
check(c['a']['value'] == '−1/c' and 'u and 1/(m u)' in c['c']['value']
      and '−1/c' in q['card']['body'] and 'u and 1/(m u)' in w['card']['body']
      and 'u = k + h∨' in chart['worlds']['principal']['card']['body']
      and c['c']['domain']['level'] == 'shifted', 'recorded conventions')


def inverse(pair, m):
    # Exact arithmetic in Q(sqrt(2)).
    a, b = pair
    norm = m*(a*a-2*b*b)
    return F(a, norm), F(-b, norm)


u = (0, 1)
for m in (1, 2, 3):
    dual = inverse(u, m)
    check(dual == (0, F(1, 2*m)) and inverse(dual, m) == u, 'lacing')
    check(tuple(-x for x in dual) != dual, 'wrong W sign')
    check(inverse((-2, 1), m) != dual, 'omitted critical shift')
check(inverse(u, 2) != inverse(u, 1), 'double bond')
try:
    inverse((0, 0), 1)
except ZeroDivisionError:
    pass
else:
    check(False, 'critical point')
print('C11: shifted dual levels, disjoint endpoints and global block')
