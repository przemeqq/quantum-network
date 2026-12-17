"""Check the seven-position path inequality of Section 8, using only integers.

Recover the matrix of -2F from evaluations at the basis vectors and their
pairwise sums. The first coordinate is the homogenising variable.
"""

from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path


POINTS = range(7)
PAIRS = tuple(combinations(POINTS, 2))
SIZE = 1 + len(PAIRS)


def evaluate(vector, rows, masses):
    one = vector[0]
    dist = dict(zip(PAIRS, vector[1:]))

    def d(i, j):
        return dist[min(i, j), max(i, j)]

    def loss(i, j, k):
        return 9 * one - 4 * (d(i, j) + d(i, k) + d(j, k))

    linear = [one, *dist.values(), *(one - x for x in dist.values())]
    quadratic = []
    for i, j, k in combinations(POINTS, 3):
        q = loss(i, j, k)
        linear.append(q)
        for a, b, c in ((i, j, k), (j, i, k), (k, i, j)):
            x, y, z = d(a, b), d(a, c), d(b, c)
            linear.append(x + y - z)
            quadratic.extend((z * q - (x - y)**2, one * (one - z) - (x + y - one)**2))
    for i, j, k, l in combinations(POINTS, 4):
        for a, b, c in ((j, k, l), (k, j, l), (l, j, k)):
            quadratic.append(d(i, b)*d(a, c) + d(i, c)*d(a, b) - d(i, a)*d(b, c))
    for n in range(4, 8):
        for subset in combinations(POINTS, n):
            linear.append(n*n*one - 4*sum(d(i, j) for i, j in combinations(subset, 2)))

    # s, a, b are four times the deficits. The third form assumes failure.
    s, a, b = loss(0, 1, 2), loss(0, 3, 4), loss(3, 5, 6)
    linear.extend((a-s, b-s, 77*one - 250*(a+b) + 375*s))
    for i in range(3):
        linear.extend((54*one - 100*d(i, 5), 100*d(i, 5) - 45*one))
        linear.extend(one + 250*(d(i, 5)-d(j, 5)) for j in range(3) if j != i)
    linear.extend((d(1, 3) - d(2, 3), 79*one - 250*s))
    for w in masses:
        linear.append(sum(w)**2 * one - 4*sum(w[i]*w[j]*d(i, j) for i, j in PAIRS))

    return sum(row[-1] * (quadratic[row[0]] if len(row) == 2
                           else linear[row[0]] * linear[row[1]]) for row in rows)


def check_constants():
    """Scalar bounds in Theorem 6. Decimal strings stand for exact rationals."""
    eps, goal = F("0.004"), F(11, 20)
    floor = F(1, 16) - 2*eps**2
    assert goal/7 < F("0.079")
    assert F(3, 4) - goal/21 > F("0.723")
    assert F(3, 4) - goal/9 > F("0.688")
    assert F("0.723") * F("0.688") > 2*F("0.49")**2 + 2*eps**2
    assert goal**2 < 12 * (9*F("0.018"))**2
    assert F("0.49") - 3*eps > F("0.45") and F("0.518") + 3*eps < F("0.54")
    assert floor * F(36, 17) > F("0.1322")
    assert 3*F("0.1322") + F("0.154") > goal
    scale, lam = F("7.59"), F("1.53")
    assert scale*(F(1, 4) + 2*lam/9) <= F("4.5")
    assert scale*(F(1, 4) + 2/(9*lam)) <= 3
    assert scale*floor + F("0.077") > goal
    det = F(6, 11) * F(1, 11) - F(2, 9)**2
    assert det/F(7, 11) > F("0.0003")
    assert F("0.0003") * F("0.1322") > 2*eps**2


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    check_constants()
    rows, masses = json.loads(Path(__file__).with_name("path.json").read_text())
    for mass in masses:
        if len(mass) != 7 or any(type(v) is not int or v < 0 for v in mass):
            raise ValueError("Invalid weight vector")
    for row in rows:
        if (len(row) not in (2, 3) or any(type(v) is not int or v < 0 for v in row)
                or row[-1] == 0):
            raise ValueError("Invalid certificate term")

    basis = [[int(i == j) for i in range(SIZE)] for j in range(SIZE)]
    diagonal = [evaluate(e, rows, masses) for e in basis]
    matrix = [[0] * SIZE for _ in basis]
    for i in range(SIZE):
        matrix[i][i] = -2 * diagonal[i]
        for j in range(i):
            pair = [x+y for x, y in zip(basis[i], basis[j])]
            matrix[i][j] = diagonal[i] + diagonal[j] - evaluate(pair, rows, masses)

    # Symmetric Bareiss elimination, using the lower triangle only.
    previous = 1
    for k in range(SIZE):
        pivot = matrix[k][k]
        if pivot <= 0:
            raise ValueError(f"Non-positive leading principal minor of order {k+1}")
        for i in range(k+1, SIZE):
            for j in range(k+1, i+1):
                value = pivot*matrix[i][j] - matrix[i][k]*matrix[j][k]
                matrix[i][j], remainder = divmod(value, previous)
                if remainder:
                    raise ArithmeticError("Inexact division")
        previous = pivot
    print(f"Path: {len(rows)} terms, {len(masses)} extra mass tests, {SIZE} positive minors.")


if __name__ == "__main__":
    main()
