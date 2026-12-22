"""Compare the Gaussian sign line with the conductor-four Dirichlet series."""
from chart_packet import packet, check

chart, e, c = packet('02', 'abelian', 'motL trace')
check(all(e[k]['scope'] for k in ('motL', 'trace')), 'scope markers')
check(c['a']['domain']['completion'] == 'finite' and c['b']['domain']['completion']
      == 'odd-conductor-four' and 'Γ((s+1)/2)' in c['b']['value'], 'completion')
check(c['c']['domain']['places'] == 'finite-S' and c['d']['predicate'] == 'positivity-scope'
      and 'neither global positivity' in e['trace']['card']['body'], 'trace boundary')
# Expand the product. Count the roots of x²+1 independently of the mod-four rule.
limit = 96
a = [0]*limit
a[1] = 1
for p in range(3, limit, 2):
    if any(p % d == 0 for d in range(2, p)):
        continue
    sign = sum((x*x+1) % p == 0 for x in range(p))-1
    for n in range(p, limit, p):
        a[n] += sign*a[n//p]
check(a == [0 if n%2 == 0 else (-1)**(n//2) for n in range(limit)], 'Artin coefficients')
check(a[2] == 0 and a[3] == -1 and a[5] == 1, 'bad factor and split/inert pair')
check(sum(a[n]*1j**n for n in range(4)) == 2j, 'odd Gauss sum')
print('C02: finite coefficients through 95, odd completion and semilocal scope')
