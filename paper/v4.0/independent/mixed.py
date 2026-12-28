"""Check the mixed-range certificates of Paper II by exact interpolation."""

import json
from fractions import Fraction
from itertools import combinations, product
from math import factorial
from pathlib import Path


DATA = Path(__file__).resolve().parents[1] / "data" / "072-dowolne-wagi"
TRIANGLE = tuple(combinations(range(3), 2))
EDGES = TRIANGLE + tuple((i, j) for i in range(3) for j in (3, 4)) + ((3, 4),)
TRIPLES = tuple(combinations(range(5), 3))
QUADRUPLES = tuple(combinations(range(5), 4))
Z_COUNT = 6


def unit(index, value=1):
    return tuple(value if position == index else 0 for position in range(len(EDGES) + Z_COUNT))


def interpolation_points():
    """Resolve a quadratic in the ten distances and an independent linear term in Z."""
    dimension = len(EDGES)
    yield (0,) * (dimension + Z_COUNT)
    for i in range(dimension):
        yield unit(i)
        yield unit(i, 2)
    for i, j in combinations(range(dimension), 2):
        yield tuple(a + b for a, b in zip(unit(i), unit(j)))
    for i in range(dimension, dimension + Z_COUNT):
        yield unit(i)


def cases():
    positive = ((1, 1), (1, -1), (-1, 1))
    nonpositive = ((-1, -1), (1, -1), (-1, 1))
    for positive_count in (1, 2, 3):
        choices = [positive] * positive_count + [nonpositive] * (3 - positive_count)
        for signs in product(*choices):
            for interval in range(6) if positive_count == 1 else (None,):
                yield positive_count, signs, interval


def signed_triangle(a, b, c):
    return a + b - c, a + c - b, b + c - a


def evaluate(point, case):
    """Evaluate the two lists and the target as specified in the manuscript."""
    positive_count, signs, interval = case
    distances = dict(zip(EDGES, point))

    def d(i, j):
        return distances[i, j]

    f = [d(i, 3) for i in range(3)]
    g = [d(i, 4) for i in range(3)]
    eta = [1 - d(1, 2), 1 - d(0, 2), 1 - d(0, 1)]
    edge = d(3, 4)
    tau = 1 - edge
    perimeter = sum(distances[e] for e in TRIANGLE)
    x = 3 - perimeter
    p = [a + b - edge for a, b in zip(f, g)]
    gap = sum(p) - 1 + x - tau
    wf = [1 - sum(f) + a for a in f]
    wg = [1 - sum(g) + b for b in g]
    local = [a + b for a, b in zip(wf, wg)]

    linear = [1]
    for length in distances.values():
        linear.extend((length, 1 - length))
    for i, j, k in TRIPLES:
        linear.extend(signed_triangle(d(i, j), d(j, k), d(i, k)))
    linear.extend((gap, x - gap, 2 - 3 * x, x - tau))
    linear.extend(2 - 5 * value for value in eta)
    linear.extend((p[0] - p[1], p[1] - p[2]))
    if interval is None:
        linear.append(g[0] - f[0])
    else:
        v = 3 * (f[2] - f[1] + g[1] - g[2])
        linear.extend((v - interval, interval + 1 - v))

    quadratic = []
    for i, j, k, l in QUADRUPLES:
        quadratic.extend(signed_triangle(
            d(i, j) * d(k, l), d(i, k) * d(j, l), d(i, l) * d(j, k)
        ))
    quadratic.append(3 * gap - x * tau)

    w_total = 0
    z_values = point[len(EDGES):]
    for i, (sign_f, sign_g) in enumerate(signs):
        sign_local = 1 if i < positive_count else -1
        linear.extend((sign_f * wf[i], sign_g * wg[i], sign_local * local[i]))
        z_f, z_g = z_values[2 * i:2 * i + 2]
        quadratic.extend((z_f, z_f + (1 - g[i]) * (wf[i] + eta[i])))
        quadratic.extend((z_g, z_g + (1 - f[i]) * (wg[i] + eta[i])))
        if sign_f > 0:
            w_total += f[i] * wf[i]
        if sign_g > 0:
            w_total += g[i] * wg[i]
    quadratic.append(x + w_total - 3 * tau)

    cross = sum(f[i] * g[j] for i in range(3) for j in range(3) if i != j)
    slack = cross - perimeter * edge
    target = 2 * x * tau + 2 * slack + sum(z_values) - sum(local[:positive_count])
    return linear, quadratic, target


