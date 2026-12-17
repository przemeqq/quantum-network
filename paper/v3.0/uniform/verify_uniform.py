#!/usr/bin/env python3
"""Verify the uniform six-point certificates with exact integer arithmetic."""

import gzip
from itertools import combinations
import json
from pathlib import Path


VERTICES = range(6)
EDGES = tuple(combinations(VERTICES, 2))
SIZE = len(EDGES) + 1
UNIT = {0: 1}
DISTANCES = {edge: {index: 1} for index, edge in enumerate(EDGES, 1)}
KINDS = ("U", "A", "B", "C")
THRESHOLDS = (7, 11, 12, 20)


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


def cyclic_skew(i):
    return linear((2, d(i, 1)), (2, d(i, 2)), (-4, d(0, i)),
                  (2, d(1, 2)), (-1, d(0, 1)), (-1, d(0, 2)))


def potential_slacks(kind, threshold, s, t):
    # Here s and t represent four times the deficits of R and Q.
    if threshold == 11:
        def p(i):
            return linear((1400, d(0, i)), (-300, d(1, 2)), (219, UNIT))

        def q(i):
            return linear((360, UNIT), (200, d(1, i)), (200, d(2, i)),
                          (-400, d(0, i)), (-200, s))

        if kind == "U":
            total = linear((500, t), (1000, s))
            return [linear((1, f(3)), (-1, total)) for f in (q, p)]
        left, right = {"A": (p, p), "B": (p, q), "C": (q, q)}[kind]
        return [linear((1100, UNIT), (-500, t), (-2000, s),
                       (-1, left(3)), (-1, right(4)))]

    if threshold == 12:
        if kind == "U":
            total = linear((2, t), (5, s))
            return [linear((174, UNIT), (60, cyclic_skew(3)), (-125, total)),
                    linear((700, d(0, 3)), (-2, UNIT), (-125, total))]
        total = linear((1, t), (4, s))
        if kind == "A":
            return [linear((277, UNIT), (-350, d(0, 3)), (-350, d(0, 4)), (-125, total))]
        if kind == "B":
            return [linear((189, UNIT), (-350, d(0, 3)), (-30, cyclic_skew(4)), (-125, total))]
        return [linear((101, UNIT), (-30, cyclic_skew(3)), (-30, cyclic_skew(4)), (-125, total))]

    # Coefficients of the reference deficit in the one-pair and two-pair bounds,
    # then the four slack constants and the coefficient of each chosen distance.
    one_pair, two_pair, u, a, b, c, distance = {
        7: (1, 2, 60, 202, 141, 80, 230),
        20: (5, 7, 103, 277, 173, 69, 325),
    }[threshold]
    total = linear((1, t), (one_pair if kind == "U" else two_pair, s))
    if kind == "U":
        return [linear((u, UNIT), (-125, total)),
                linear((distance, d(0, 3)), (-1, UNIT), (-125, total))]
    if kind == "A":
        return [linear((a, UNIT), (-distance, d(0, 3)), (-distance, d(0, 4)), (-125, total))]
    if kind == "B":
        return [linear((b, UNIT), (-distance, d(0, 3)), (-125, total))]
    return [linear((c, UNIT), (-125, total))]


def base_inequalities():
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

    return forms, quadratics


def inequalities(kind, threshold):
    forms, quadratics = base_inequalities()
    s, t = loss(0, 1, 2), loss(3, 4, 5)
    forms.append(linear((1, t), (-1, s)))
    for i in ((3,) if kind == "U" else (3, 4)):
        for j in (1, 2):
            forms.append(linear((2, d(i, j)), (-2, d(i, 0)),
                                (1, d(j, 3 - j)), (-1, d(0, 3 - j))))

    forms.extend(potential_slacks(kind, threshold, s, t))
    if kind == "U":
        for i, j in ((1, 5), (2, 4), (2, 5)):
            forms.append(linear((1, d(i, j)), (-1, d(1, 4))))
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
        split, plus, minus = node
        if not isinstance(split, list) or any(type(x) is not int for x in split):
            raise ValueError("Invalid branch comparison")
        if len(split) == SIZE:
            plus_form = {i: x for i, x in enumerate(split) if x}
        elif len(split) == 4:
            i, j, a, b = split
            if (i, j) not in EDGES or not b:
                raise ValueError("Invalid distance comparison")
            plus_form = linear((b, d(i, j)), (-a, UNIT))
        else:
            raise ValueError("Invalid branch length")
        minus_form = linear((-1, plus_form))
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
    for threshold in THRESHOLDS:
        path = Path(__file__).with_name(f"potential{threshold}.json.gz")
        with gzip.open(path, "rt", encoding="utf-8") as source:
            trees = json.load(source)
        if set(trees) != set(KINDS):
            raise ValueError(f"Expected certificate trees U, A, B and C in {path.name}")
        for kind in KINDS:
            leaves = replay(trees[kind], *inequalities(kind, threshold))
            print(f"{path.name} {kind}: verified {leaves} leaves")


if __name__ == "__main__":
    main()
