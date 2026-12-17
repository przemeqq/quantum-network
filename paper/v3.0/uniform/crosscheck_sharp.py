"""Independent exact check of the six-position certificates for the sharp bound.

Read certificate files only. Uses Python's standard library and does not import
the generator or any verifier from the project.
"""

from collections import defaultdict
from fractions import Fraction as Q
import gzip
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path


POINTS = tuple(range(6))
PAIRS = tuple(combinations(POINTS, 2))
DIM = 1 + len(PAIRS)
ONE = {(0,): 1}
DISTANCE = {pair: {(i,): 1} for i, pair in enumerate(PAIRS, 1)}
CONFLICT_CASES = (
    "1U00", "1T30", "1T31", "1T50", "1T51",
    "2U00", "2V40", "2V41", "2T00",
)
TRANSPORT_CASES = ("0a", "1a", "0b", "1b")
APPENDIX_CASES = ("U", "A", "B", "C")


def d(i, j):
    return DISTANCE[min(i, j), max(i, j)]


def scale(c, polynomial):
    return {m: c * a for m, a in polynomial.items() if c * a}


def combine(*polynomials):
    out = defaultdict(int)
    for polynomial in polynomials:
        for monomial, coefficient in polynomial.items():
            out[monomial] += coefficient
    return {m: c for m, c in out.items() if c}


def difference(left, right):
    return combine(left, scale(-1, right))


def product(left, right):
    out = defaultdict(int)
    for m, a in left.items():
        for n, b in right.items():
            out[tuple(sorted(m + n))] += a * b
    return {m: c for m, c in out.items() if c}


def exact_ints(polynomial):
    out = {}
    for monomial, coefficient in polynomial.items():
        if isinstance(coefficient, Q) and coefficient.denominator != 1:
            raise ValueError(f"Fractional certificate coefficient {coefficient}")
        out[monomial] = int(coefficient)
    return out


def deficit(triangle):
    return combine(scale(Q(9, 4), ONE), *(
        scale(-1, d(i, j)) for i, j in combinations(triangle, 2)
    ))


S = deficit((0, 1, 2))
D = deficit((3, 4, 5))
EPSILON = Q(1, 10000)
TARGET = Q(11, 20)


def mass(weights):
    if (type(weights) not in (tuple, list) or len(weights) != 6
            or any(type(w) is not int or w < 0 for w in weights)):
        raise ValueError(f"Invalid mass vector {weights}")
    return combine(scale(sum(weights)**2, ONE), *(
        scale(-4 * weights[i] * weights[j], d(i, j))
        for i, j in PAIRS
    ))


def base_tests():
    affine = [ONE, *(d(i, j) for i, j in PAIRS),
              *(difference(ONE, d(i, j)) for i, j in PAIRS)]
    quadratic = []
    for triangle in combinations(POINTS, 3):
        loss = scale(4, deficit(triangle))
        affine.append(loss)
        for i in triangle:
            j, k = (p for p in triangle if p != i)
            x, y, z = d(i, j), d(i, k), d(j, k)
            affine.append(difference(combine(x, y), z))
            skew = difference(x, y)
            level = difference(combine(x, y), ONE)
            quadratic.append(difference(product(loss, z), product(skew, skew)))
            quadratic.append(difference(product(ONE, difference(ONE, z)),
                                        product(level, level)))
    for i, j, k, l in combinations(POINTS, 4):
        pairings = [product(d(i, j), d(k, l)),
                    product(d(i, k), d(j, l)),
                    product(d(i, l), d(j, k))]
        for pos, term in enumerate(pairings):
            other_terms = [p for index, p in enumerate(pairings) if index != pos]
            quadratic.append(difference(combine(*other_terms), term))
    for size in (4, 5, 6):
        for subset in combinations(POINTS, size):
            affine.append(mass(tuple(int(i in subset) for i in POINTS)))
    if (len(affine), len(quadratic)) != (133, 165):
        raise ValueError("Unexpected count of base inequalities")
    return [exact_ints(p) for p in affine], [exact_ints(p) for p in quadratic]


AFFINE, QUADRATIC = base_tests()