def check_identities():
    rows = json.loads((DATA / "certyfikat.json").read_bytes())
    coverage = list(cases())
    if len(rows) != len(coverage) or len(coverage) != 216:
        raise ValueError("Niepełny podział na 216 przypadków")

    points = tuple(interpolation_points())
    term_count = 0
    for index, (case, (denominator, terms)) in enumerate(zip(coverage, rows), start=1):
        if type(denominator) is not int or denominator <= 0 or not terms:
            raise ValueError(f"Nieprawidłowy mianownik lub brak składników w przypadku {index}")
        linear_count = 71 if case[0] == 1 else 70
        for i, j, coefficient in terms:
            all_integers = all(type(value) is int for value in (i, j, coefficient))
            if not all_integers or coefficient <= 0:
                raise ValueError(f"Nieprawidłowy składnik w przypadku {index}")
            one_row = i == -1 and 0 <= j < 29
            row_product = 0 <= i < linear_count and 0 <= j < linear_count
            if not (one_row or row_product):
                raise ValueError(f"Nieprawidłowy indeks składnika w przypadku {index}")
        term_count += len(terms)

        for point_index, point in enumerate(points):
            linear, quadratic, target = evaluate(point, case)
            total = sum(
                coefficient * (quadratic[j] if i == -1 else linear[i] * linear[j])
                for i, j, coefficient in terms
            )
            if total != denominator * target:
                raise ValueError(f"Niezgodność w przypadku {index}, punkt interpolacji {point_index}")

    if term_count != 14_796:
        raise ValueError("Liczba składników różni się od wartości w artykule")
    return len(coverage), term_count, len(points)


def cleared_side_polynomial(w):
    """Evaluate 2**9 * (1+w)**15 * P(w/(2*(1+w))) without division."""
    q = 2 * (1 + w)
    # Numerators of v, B, and N over q**2, q**2, and q**4, respectively.
    v = w * (q - w)
    b = 6 * q**2 + 17 * v
    n = (5 * q**2 + 32 * w * q + 12 * w**2) * b - 320 * v**2
    return (1 + w)**6 * ((q + 2 * w) * n**2 - 51_200 * v**2 * b * q**3)


def side_coefficients():
    """Recover the 16 ordinary coefficients from successive forward differences."""
    coefficients = [Fraction(0)] * 16
    differences = [cleared_side_polynomial(w) for w in range(16)]
    falling = [1]
    for order in range(16):
        scale = Fraction(differences[0], factorial(order))
        for degree, coefficient in enumerate(falling):
            coefficients[degree] += scale * coefficient
        differences = [b - a for a, b in zip(differences, differences[1:])]
        # Multiply the current falling factorial by (w - order).
        falling = [left - order * right for left, right in zip([0, *falling], [*falling, 0])]
    if any(value.denominator != 1 or value <= 0 for value in coefficients):
        raise ValueError("Współczynniki wielomianu dla wady boku muszą być dodatnimi liczbami całkowitymi")
    if min(coefficients) != 460_800:
        raise ValueError("Najmniejszy współczynnik różni się od wartości w artykule")
    return [int(value) for value in coefficients]


def main():
    count, terms, points = check_identities()
    coefficients = side_coefficients()
    print(f"Tożsamości: {count}, składniki: {terms}, punkty na przypadek: {points}.")
    print(f"Dodatnie współczynniki ({len(coefficients)}): {', '.join(map(str, coefficients))}.")


if __name__ == "__main__":
    main()
