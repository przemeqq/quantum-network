"""Verify the five-point support reduction and 44 integer identities."""

import json
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path

LABELS = "01234"
EDGES = tuple(combinations(LABELS, 2))
TRIPLES = tuple("".join(triple) for triple in combinations(LABELS, 3))
PERMUTATIONS = tuple(permutations(LABELS))
COUNTS = range(7, 11)

# The first three entries are retained images. Repeat the fourth as needed.
CASES = (
    "012 013 023 012",
    "012 013 023 014",
    "012 013 023 123",
    "012 013 023 124",
    "012 013 234 012",
    "012 013 234 014",
    "012 013 234 023",
    "012 013 234 024",
    "012 013 234 234",
    "012 013 334 012",
    "012 034 334 012",
)


def relabel(permutation, triple):
    return "".join(sorted(permutation[int(label)] for label in triple))


def verify_supports():
    """Find three distinct retained types in every noncolourable support."""
    colourable = [
        frozenset(triple for triple in TRIPLES if
                  len({colour[int(label)] for label in triple}) == 3)
        for colour in product(range(3), repeat=len(LABELS))
    ]
    retained_by_maximum = {triple: set() for triple in TRIPLES}
    for case in CASES[:9]:
        for permutation in PERMUTATIONS:
            a, b, c, maximum = (relabel(permutation, triple) for triple in case.split())
            retained = frozenset((a, b, c))
            if len(retained) != 3:
                raise ValueError(f"Retained types must be distinct: {case}")
            retained_by_maximum[maximum].add(retained)

    for size in range(len(TRIPLES) + 1):
        for selection in combinations(TRIPLES, size):
            support = frozenset(selection)
            if any(support <= allowed for allowed in colourable):
                continue
            # The check works for every Q, including those outside the support.
            for maximum, choices in retained_by_maximum.items():
                if not any(retained <= support for retained in choices):
                    raise ValueError(f"Uncovered support {selection} with Q={maximum}")


def parse_factor(code):
    """Decode an affine form nonnegative for every admissible distance array."""
    if not isinstance(code, str) or not code:
        raise ValueError(f"Invalid affine form: {code!r}")
    if code == "1":
        return lambda distance: 1
    kind, body = code[0], code[1:]
    if kind == "m":
        masses = tuple(int(value) for value in body.split(","))
        if len(masses) != len(LABELS) or min(masses) < 0:
            raise ValueError(f"Invalid masses: {code}")
        pairs = [(i, j, masses[int(i)] * masses[int(j)]) for i, j in EDGES]
        total_squared = sum(masses) ** 2
        return lambda distance: total_squared - 4 * sum(
            weight * distance(i, j) for i, j, weight in pairs
        )
    if kind in {"d", "u"} and len(body) == 2 and all(label in LABELS for label in body):
        i, j = body
        if kind == "d":
            return lambda distance: distance(i, j)
        return lambda distance: 1 - distance(i, j)
    if kind == "t" and len(body) == 3 and all(label in LABELS for label in body):
        i, j, k = body
        return lambda distance: distance(i, j) + distance(i, k) - distance(j, k)
    raise ValueError(f"Invalid affine form: {code}")


def parse_term(code):
    if isinstance(code, list) and len(code) == 2:
        left, right = (parse_factor(factor) for factor in code)
        return lambda distance: left(distance) * right(distance)
    if (isinstance(code, str) and len(code) == 5 and code[0] == "p"
            and all(label in LABELS for label in code[1:])):
        i, j, k, l = code[1:]
        return lambda distance: (
            distance(i, k) * distance(j, l) + distance(i, l) * distance(j, k)
            - distance(i, j) * distance(k, l)
        )
    raise ValueError(f"Invalid certificate term: {code!r}")


def evaluation_points():
    """The origin, e_i, 2e_i and e_i+e_j determine a quadratic polynomial."""
    yield [0] * len(EDGES)
    for i in range(len(EDGES)):
        point = [0] * len(EDGES)
        point[i] = 1
        yield point
    for i, j in combinations_with_replacement(range(len(EDGES)), 2):
        point = [0] * len(EDGES)
        point[i] += 1
        point[j] += 1
        yield point


def verify_identity(t, index, certificate):
    a, b, c, maximum = CASES[index].split()
    retained = sorted((a, b, c))
    symmetries = [
        permutation for permutation in PERMUTATIONS
        if relabel(permutation, maximum) == maximum
        and sorted(relabel(permutation, triple) for triple in retained) == retained
    ]
    denominator, rows = certificate
    if type(denominator) is not int or denominator <= 0 or not rows:
        raise ValueError(f"Invalid certificate for t={t}, case={index}")
    terms = []
    for code, weight in rows:
        if type(weight) is not int or weight <= 0:
            raise ValueError(f"Invalid term weight for t={t}, case={index}")
        terms.append((parse_term(code), weight))

    images = retained + [maximum] * (t - 3)
    perimeter_edges = [edge for image in images for edge in combinations(image, 2)]
    for point in evaluation_points():
        distances = dict(zip(EDGES, point))
        distances.update({(j, i): distances[i, j] for i, j in EDGES})
        distances.update({(i, i): 0 for i in LABELS})
        perimeter = sum(distances[edge] for edge in perimeter_edges)
        lhs = denominator * len(symmetries) * ((3 * t + 1) ** 2 - 4 * (t + 1) * perimeter)
        rhs = 0
        for permutation in symmetries:
            def distance(i, j):
                return distances[permutation[int(i)], permutation[int(j)]]

            rhs += sum(weight * term(distance) for term, weight in terms)
        if lhs != rhs:
            raise ValueError(f"Identity failed for t={t}, case={index}, point={point}")


def main():
    certificates = json.loads(Path(__file__).with_name("five.json").read_text(encoding="utf-8"))
    expected = {f"{t}_{index}" for t in COUNTS for index in range(len(CASES))}
    if certificates.keys() != expected:
        raise ValueError("Certificate keys do not match the triangle counts and cases")
    verify_supports()
    print(f"Checked all {2 ** len(TRIPLES)} supports of distinct triangle types.")
    for t in COUNTS:
        for index in range(len(CASES)):
            verify_identity(t, index, certificates[f"{t}_{index}"])
        print(f"t = {t}: verified {len(CASES)} exact identities.")


if __name__ == "__main__":
    main()
