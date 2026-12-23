"""Conductors and newforms of the worked curves, from exact integer arithmetic. No point count is used.

conductor(a) runs Tate's algorithm on y² = x³ + ax. newform(parts, N) expands an eta quotient and
shows that it is the only newform of weight 2, level N and trivial character. scripts/check_pilot_05.py
compares both with the point counts. packages/atlas-core/src/newform.ts gets the coefficients another way.
"""
from fractions import Fraction
from math import gcd, isqrt, prod

SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def need(ok, why):
    if not ok:
        raise ValueError(why)


def primes(n):
    return [p for p in range(2, n + 1) if n % p == 0 and all(p % d for d in range(2, p))]


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


# ---------------- conductor: Tate's algorithm, as far as additive types II, III, IV and I*ₙ ----------------

def valuation(n, p):
    v = 0
    while n % p == 0:
        n, v = n // p, v + 1
    return v


def shift(c, r=0, s=0, t=0):
    """The equation in x = x' + r, y = y' + sx' + t."""
    a1, a2, a3, a4, a6 = c
    return (a1 + 2*s, a2 - s*a1 + 3*r - s*s, a3 + r*a1 + 2*t, a4 - s*a3 + 2*r*a2 - (t + r*s)*a1 + 3*r*r - 2*s*t,
            a6 + r*a4 + r*r*a2 + r**3 - t*a3 - t*t - r*t*a1)


