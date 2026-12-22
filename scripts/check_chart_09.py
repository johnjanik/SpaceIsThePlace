"""C09 · spectral support and Hecke fiber."""
from chart_packet import check, packet

d, e, c = packet('09', 'globalgeom', 'gle eigen')
scope = dict(base='C', theory='de-Rham', ramification='unramified', support='nilpotent', twist='half')


def applies(a, b):
    return (a['domain'] == scope and b['domain'] == dict(scope, parameter='irreducible')
            and b['dependsOn'] == [a['id']] and a['mathStatus'] == b['mathStatus'] == 'established')


check(applies(c['a'], c['b']), '0305–06 dependency')
for k, v in dict(base='Fq', theory='Betti', ramification='tame', support='all', twist='none').items():
    check(not applies(dict(c['a'], domain={**scope, k: v}), c['b']), k)
check(not applies(c['a'], dict(c['b'], domain=dict(scope, parameter='reducible'))), 'reducible')
check(e['gle']['both'] and not e['eigen'].get('both') and
      [(e[k]['from'], e[k]['to']) for k in ('gle','eigen')] ==
      [('dmod','locsys'), ('locsys','dmod')], 'direction')
w = d['worlds']
check('nilpotent singular support' in w['locsys']['card']['body'] and
      'Half-twisted' in w['dmod']['card']['body'] and
      'irreducible' in e['eigen']['card']['body'] and
      w['dmod']['ops'][0]['label'] == 'Hecke functors' and not d['identities'], 'visible scope')
print('C09: de Rham scope, singular support and irreducible Hecke fiber')
