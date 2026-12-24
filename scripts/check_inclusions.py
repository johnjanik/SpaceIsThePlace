#!/usr/bin/env python3
"""Exact checks behind the inclusion diagram around E01 (VI01). No data writes.

The worked curve E: y² = x³ − x, its four rational points, its translations and
automorphisms, the curve D without real points, and the map between them over
ℚ(i). Everything runs in exact arithmetic."""
from fractions import Fraction as Q
from itertools import permutations, product

O = "O"                                         # the point at infinity
POINTS = [O, (Q(0), Q(0)), (Q(1), Q(0)), (Q(-1), Q(0))]


def check(ok, name):
    if not ok:
        raise SystemExit("FAIL: " + name)


def add(P, R, a=-1, inv=lambda q: 1 / q, norm=lambda q: q):
    """The group law on y² = x³ + ax + b. The number b does not enter."""
    if P == O:
        return R
    if R == O:
        return P
    (x, y), (u, v) = P, R
    if x == u and norm(y + v) == 0:
        return O
    s = norm((3 * x * x + a) * inv(2 * y)) if P == R else norm((v - y) * inv(norm(u - x)))
    w = norm(s * s - x - u)
    return w, norm(s * (x - w) - y)


# The one translation that the page draws, as it is written there.
FORMULA = {"(0, 0)": "(x, y) ↦ (−1/x, y/x²)"}


def translate(T, P, inv=lambda q: 1 / q, norm=lambda q: q):
    """The formulas of the page, away from the points where a denominator vanishes."""
    (x, y), t = P, T[0]
    if t == 0:
        return norm(-inv(x)), norm(y * inv(x * x))
    if t == 1:
        return norm((x + 1) * inv(x - 1)), norm(-2 * y * inv((x - 1) ** 2))
    return norm((1 - x) * inv(1 + x)), norm(-2 * y * inv((x + 1) ** 2))


def permutation(T):
    """Where translation by T sends O, (0,0), (1,0), (−1,0), as positions in that list."""
    return [POINTS.index(add(P, T)) for P in POINTS]


def label(P):
    return P if P == O else f"({P[0]}, {P[1]})".replace("-", "−")


def automorphisms():
    """How many automorphisms over ℚ keep the origin, and how many the curve has.
    They are x ↦ u²x, y ↦ u³y with u⁴ = 1, followed by a translation by a rational point."""
    units = (Q(1), Q(-1))
    check(all(u ** 4 == 1 for u in units) and not any(Q(a, b) ** 4 == 1 for a in range(2, 9) for b in range(1, a)), "u⁴ = 1 has the solutions ±1")
    return len(units), len({(tuple(permutation(T)), u) for T in POINTS for u in units})


def worked_curve():
    f = lambda x: x ** 3 - x
    check(all(P == O or P[1] ** 2 == f(P[0]) for P in POINTS), "the four points lie on E")
    check(all(add(P, P) == O for P in POINTS), "every one of the four points has order at most two")
    check([permutation(T) for T in POINTS] == [[0, 1, 2, 3], [1, 0, 3, 2], [2, 3, 0, 1], [3, 2, 1, 0]], "the translations permute the points")
    # The formulas of the page are the group law. The line through (x, y) and (e, 0) has slope s = y/(x − e), so s² = f(x)/(x − e)².
    # After multiplying with (x − e)⁴ both sides are polynomials in x of degree at most 7, so eight places decide.
    for e in (Q(0), Q(1), Q(-1)):
        for x in map(Q, (2, 3, 4, 5, 6, 7, 8, 9)):
            X, ratio = translate((e, 0), (x, Q(1)))                 # y enters linearly, so y = 1 gives the factor
            check(X == f(x) / (x - e) ** 2 - x - e and ratio == -(X - e) / (x - e), f"translation by ({e}, 0) is the group law")
            check(f(x) * ratio ** 2 == f(X), f"translation by ({e}, 0) stays on E")
    for T in POINTS[1:]:
        if label(T) in FORMULA:
            right = FORMULA[label(T)].split(" ↦ ")[1].replace("−", "-").replace("²", "**2")
            check(all(eval(right, {"x": x, "y": Q(3)}) == translate(T, (x, Q(3))) for x in map(Q, (2, 3, 5, 7))), f"the written formula for the translation by {label(T)}")
    # The same at every point modulo several primes, with a separate addition.
    for p in (13, 17, 29):
        inv, norm = (lambda q: pow(int(q) % p, -1, p)), (lambda q: int(q) % p)
        E = [(x, y) for x in range(p) for y in range(p) if (y * y - x ** 3 + x) % p == 0]
        for t in (0, 1, -1):
            for P in E:
                if P[0] != t % p:
                    check(translate((t, 0), P, inv, norm) == add(P, (t % p, 0), -1, inv, norm), f"translation by ({t}, 0) modulo {p}")
    check(automorphisms() == (2, 8), "2 automorphisms keep the origin, 8 keep the curve")
    # Torsion: reduction modulo 3 and 5 is injective on it, and the counts are 4 and 8.
    size = lambda p: 1 + sum((y * y - x ** 3 + x) % p == 0 for x in range(p) for y in range(p))
    check((size(3), size(5)) == (4, 8), "the torsion has at most four points")


