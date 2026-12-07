import random
import unittest
from fractions import Fraction

from laplace_determinant import det_laplace


def det_gauss(a):
    # reference: gaussian elimination with exact fractions
    m = [[Fraction(x) for x in row] for row in a]
    n, det = len(m), Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if m[r][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            m[c], m[p] = m[p], m[c]
            det = -det
        det *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            for k in range(c, n):
                m[r][k] -= f * m[c][k]
    return det


class TestDet(unittest.TestCase):
    def test_small(self):
        self.assertEqual(det_laplace([[5]]), 5)
        self.assertEqual(det_laplace([[1, 2], [3, 4]]), -2)
        self.assertEqual(det_laplace([[2, 0, 1], [1, 3, 2], [1, 1, 4]]), 18)

    def test_identity_and_singular(self):
        I = [[int(i == j) for j in range(5)] for i in range(5)]
        self.assertEqual(det_laplace(I), 1)
        self.assertEqual(det_laplace([[1, 2], [2, 4]]), 0)

    def test_random_vs_gauss(self):
        random.seed(1)
        for n in range(1, 7):
            for _ in range(20):
                A = [[random.randint(-5, 5) for _ in range(n)] for _ in range(n)]
                self.assertEqual(det_laplace(A), det_gauss(A))

    def test_non_square(self):
        with self.assertRaises(ValueError):
            det_laplace([[1, 2, 3], [4, 5, 6]])


if __name__ == "__main__":
    unittest.main()
