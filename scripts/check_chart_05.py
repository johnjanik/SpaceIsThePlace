"""C05 local variable, cohomological signs and weight boundary."""
from chart_packet import check, packet

_, edges, c = packet('05', 'funcfield', 'grothL stdL')
check(all(x['domain']['frobenius'] == 'geometric' for x in c.values()), 'orientation')
check(c['c']['dependsOn'] == ['CLM-0262'] and 'T^deg(v)' in c['c']['value'], 'local variable')
check('weight zero' in c['b']['value'] and 'Purity needs' in edges['grothL']['card']['body'],
      'no purity from rationality')
check(all((x*x+1)%3 for x in range(3)), 'degree two')
# Euler product on the affine line via closed point counts, compared to
# the 3^n monic degree-n polynomials over F_3.
for alpha in (-1, 1j):
    counts = {}
    a = [1]+[0]*8
    for d in range(1, len(a)):
        counts[d] = (3**d-sum(k*m for k,m in counts.items() if d%k == 0))//d
        for _ in range(counts[d]):
            for n in range(d, len(a)):
                a[n] += alpha**d*a[n-d]
    check(a == [(3*alpha)**n for n in range(len(a))], 'closed point expansion')
    if alpha == 1j:
        check(a[1] != 3/alpha, 'inverse orientation')
# Removing zero multiplies by 1-T. Compare the logarithmic derivative.
for n in range(1, 9):
    check(3**n-1 == sum(d*m for d,m in counts.items() if n%d == 0)-1, 'Gm traces')
print('C05: incomplete product, degree two, inverse orientation, weight counterexample')