def square_class(q):
    """The square-free integer that differs from q by a square."""
    n, d = q.numerator * q.denominator, 2
    while d * d <= abs(n):
        while n % (d * d) == 0:
            n //= d * d
        d += 1
    return n


def descent():
    """Complete two-descent: classes (b, c) in {±1, ±2}² that the numbers x, x − 1, x + 1 of a rational point can have modulo squares."""
    group = list(product((1, -1, 2, -2), repeat=2))
    mul = lambda g, h: (square_class(Q(g[0] * h[0])), square_class(Q(g[1] * h[1])))

    def pair(P):
        if P == O:
            return 1, 1
        three = [P[0], P[0] - 1, P[0] + 1]
        for i, v in enumerate(three):
            if v == 0:                                      # the product of the other two takes its place
                three[i] = three[i - 1] * three[i - 2]
        b, c, bc = map(square_class, three)
        check(bc == square_class(Q(b * c)), "the three classes multiply to 1")
        return b, c

    torsion = [pair(P) for P in POINTS]
    check(torsion == [(1, 1), (-1, -1), (1, 2), (-1, -2)], "the pairs of the four points, as on the page")
    check(all(mul(pair(P), pair(R)) == pair(add(P, R)) for P in POINTS for R in POINTS), "the pairs multiply as the points add")

    def real(b, c):
        # b X² − c Y² = W² and b c Z² − b X² = W² with W ≠ 0 need x = b X² with x − 1 and x + 1 of the right signs.
        return any((x > 0) == (b > 0) and (x > 1) == (c > 0) and (x > -1) == (b * c > 0) for x in (-0.5, 2, -2, 0.5))

    def dyadic(b, c, m=16):
        return any((b * X * X - c * Y * Y - W * W) % m == 0 and (b * X * X - b * c * Z * Z + W * W) % m == 0
                   for X, Y, Z, W in product(range(m), repeat=4) if X % 2 or Y % 2 or Z % 2 or W % 2)

    cosets = []
    for g in group:
        if not any(mul(g, t) in cosets for t in torsion):
            cosets.append(g)
    check(len(cosets) == 4, "four cosets of the pairs of the four points")
    check(sorted(any(real(*mul(g, t)) for t in torsion) for g in cosets) == [False, False, True, True], "two cosets have no real solution")
    check(not any(dyadic(*mul((2, 1), t)) for t in torsion), "the coset of (2, 1) has no solution over ℚ₂")
    alive = [g for g in cosets if real(*g) and dyadic(*g)]
    check(alive == [(1, 1)], "only the pairs of the four points are solvable over ℝ and over ℚ₂, so the rank is 0")


class Gauss:
    """a + bi with rational a, b."""

    def __init__(self, a, b=0):
        self.a, self.b = Q(a), Q(b)

    def __add__(self, o):
        o = o if isinstance(o, Gauss) else Gauss(o)
        return Gauss(self.a + o.a, self.b + o.b)

    def __mul__(self, o):
        o = o if isinstance(o, Gauss) else Gauss(o)
        return Gauss(self.a * o.a - self.b * o.b, self.a * o.b + self.b * o.a)

    __radd__, __rmul__ = __add__, __mul__

    def __sub__(self, o):
        return self + -1 * (o if isinstance(o, Gauss) else Gauss(o))

    def __eq__(self, o):
        return (self - o).zero()

    def bar(self):
        return Gauss(self.a, -self.b)

    def inverse(self):
        n = self.a ** 2 + self.b ** 2
        return Gauss(self.a / n, -self.b / n)

    def zero(self):
        return self.a == self.b == 0


class OnD:
    """Functions p(z) + q(z) w on the affine part w² = −z⁴ − 4 of D, coefficients in ℚ(i)."""

    def __init__(self, terms):
        self.t = {k: c for k, c in terms.items() if not c.zero()}

    def __add__(self, o):
        out = dict(self.t)
        for k, c in o.t.items():
            out[k] = out.get(k, Gauss(0)) + c
        return OnD(out)

    def __mul__(self, o):
        out = {}
        for (m, e), c in self.t.items():
            for (n, f), d in o.t.items():
                parts = [((m + n, e + f), c * d)] if e + f < 2 else [((m + n + 4, 0), c * d * Gauss(-1)), ((m + n, 0), c * d * Gauss(-4))]
                for k, v in parts:
                    out[k] = out.get(k, Gauss(0)) + v
        return OnD(out)

    def bar(self):
        return OnD({k: c.bar() for k, c in self.t.items()})

    def __eq__(self, o):
        return not (self + o * OnD({(0, 0): Gauss(-1)})).t


