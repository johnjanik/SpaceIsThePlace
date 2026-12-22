"""C03 · conditional converse and modular instances."""
from chart_packet import packet, check

d, e, c = packet('03', 'global', 'converse shimura congruences')


def applies(row, card):
    return (row['domain'] == dict(weight='k>=2', twists='all-primitive-coprime', base='Q')
            and all(s in row['hypotheses'] for s in ('Hecke', 'growth', 'every primitive twist',
                                                      'functional equation', 'finite order'))
            and 'all primitive twists' in card and 'weight ≥ 2' in card)


body = e['converse']['card']['body']
check(applies(c['a'], body) and not applies(c['a'], body.replace('all primitive twists', 'none'))
      and not applies(dict(c['a'], hypotheses='untwisted'), body), '0302 twists')
check(e['converse']['from'] == 'lfun' and e['converse']['to'] == 'auto'
      and not e['converse'].get('both') and e['converse']['scope'], 'converse direction')
check(e['shimura']['dashed'] and e['congruences']['dashed'] and
      c['c']['dependsOn'] == [c['b']['id']] and c['c']['domain']['frobenius'] == 'geometric',
      'newform boundary')
# Illustrative local polynomials only. Reduction forgets integral coefficients.
def poly(a):
    return (1, -a, 7**2)


check(poly(2) != poly(-3) and all((x-y) % 5 == 0 for x, y in zip(poly(2), poly(-3))), 'reduction')
w = d['worlds']
check([op['label'] for v in w.values() for op in v['ops']] ==
      ['functoriality', 'convolution', 'Schur functors'], 'operations')
check([len(w[k]['interior']['cols']) for k in ('mot', 'gal')] == [3, 4], 'columns')
check(set(d['identities']) == {'m04','h1e'} and d['identities']['h1e']['dots']['dyn'] is None
      and all(x.get('support') for x in e.values()) and len(e) == 9, 'global coverage')
print('C03: twisted converse, modular scope, nine edges, two identities')