def exponent(c, p):
    """(Kodaira type, conductor exponent) of an integral equation at p."""
    def b(c):
        a1, a2, a3, a4, a6 = c
        return a1*a1 + 4*a2, 2*a4 + a1*a3, a3*a3 + 4*a6, a1*a1*a6 + 4*a2*a6 - a1*a3*a4 + a2*a3*a3 - a4*a4
    b2, b4, b6, b8 = b(c)
    disc = -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6
    need(disc, "singular equation")
    n = valuation(disc, p)
    if n == 0:
        return "I0", 0
    moved = [e for r in range(p) for t in range(p) for e in [shift(c, r, 0, t)] if all(e[i] % p == 0 for i in (2, 3, 4))]
    need(moved, "no singular point found")
    c = moved[0]
    b2, _, b6, b8 = b(c)
    if b2 % p:
        return f"I{n}", 1
    if c[4] % p**2:
        return "II", n
    if b8 % p**3:
        return "III", n - 1
    if b6 % p**3:
        return "IV", n - 2
    c = next(e for s in range(p) for t in range(0, p*p, p) for e in [shift(c, 0, s, t)]
             if all(e[i] % p**k == 0 for i, k in enumerate((1, 1, 2, 2, 3))))
    cubic = lambda x: (x**3 + c[1]//p*x*x + c[3]//p**2*x + c[4]//p**3) % p
    slope = lambda x: (3*x*x + 2*(c[1]//p)*x + c[3]//p**2) % p
    double = [x for x in range(p) if cubic(x) == slope(x) == 0]
    if not double:
        return "I0*", n - 4
    c = shift(c, p*double[0])
    need(c[1] % p**2, "a triple root: types IV*, III*, II* and nonminimal equations are not covered")
    # Iₙ*: two quadratics in turn, until one has distinct roots over a closure.
    m, u, v = 1, 2, 2
    while True:
        x, y = c[2]//p**u, -c[4]//p**(2*u)
        if (x*x - 4*y) % p:
            return f"I{m}*", n - 4 - m
        c, m, u = shift(c, 0, 0, p**u * next(k for k in range(p) if (k*k + x*k + y) % p == 0)), m + 1, u + 1
        w, x, y = c[1]//p, c[3]//p**(v + 1), c[4]//p**(2*v + 1)
        if (x*x - 4*w*y) % p:
            return f"I{m}*", n - 4 - m
        c, m, v = shift(c, p**v * next(k for k in range(p) if (w*k*k + x*k + y) % p == 0)), m + 1, v + 1


def conductor(a):
    """Conductor of y² = x³ + ax, with the Kodaira type at each bad prime."""
    bad = {p: exponent((0, 0, 0, a, 0), p) for p in primes(abs(64 * a**3))}
    return prod(p**f for p, (_, f) in bad.items()), {p: t for p, (t, _) in bad.items()}


# ---------------- weight 2, trivial character ----------------

def index(n):
    return int(n * prod(Fraction(p + 1, p) for p in primes(n)))


def dimension(n):
    """dim S₂(Γ₀(n)), the genus of X₀(n)."""
    two = 0 if n % 4 == 0 else prod(1 + (0 if p == 2 else 1 if p % 4 == 1 else -1) for p in primes(n))
    three = 0 if n % 9 == 0 else prod(1 + (0 if p == 3 else 1 if p % 3 == 1 else -1) for p in primes(n))
    cusps = sum(sum(gcd(k, gcd(d, n // d)) == 1 for k in range(1, gcd(d, n // d) + 1)) for d in divisors(n))
    genus = 1 + Fraction(index(n), 12) - Fraction(two, 4) - Fraction(three, 3) - Fraction(cusps, 2)
    need(genus.denominator == 1, f"genus of X₀({n})")
    return int(genus)


def new_dimension(n):
    return dimension(n) - sum(new_dimension(m) * len(divisors(n // m)) for m in divisors(n) if m < n)


def eta_quotient(parts, terms):
    """a₁ … a_terms of the product of η(dz)^r over parts {d: r}, after checking that it starts with q."""
    need(sum(d*r for d, r in parts.items()) == 24, "the expansion does not start with q¹")
    out = [1] + [0] * (terms - 1)
    for d, r in parts.items():
        for _ in range(abs(r)):
            for n in range(d, terms, d):
                if r > 0:
                    for i in range(terms - 1, n - 1, -1):
                        out[i] -= out[i - n]
                else:
                    for i in range(n, terms):
                        out[i] += out[i - n]
    return [0] + out  # out[n] is the coefficient of qⁿ


def cusp_form(parts, n):
    """The criterion of Gordon, Hughes and Newman with Ligozat's orders at the cusps."""
    square = prod(Fraction(d)**r for d, r in parts.items())
    return (sum(parts.values()) == 4 and all(n % d == 0 for d in parts)
            and sum(d*r for d, r in parts.items()) % 24 == 0 and sum(n//d*r for d, r in parts.items()) % 24 == 0
            and isqrt(square.numerator)**2 == square.numerator and isqrt(square.denominator)**2 == square.denominator
            and all(sum(Fraction(gcd(c, d)**2 * r, d) for d, r in parts.items()) > 0 for c in divisors(n)))


def newform(parts, n, terms, older=None):
    """Coefficients of the only newform of level n, given as an eta quotient. older is the newform one level down."""
    need(cusp_form(parts, n), f"not a cusp form of weight 2 and level {n}")
    need(new_dimension(n) == 1, f"level {n} does not have exactly one newform")
    sturm = index(n) // 6
    a = eta_quotient(parts, max(terms, 5 * sturm))
    old = dimension(n) - 1
    if old:
        # All old forms come from the one newform below, so T₅ acts on them by its a₅. Another eigenvalue means a new form.
        m, b = older
        need(old == new_dimension(m) * len(divisors(n // m)), f"old forms of level {n} do not all come from level {m}")
        hecke = [a[5*i] + (5*a[i//5] if i % 5 == 0 else 0) for i in range(1, sturm + 1)]
        need(hecke == [a[5]*x for x in a[1:sturm + 1]], "not an eigenform of T₅")
        need(a[5] != b[5], "T₅ does not tell this form from the old ones")
    return a[:terms + 1]


def eta_text(parts):
    part = lambda d, r: f"η({d}z)" + ("" if r == 1 else str(r).translate(SUP))
    top, low = ["".join(part(d, abs(r)) for d, r in sorted(parts.items()) if (r > 0) == up) for up in (True, False)]
    return top + (f"/({low})" if low else "")


def series(a):
    out = "q"
    for n, c in list(enumerate(a))[2:]:
        if c:
            out += (" − " if c < 0 else " + ") + ("" if abs(c) == 1 else str(abs(c))) + "q" + str(n).translate(SUP)
    return out + " + …"
