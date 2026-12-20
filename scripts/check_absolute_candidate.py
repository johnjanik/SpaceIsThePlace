"""Finite Q11 examples. No claim of global descent or formal verification."""

from fractions import Fraction
from itertools import product
from math import comb
import unittest


def multiply(a, b):
    """Matrix multiplication over the integers."""
    return tuple(tuple(sum(x * y for x, y in zip(row, col))
                       for col in zip(*b)) for row in a)


def rank_two(matrix, p):
    """Rank of a two-by-two matrix over a prime field."""
    (a, b), (c, d) = matrix
    if (a * d - b * c) % p:
        return 2
    return int(any(x % p for x in (a, b, c, d)))


class AbsoluteCandidateExamples(unittest.TestCase):
    def test_ac04_direction(self):
        # Label the four roots by powers of i. The positive loop on the
        # diagonal quotient returns by p^{-1}, AC04 uses the reverse loop.
        chi = {pow(2, k, 5): 1j**k for k in range(4)}
        for x, y in product(chi, repeat=2):
            self.assertEqual(chi[x*y % 5], chi[x] * chi[y])
        self.assertEqual(chi[2], 1j)
        self.assertEqual(chi[pow(2, -1, 5)], -1j)

    def test_ac05_ac06_intertwiners(self):
        # On Hom between two lines the intertwiner equation is (a-b)f=0.
        for p, expected in [(3, 0), (5, 1), (7, 0), (11, 0), (13, 1)]:
            sign = 1 if p % 4 == 1 else -1
            self.assertEqual(int(1 - sign == 0), expected)
            self.assertEqual(sign * sign, 1)
        swap = ((0, 1), (1, 0))
        columns = ((1, 1), (1, -1))
        self.assertEqual(multiply(swap, columns),
                         multiply(columns, ((1, 0), (0, -1))))

    def test_ac07_inertia(self):
        # Over Q the invariant dimension of a C2 line is the rank of (1+c)/2.
        def fixed(c):
            return Fraction(1 + c, 2)

        self.assertEqual(fixed(-1) ** 2, 0)
        self.assertEqual(fixed((-1) ** 2), 1)

    def test_ac08_eigenlattice(self):
        columns = ((1, 1), (1, -1))
        (a, b), (c, d) = columns
        self.assertEqual(abs(a*d - b*c), 2)
        for p in (2, 3, 5, 7):
            defect = Fraction(2 - rank_two(columns, p), 2)
            self.assertEqual(defect, Fraction(1, 2) if p == 2 else 0)

    def test_ac09_tensor_moments(self):
        # Exact finite binomial moments, not a proof of convergence.
        for n in (1, 2, 4, 8, 16):
            law = [Fraction(comb(n, k), 2**n) for k in range(n+1)]
            mean = sum(k*w for k, w in enumerate(law))
            variance = sum((k-mean)**2*w for k, w in enumerate(law))
            self.assertEqual(mean, Fraction(n, 2))
            self.assertEqual(variance/n, Fraction(1, 4))

    def test_ac11_ramification(self):
        # Multiplication by 2i on the Z-basis 1,i.
        differential = ((0, -2), (2, 0))
        (a, b), (c, d) = differential
        self.assertEqual(abs(a*d - b*c), 4)
        for p in (2, 3, 5, 7):
            self.assertEqual(rank_two(differential, p), 0 if p == 2 else 2)
        # Constant and epsilon coefficients of (1+a epsilon)^2+1 mod 2.
        lifts = [a for a in range(2) if (2 % 2, (2*a) % 2) == (0, 0)]
        self.assertEqual(lifts, [0, 1])


if __name__ == '__main__':
    unittest.main(verbosity=2)