def determinant(m):
    n, total = len(m), Q(0)
    for p in permutations(range(n)):
        sign = (-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        term = Q(sign)
        for i in range(n):
            term *= m[i][p[i]]
        total += term
    return total


def curve_without_real_points():
    one, z, w = OnD({(0, 0): Gauss(1)}), OnD({(1, 0): Gauss(1)}), OnD({(0, 1): Gauss(1)})
    num = lambda a, b=0: OnD({(0, 0): Gauss(a, b)})
    X = num(Q(-1, 2)) * (z * z + num(0, -1) * w)
    Y = num(0, Q(1, 2)) * z * (z * z + num(0, -1) * w)
    check(Y * Y == X * X * X + num(-1) * X, "the map sends D to E")
    check(X.bar() * X == num(-1) and Y.bar() * X * X == Y, "conjugation on D is conjugation on E and then translation by (0, 0)")
    check(z * X == num(0, 1) * Y and w * X == num(0, -1) * (X * X + one), "the map has an inverse: z = iY/X, w = −i(X + 1/X)")
    check(not (X.bar() == X) and not (X * X == one), "the check can fail")
    # A real zero of w² + u² + 4t² has w = u = t = 0, and then z² = ut gives z = 0.
    check(all(w * w + u * u + 4 * t * t > 0 for w, u, t in product((-1, 0, 1), repeat=3) if (w, u, t) != (0, 0, 0)), "the quadratic form is positive")
    # Two quadrics meet in a smooth curve when the determinant of their pencil has four different zeros. Coordinates t, u, z, w.
    h = Q(1, 2)
    A = [[0, h, 0, 0], [h, 0, 0, 0], [0, 0, -1, 0], [0, 0, 0, 0]]           # ut − z²
    B = [[4, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1]]            # w² + u² + 4t²
    det = lambda l, m: determinant([[l * a + m * b for a, b in zip(r, s)] for r, s in zip(A, B)])
    check([det(*p) for p in ((0, 1), (1, 0), (4, 1), (-4, 1))] == [0] * 4 and det(1, 1) != 0, "D is a smooth intersection of two quadrics")
    # Not every translation gives a curve without a rational point: (−1, 0) is the difference of Q = (i, 1 − i) and its conjugate.
    q = Gauss(0, 1), Gauss(1, -1)
    check(q[1] * q[1] == q[0] * q[0] * q[0] - q[0], "Q = (i, 1 − i) lies on E")
    minus = q[0].bar(), -1 * q[1].bar()
    check(add(q, minus, -1, Gauss.inverse) == (Gauss(-1), Gauss(0)), "Q − Q̄ = (−1, 0)")


def jacobian_of_D():
    """D is w² = −z⁴ − 4. The Jacobian of w² = az⁴ + bz³ + cz² + dz + e is y² = x³ − 27Ix − 27J with the invariants I and J of the quartic."""
    a, b, c, d, e = -1, 0, 0, 0, -4
    I, J = 12 * a * e - 3 * b * d + c * c, 72 * a * c * e + 9 * b * c * d - 27 * a * d * d - 27 * e * b * b - 2 * c ** 3
    check((I, J) == (48, 0) and 27 * I == 6 ** 4, "the Jacobian of D is y² = x³ − 1296x, and x = 36x′, y = 216y′ turns it into E")
    # Over a finite field D has a point, so D and its Jacobian have equally many points there. Count both.
    for p in (3, 5, 7, 11, 13, 17):
        cube = lambda k: 1 + sum((y * y - x ** 3 - k * x) % p == 0 for x in range(p) for y in range(p))
        there = sum((u * t - z * z) % p == 0 and (w * w + u * u + 4 * t * t) % p == 0 for t, u, z, w in product(range(p), repeat=4)) - 1
        check(there == (p - 1) * cube(-1), f"D and E have equally many points modulo {p}")
        check(p != 5 or there != (p - 1) * cube(1), "y² = x³ + x has another number of points modulo 5")


def genus():
    plane = lambda d: (d - 1) * (d - 2) // 2
    space = lambda d, e: d * e * (d + e - 4) // 2 + 1
    check((plane(1), plane(2), plane(3), space(2, 2)) == (0, 0, 1, 1), "genus of a line, a conic, a cubic and two quadrics")


def infinite_order():
    """On y² = x³ − 2 the double of (3, 5) has no integer coordinates, so (3, 5) has infinite order (Nagell and Lutz)."""
    P = (Q(3), Q(5))
    double = add(P, P, 0)
    check(all(y * y == x ** 3 - 2 for x, y in (P, double)) and double == (Q(129, 100), Q(-383, 1000)), "2 · (3, 5) = (129/100, −383/1000) on y² = x³ − 2")


if __name__ == "__main__":
    worked_curve()
    descent()
    curve_without_real_points()
    jacobian_of_D()
    genus()
    infinite_order()
    print("OK: four rational points, translations, 2 and 8 automorphisms, rank 0 by descent, D without real points, its map to E over ℚ(i) and its Jacobian E, a point of infinite order on y² = x³ − 2")
