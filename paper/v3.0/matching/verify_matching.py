#!/usr/bin/env python3
"""Verify the two six-point matching certificates with exact integer arithmetic."""

import gzip
from itertools import combinations, permutations
import json
from pathlib import Path


VERTICES = range(6)
EDGES = tuple(combinations(VERTICES, 2))
SIZE = len(EDGES) + 1
UNIT = {0: 1}
DISTANCES = {edge: {index: 1} for index, edge in enumerate(EDGES, 1)}
# Coefficients of 400 times the reverse slack in inequality (9).
ROWS = {"G": (250, 100, 70), "M": (150, 92, 60)}


def d(i, j):
    return DISTANCES[min(i, j), max(i, j)]


def linear(*terms):
    result = {}
    for scale, form in terms:
        for i, coefficient in form.items():
            result[i] = result.get(i, 0) + scale * coefficient
    return {i: coefficient for i, coefficient in result.items() if coefficient}


def loss(i, j, k):
    return linear((9, UNIT), *((-4, d(a, b)) for a, b in combinations((i, j, k), 2)))


def add_product(matrix, weight, left, right):
    # In the quadratic form this symmetric outer product evaluates to 2*left*right.
    for i, a in left.items():
        for j, b in right.items():
            value = weight * a * b
            matrix[i][j] += value
            matrix[j][i] += value


def quadratic(*terms):
    result = [[0] * SIZE for _ in range(SIZE)]
    for weight, left, right in terms:
        add_product(result, weight, left, right)
    return result


def inequalities(kind):
    distances = list(DISTANCES.values())
    forms = [UNIT, *distances, *(linear((1, UNIT), (-1, x)) for x in distances)]
    quadratics = []
    for i, j, k in combinations(VERTICES, 3):
        z = loss(i, j, k)
        forms.append(z)
        for a, b, c in ((i, j, k), (j, i, k), (k, i, j)):
            x, y, w = d(a, b), d(a, c), d(b, c)
            forms.append(linear((1, x), (1, y), (-1, w)))
            diff = linear((1, x), (-1, y))
            centered_sum = linear((1, x), (1, y), (-1, UNIT))
            quadratics.extend((
                quadratic((1, z, w), (-1, diff, diff)),
                quadratic((1, UNIT, linear((1, UNIT), (-1, w))),
                          (-1, centered_sum, centered_sum)),
            ))
    for i, j, k, l in combinations(VERTICES, 4):
        for a, b, c in ((j, k, l), (k, j, l), (l, j, k)):
            quadratics.append(quadratic((1, d(i, b), d(a, c)),
                                        (1, d(i, c), d(a, b)),
                                        (-1, d(i, a), d(b, c))))
    for n in range(4, 7):
        for subset in combinations(VERTICES, n):
            forms.append(linear((n * n, UNIT),
                                *((-4, d(i, j)) for i, j in combinations(subset, 2))))

    s, t = loss(0, 1, 2), loss(3, 4, 5)
    forms.append(linear((1, t), (-1, s)))
    chosen = (3, 4, 5)
    for alternative in permutations(chosen):
        if alternative != chosen:
            forms.append(linear(*((1, d(i, j)) for i, j in enumerate(alternative)),
                                *((-1, d(i, j)) for i, j in enumerate(chosen))))

    a, b, q = ROWS[kind]
    forms.append(linear((q, UNIT), (-100, t), (-a, s),
                        (-b, d(1, 3)), (b, d(0, 3)), (-25, d(0, 2)), (25, d(1, 2))))
    return forms, quadratics


def mass_form(mass):
    if len(mass) != len(VERTICES) or any(type(w) is not int or w < 0 for w in mass):
        raise ValueError(f"Invalid masses: {mass!r}")
    return linear((sum(mass)**2, UNIT), *((-4 * mass[i] * mass[j], d(i, j)) for i, j in EDGES))


def negative_definite(matrix):
    """Apply Sylvester's criterion to -matrix using Bareiss elimination."""
    work = [[-value for value in row] for row in matrix]
    previous = 1
    for k in range(SIZE):
        pivot = work[k][k]
        if pivot <= 0:
            return False
        for i in range(k + 1, SIZE):
            for j in range(k + 1, i + 1):
                numerator = pivot * work[i][j] - work[i][k] * work[j][k]
                work[i][j], remainder = divmod(numerator, previous)
                if remainder:
                    raise ArithmeticError("Bareiss division was not exact")
        previous = pivot
    return True


def replay(node, forms, quadratics):
    if not isinstance(node, list):
        raise ValueError("Invalid certificate node")
    if len(node) == 3:
        (i, j, a, b), plus, minus = node
        if any(type(x) is not int for x in (i, j, a, b)) or (i, j) not in EDGES or not b:
            raise ValueError("Invalid branch comparison")
        plus_form = linear((b, d(i, j)), (-a, UNIT))
        minus_form = linear((-b, d(i, j)), (a, UNIT))
        return (replay(plus, forms + [plus_form], quadratics)
                + replay(minus, forms + [minus_form], quadratics))
    if len(node) != 2:
        raise ValueError("Invalid certificate leaf")

    rows, masses = node
    forms = forms + [mass_form(mass) for mass in masses]
    matrix = [[0] * SIZE for _ in range(SIZE)]
    for row in rows:
        if (len(row) not in (2, 3) or any(type(x) is not int or x < 0 for x in row)
                or row[-1] == 0):
            raise ValueError(f"Invalid certificate row: {row!r}")
        if len(row) == 2:
            index, weight = row
            for target, source in zip(matrix, quadratics[index]):
                for j, coefficient in enumerate(source):
                    target[j] += weight * coefficient
        else:
            i, j, weight = row
            add_product(matrix, weight, forms[i], forms[j])
    if not negative_definite(matrix):
        raise ValueError("Certificate leaf matrix is not negative definite")
    return 1


def main():
    path = Path(__file__).with_name("matching.json.gz")
    with gzip.open(path, "rt", encoding="utf-8") as source:
        trees = json.load(source)
    if set(trees) != set(ROWS):
        raise ValueError("Expected certificate trees G and M")
    for kind in ROWS:
        leaves = replay(trees[kind], *inequalities(kind))
        print(f"{kind}: verified {leaves} leaves")


if __name__ == "__main__":
    main()
