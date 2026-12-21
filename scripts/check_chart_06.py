#!/usr/bin/env python3
"""Local factors in geometric normalization, including two independent choices."""
from fractions import Fraction as F
from chart_packet import check, packet

chart, edges, c = packet('06', 'localarith', 'llc wdeps smeps')
check(edges['llc']['both'] and all(c[k]['domain']['frobenius'] == 'geometric' for k in 'abcdfg'),
      'geometric GLn normalization')
check('ker N' in c['c']['value'] and 'monodromy' in c['a']['hypotheses'], 'Weil–Deligne input')
# For an unramified line over Q_3, the Tate coefficients from valuation shells
# must give the reciprocal of the Frobenius determinant as formal series.
for alpha in (-1, 1j):
    shells = [alpha**n for n in range(9)]
    check(shells[0] == 1 and all(v-alpha*u == 0 for u,v in zip(shells,shells[1:])),
          'Tate versus determinant')
check(1/1j == -1j, 'reversing reciprocity changes the order-four test')
for key, scale, sign in [('h',1,'+1'),('i',3,'−1')]:
    claim = c[key]
    domain = claim['domain']
    check((domain['prime'],domain['psiScale'],domain['uniformizerValue'],claim['value']) ==
          (3,scale,'-1',sign), claim['id']+' additive character')
# N(e2)=e1 removes the second eigenvalue 1 from the determinant on ker N.
qinv, t = F(1,3), F(1,2)
check((1-qinv*t)*(1-t) == F(5,12) and 1-qinv*t == F(5,6), 'monodromy loss')
print('C06: class bijection, local factors, conductor scaling, nonzero monodromy')
