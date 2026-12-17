#!/usr/bin/env python3
"""Verify exact upper bounds from three-point pseudometrics."""

import json
from fractions import Fraction
from itertools import combinations, permutations
from pathlib import Path


EXPECTED_COUNTS = {7: 10, 8: 44, 9: 175, 10: 1073}
COLOURS = "ABC"
RAINBOW_ASSIGNMENTS = tuple(permutations(COLOURS))
FIRST_ASSIGNMENTS = ("AAC", "ACA", "CAA")


def extend_colouring(triangles, assignment):
    """Find a colouring in which all remaining triangles have three colours."""
    if not triangles:
        return assignment

    index = max(range(len(triangles)),
                key=lambda i: sum(vertex in assignment for vertex in triangles[i]))
    triangle = triangles[index]
    remaining = triangles[:index] + triangles[index + 1:]
    for colours in RAINBOW_ASSIGNMENTS:
        candidate = dict(zip(triangle, colours))
        if all(assignment.get(vertex, colour) == colour for vertex, colour in candidate.items()):
            witness = extend_colouring(remaining, assignment | candidate)
            if witness is not None:
                return witness
    return None


def find_witness(triangles):
    first, *remaining = triangles
    for colours in FIRST_ASSIGNMENTS:
        witness = extend_colouring(remaining, dict(zip(first, colours)))
        if witness is not None:
            return witness
    return None


def colour_distances(t):
    """Build and check the three-point metric using exact fractions."""
    v = Fraction(1, 2) - Fraction(1, t + 1)
    ac = 1 - v * v
    ab = bc = (1 + v) / 2
    distances = {"AA": 0, "BB": 0, "CC": 0, "AB": ab, "AC": ac, "BC": bc}
    sides = (ab, ac, bc)
    longest = max(sides)
    if min(sides) <= 0 or 2 * longest > sum(sides):
        raise ValueError(f"t={t}: the colour distances fail the metric inequalities")
    # Ptolemy's inequality holds on three points because every quadruple
    # repeats a point. The weight inequality follows from the Gram identity
    # 1 - 2*d(a,b) = q[a]*q[b] + d(A,C)*p[a]*p[b], with d(A,C) positive.
    q = {"A": -v, "B": 1, "C": -v}
    p = {"A": 1, "B": 0, "C": -1}
    for pair, distance in distances.items():
        a, b = pair
        if 1 - 2 * distance != q[a] * q[b] + ac * p[a] * p[b]:
            raise ValueError(f"t={t}: the Gram identity fails for {pair}")
    return distances


def verify_witness(triangles, t, distances, target):
    if len(triangles) != t or any(len(set(triangle)) != 3 or len(triangle) != 3
                                  for triangle in triangles):
        raise ValueError(f"expected {t} triples of distinct vertices")
    witness = find_witness(triangles)
    if witness is None:
        raise ValueError("no colouring with AAC on the first triangle and ABC on the others")

    deficit = Fraction(9 * t, 4)
    for index, triangle in enumerate(triangles):
        colours = "".join(sorted(witness[vertex] for vertex in triangle))
        expected = "AAC" if index == 0 else "ABC"
        if colours != expected:
            raise ValueError(f"triangle {index + 1}: expected {expected}, found {colours}")
        deficit -= sum(distances[a + b] for a, b in combinations(colours, 2))
    if deficit != target:
        raise ValueError(f"expected deficit {target}, found {deficit}")


def main():
    for t, expected_count in EXPECTED_COUNTS.items():
        path = Path(__file__).with_name(f"small{t}.json")
        classes = json.loads(path.read_text(encoding="utf-8"))
        if len(classes) != expected_count:
            raise ValueError(f"{path.name}: expected {expected_count} classes, found {len(classes)}")
        distances = colour_distances(t)
        target = Fraction(3, 4) - Fraction(1, t + 1)
        for index, triangles in enumerate(classes, start=1):
            try:
                verify_witness(triangles, t, distances, target)
            except ValueError as error:
                raise ValueError(f"{path.name}, class {index}: {error}") from error
        print(f"t={t}: verified {len(classes)} upper-bound witnesses with deficit {target}")


if __name__ == "__main__":
    main()
