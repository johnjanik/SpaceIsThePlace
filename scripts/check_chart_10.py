"""C10 · test theorem scope, including positions of marked points."""
from chart_packet import packet, check

d, e, c = packet('10', 'analytic', 'efk')
scope = dict(group='PGL2', field='C', curve='P1', marks=4, normalization='EFK-modified')


def applies(row, marks, x):
    return (row['domain'] == scope and row['mathStatus'] == 'established'
            and row['editStatus'] != 'blocked' and len(marks) == len(set(marks)) == 4
            and {0, 1, 'infinity'} <= set(marks) and x not in marks)


a, b, broad = c['a'], c['b'], c['c']
marks = [0, 2, 1, 'infinity']
check(applies(a, marks, 3) and not applies(broad, marks, 3), '0310 vs 0312')
for key, value in dict(group='GL3', field='R', curve='elliptic', normalization='raw').items():
    check(not applies(dict(a, domain={**scope, key:value}), marks, 3), key)
for bad in (marks[:-1], marks+[4], [0, 1, 1, 'infinity']):
    check(not applies(a, bad, 3), 'mark change')
check(not applies(a, marks, 2), 'marked modification')
check(b['dependsOn'] == [a['id']] and b['domain'] == dict(scope, dual='SL2')
      and b['mathStatus'] == 'established' and broad['editStatus'] == 'blocked', '0311 scope')
edge = e['efk']
check(edge['dashed'] and edge['both'] and edge['scope'] and
      (edge['from'], edge['to']) == ('hilb','realopers') and
      'four distinct' in edge['card']['body'] and 'Lamé' in d['worlds']['realopers']['card']['body']
      and 'half-densities' in d['worlds']['hilb']['card']['body'], 'visible boundary')
print('C10: complex four-point case and broader program separated')