# Rows of the table in the manuscript, in increasing index order.
COEFFICIENTS = (
    (-720, -538, -248), (-77437, -127941, 45300),
    (15156, 28695, 25660), (-186793, -149360, -120061),
    (-96927, -80659, -61100), (-113055, 412878, 256424),
    (-207932, -145477, -347440), (0, 0, 0), (111647, 0, 0),
    (51554, 41098, 15420), (320112, 358760, 0),
    (174738, 127597, 89549), (-170075, 0, -242139), (0, 0, 0),
    (0, 0, -45992), (39185, 39790, 7413), (-27365, -30291, 22244),
    (16130, 24946, -2842),
)


def endpoint_price(i, name):
    symmetric = (
        ONE, S, d(0, i),
        combine(scale(Q(1, 2), combine(d(1, i), d(2, i))), scale(Q(-3, 4), ONE)),
        combine(d(1, 2), scale(Q(-3, 4), ONE)),
    )
    skew = (difference(d(1, i), d(2, i)), difference(d(0, 1), d(0, 2)))
    features = [product(u, v) for group in (symmetric, skew)
                for u, v in combinations_with_replacement(group, 2)]
    column = {"A": 0, "B": 1, "C": 2}[name]
    return combine(*(scale(Q(row[column], 100000), feature)
                     for row, feature in zip(COEFFICIENTS, features, strict=True)))


def same_colour(i):
    return [
        combine(scale(2, difference(d(i, k), d(i, 0))),
                difference(d(1, 2), d(0, 3 - k)))
        for k in (1, 2)
    ]


def order_side_triangle():
    return [difference(d(i, j), d(1, 4)) for i, j in ((1, 5), (2, 4), (2, 5))]


def nearest(h, j):
    return [difference(d(k, h), d(j, h)) for k in range(3) if k != j]


def ordered_affine(new_forms):
    return AFFINE + [exact_ints(p) for p in new_forms]


def conflict(case):
    mode, role, h, j = case
    h, j = int(h), int(j)
    forms = [scale(4, difference(D, S)),
             scale(20, difference(scale(TARGET, ONE), combine(D, scale(6, S)))),
             *same_colour(3)]
    if role == "T":
        forms.extend(same_colour(4))
    if role == "U":
        forms.extend(order_side_triangle())
    elif j == 0:
        forms.append(difference(d(2, 3), d(1, 3)))
    if h == 5:
        forms.append(difference(d(0, 4), d(0, 3)))
    if h:
        forms.extend(nearest(h, j))
        distance_term = combine(scale(Q(1, 2), d(j, h)), scale(-1, S),
                                scale(-EPSILON, ONE))
        budget = difference(scale(TARGET, ONE), combine(D, scale(5, S), distance_term))
        forms.append(scale(10000, budget))

    if mode == "1":
        left, right = "A", "A"
    else:
        left, right = "B", "C"
    if role == "T":
        claimed = combine(product(ONE, combine(D, scale(3, S), scale(-TARGET, ONE))),
                          endpoint_price(3, left), endpoint_price(4, right))
    else:
        name = left if role == "U" else right
        claimed = difference(product(ONE, D), endpoint_price(3, name))
    if h:
        violations = [scale(-1600000, combine(claimed, product(ONE, gain)))
                      for gain in (S, distance_term)]
    else:
        violations = [scale(-1600000, claimed)]
    return ordered_affine(forms), QUADRATIC + [exact_ints(p) for p in violations]


def transport(case):
    j, step = int(case[0]), case[1]
    first = step == "a"
    forms = [scale(4, difference(D, S)),
             scale(1000, difference(scale(Q(79, 1000), ONE), S)),
             *nearest(3, 0)]
    upper_one = combine(scale(Q(1, 2), d(0, 3)), scale(-1 if first else -2, S),
                        scale(-EPSILON, ONE))
    upper_two = combine(scale(Q(1, 2), difference(d(0, 3), d(j, 4))),
                        scale(-EPSILON if first else 0, ONE))
    forms.extend(scale(10000, difference(upper, D)) for upper in (upper_one, upper_two))
    if first:
        forms.append(scale(-1, d(j, 4)))
    forms.extend(nearest(4, j))
    if j == 0:
        forms.append(difference(d(2, 5), d(1, 5)))
    return ordered_affine(forms), QUADRATIC


def appendix_prices(i):
    return (
        combine(scale(1400, d(0, i)), scale(-300, d(1, 2)), scale(219, ONE)),
        combine(scale(360, ONE), scale(200, combine(d(1, i), d(2, i), scale(-2, d(0, i)))),
                scale(-800, S)),
    )


