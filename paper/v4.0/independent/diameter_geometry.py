"""Exact polynomial and polyhedral operations used in the diameter checks."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import lcm


class Polynomial:
    """Sparse polynomial in three barycentric variables."""

    def __init__(self, value=0):
        self.terms = value if isinstance(value, dict) else {(0, 0, 0): Q(value)}

    @staticmethod
    def linear(values):
        return Polynomial(dict(zip(((1, 0, 0), (0, 1, 0), (0, 0, 1)), values, strict=True)))

    def __add__(self, other):
        other = other if isinstance(other, Polynomial) else Polynomial(other)
        terms = defaultdict(Q, self.terms)
        for powers, value in other.terms.items():
            terms[powers] += value
        return Polynomial({powers: value for powers, value in terms.items() if value})

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({powers: -value for powers, value in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if not isinstance(other, Polynomial):
            return Polynomial({powers: value * other for powers, value in self.terms.items() if value * other})
        terms = defaultdict(Q)
        for a, x in self.terms.items():
            for b, y in other.terms.items():
                terms[tuple(i + j for i, j in zip(a, b))] += x * y
        return Polynomial({powers: value for powers, value in terms.items() if value})

    __rmul__ = __mul__

    def __truediv__(self, other):
        return self * (Q(1) / other)

    def coefficients(self, degree):
        parts = defaultdict(dict)
        for powers, value in self.terms.items():
            parts[sum(powers)][powers] = value
        scale = Polynomial.linear((1, 1, 1))
        total = Polynomial()
        highest = max(parts, default=0)
        if highest > degree:
            raise ValueError(f"degree {highest} exceeds certificate degree {degree}")
        for current in range(degree + 1):
            total = total * scale + Polynomial(parts[current])
        return tuple(total.terms.get((i, j, degree - i - j), Q(0))
                     for i in range(degree + 1) for j in range(degree - i + 1))


def solve(rows):
    """Solve three face equations by rational row reduction."""
    matrix = [list(map(Q, row)) for row in rows]
    for col in range(3):
        pivot = next((i for i in range(col, 3) if matrix[i][col]), None)
        if pivot is None:
            return None
        matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
        factor = matrix[col][col]
        matrix[col] = [value / factor for value in matrix[col]]
        for i in range(3):
            if i != col and matrix[i][col]:
                factor = matrix[i][col]
                matrix[i] = [u - factor * v for u, v in zip(matrix[i], matrix[col])]
    return tuple(row[-1] for row in matrix)


def vertices(constraints):
    result = set()
    for faces in combinations(constraints, 3):
        point = solve(faces)
        if point is None or point in result:
            continue
        h, t, beta = point
        if all(a * h + b * t + c * beta <= d for a, b, c, d in constraints):
            result.add(point)
    return tuple(sorted(result))


def area_twice(points):
    return sum(a * d - b * c for (a, b), (c, d) in zip(points, points[1:] + points[:1]))


def clipped(points, a, b, c):
    """Clip to a*x+b*y+c >= 0 while preserving the ordered boundary."""
    result = []
    for p, q in zip(points, points[1:] + points[:1]):
        value = a * p[0] + b * p[1] + c
        future = a * q[0] + b * q[1] + c
        if value >= 0:
            result.append(p)
        if (value < 0 < future) or (future < 0 < value):
            weight = value / (value - future)
            result.append(tuple((1 - weight) * x + weight * y for x, y in zip(p, q)))
    return result


def triangle_cover(limit, cutoff, extra=None):
    domain = [(Q(0), Q(0)), (limit, Q(0)), (limit, limit)]
    triangles = []
    for sign in (-1, 1):
        band = clipped(domain, sign, sign, -sign * cutoff)
        for x_small, y_small in ((1, 1), (-1, 1), (-1, -1)):
            region = clipped(band, -2 * x_small, 0, x_small)
            region = clipped(region, 0, -2 * y_small, y_small)
            cells = (region,) if extra is None else (
                clipped(region, -1, -1, extra), clipped(region, 1, 1, -extra),
            )
            for cell in cells:
                for i in range(2, len(cell)):
                    triangle = (cell[0], cell[i - 1], cell[i])
                    if area_twice(triangle) <= 0:
                        raise ValueError("degenerate initial triangle")
                    triangles.append(triangle)
    if sum(map(area_twice, triangles)) != limit**2:
        raise ValueError("triangles fail the exact area check")
    return triangles


def quarter(triangle):
    a, b, c = triangle

    def midpoint(p, q):
        return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)

    ab, bc, ca = midpoint(a, b), midpoint(b, c), midpoint(c, a)
    return ((a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca))


def integer_points(points):
    result = []
    for point in points:
        denominator = lcm(*(value.denominator for value in point))
        result.append((*(int(value * denominator) for value in point), denominator))
    return result


def integer_coefficients(values):
    denominator = lcm(*(value.denominator for value in values))
    return tuple(int(value * denominator) for value in values), denominator


def maximum(coefficient, points):
    (a, b, c), scale = integer_coefficients(coefficient)
    return max(Q(a * h + b * t + c * beta, d * scale) for h, t, beta, d in points)


def fits(coefficient, bound, points):
    (a, b, c, cap), _ = integer_coefficients((*coefficient, bound))
    return all(a * h + b * t + c * beta <= cap * d for h, t, beta, d in points)
