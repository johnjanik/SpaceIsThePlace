"""C12 · mathematical support cannot be inferred from physical line style."""
from chart_packet import packet, check

d, e, c = packet('12', 'physical', 'sdual kwa kwb')


def theorem_path(path):
    return bool(path) and all(
        row['id'] in edge['support']['refs'] and row['mathStatus'] == 'established'
        and row['editStatus'] != 'blocked' and row['domain'].get('regime') != 'physical'
        for edge, row in path)


check(e['sdual']['dashed'] and e['sdual']['both'] and
      c['a']['domain']['pair'] == 'SU2/SO3+' and c['a']['domain']['lacing'] == 1, '0307 S frame')
for k, label, source, group, psi, model, target in [
        ('kwa','b','el','SU2','0','A','SL₂, ω_K'),
        ('kwb','c','mag','SO3+','infinity','B','PGL₂, J')]:
    edge, row = e[k], c[label]
    check((edge['from'], edge['to']) == (source, 'hitchin') and not edge['dashed']
          and not edge.get('both') and target in edge['card']['body'], k+' directions')
    check(row['domain'] == dict(regime='physical', twist='GL', genus='>=2',
                                group=group, psi=psi, model=model, target=target), k+' target')
    promoted = dict(row, mathStatus='established', editStatus='reviewer-ready')
    check(not theorem_path([(edge, row)]) and not theorem_path([(edge, promoted)]),
          k+' solid physical segment')
    # Control exercises the gate in isolation, never published as evidence.
    check(theorem_path([(edge, dict(promoted, domain={'regime':'mathematical'}))]), 'gate control')
check(all(x['mathStatus'] == 'conjectural' and x['editStatus'] == 'blocked'
          and x['domain']['regime'] == 'physical' and x['reason'] for x in c.values()), 'blocks')
check(not d['identities'] and not any(w['ops'] for w in d['worlds'].values()), 'physical inventory')
print('C12: dual frames, distinct Hitchin targets and theorem-path exclusions')