def appendix(case):
    forms = [scale(4, difference(D, S)), *same_colour(3)]
    if case == "U":
        total = scale(2000, combine(D, scale(2, S)))
        p, q = appendix_prices(3)
        forms.extend((difference(q, total), difference(p, total), *order_side_triangle()))
    else:
        forms.extend(same_colour(4))
        left, right = {"A": (0, 0), "B": (0, 1), "C": (1, 1)}[case]
        total = combine(scale(2000, combine(D, scale(4, S))),
                        appendix_prices(3)[left], appendix_prices(4)[right])
        forms.append(difference(scale(1100, ONE), total))
    return ordered_affine(forms), QUADRATIC


def positive_by_reverse_bareiss(matrix):
    # Reversing coordinate order turns trailing principal minors into leading ones.
    previous = 1
    for k in range(DIM - 1, -1, -1):
        pivot = matrix[k][k]
        if pivot <= 0:
            raise ValueError(f"Non-positive trailing principal minor of size {DIM - k}")
        for i in range(k):
            for j in range(i, k):
                numerator = pivot * matrix[i][j] - matrix[i][k] * matrix[j][k]
                matrix[i][j], remainder = divmod(numerator, previous)
                if remainder:
                    raise ValueError("Non-exact Bareiss division")
        previous = pivot


def add_negative_double(matrix, weight, polynomial):
    # The matrix holds the upper triangle of the quadratic form for -2F.
    for (i, j), a in polynomial.items():
        matrix[i][j] -= weight * a * (2 if i == j else 1)


def check_leaf(rows, weights, affine, quadratic):
    if type(rows) is not list or type(weights) is not list:
        raise ValueError("Invalid leaf lists")
    available = affine + [mass(w) for w in weights]
    matrix = [[0 for _ in range(DIM)] for _ in range(DIM)]
    for row in rows:
        if (type(row) is not list or len(row) not in (2, 3)
                or any(type(n) is not int or n < 0 for n in row) or row[-1] == 0):
            raise ValueError(f"Invalid row {row}")
        if len(row) == 2:
            index, coefficient = row
            polynomial = quadratic[index]
        else:
            i, j, coefficient = row
            polynomial = product(available[i], available[j])
        add_negative_double(matrix, coefficient, polynomial)
    positive_by_reverse_bareiss(matrix)


def split_form(split):
    if type(split) is not list or any(type(n) is not int for n in split):
        raise ValueError("Invalid branch coefficients")
    if len(split) == DIM:
        return {(i,): a for i, a in enumerate(split) if a}
    if len(split) == 4:
        i, j, threshold, denominator = split
        if (i, j) in PAIRS and denominator:
            return combine(scale(denominator, d(i, j)), scale(-threshold, ONE))
    raise ValueError(f"Invalid branch {split}")


def check_tree(node, affine, quadratic):
    leaves = 0
    stack = [(node, affine, "")]
    while stack:
        current, assumptions, path = stack.pop()
        try:
            if type(current) is not list:
                raise ValueError("Node is not a list")
            if len(current) == 2:
                check_leaf(*current, assumptions, quadratic)
                leaves += 1
            elif len(current) == 3:
                form = split_form(current[0])
                stack.append((current[2], assumptions + [scale(-1, form)], path + "-"))
                stack.append((current[1], assumptions + [form], path + "+"))
            else:
                raise ValueError("Invalid node length")
        except (IndexError, ValueError) as error:
            raise ValueError(f"Node {path or 'root'}: {error}") from error
    return leaves


def unique_object(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"Duplicate JSON key {key}")
        result[key] = value
    return result


def read_json(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as source:
        return json.load(source, object_pairs_hook=unique_object)


def verify(filename, cases, systems):
    trees = read_json(Path(__file__).with_name(filename))
    if not isinstance(trees, dict) or set(trees) != set(cases):
        raise ValueError(f"Unexpected or missing cases in {filename}")
    total = 0
    for case in cases:
        count = check_tree(trees[case], *systems(case))
        print(f"{filename} {case} verified {count} leaves", flush=True)
        total += count
    print(f"{filename} verified {total} leaves across {len(cases)} cases")


if __name__ == "__main__":
    verify("transport.json.gz", TRANSPORT_CASES, transport)
    verify("potential11.json.gz", APPENDIX_CASES, appendix)
    verify("conflict.json.gz", CONFLICT_CASES, conflict)
