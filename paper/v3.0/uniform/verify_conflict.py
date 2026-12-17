#!/usr/bin/env python3
"""Check the nine local inequalities for a path ending at a colour conflict."""

import gzip
from itertools import combinations_with_replacement
import json
from pathlib import Path

from verify_uniform import UNIT, base_inequalities, d, linear, loss, quadratic, replay


# The endpoint triangle uses A in case 1. Case 2 uses B and C. Each row gives
# coefficients in the order (upper triangle of the 5-vector, then of the
# 2-vector), with no factor of two on mixed terms. The denominator is 100000.
A = (-720, -77437, 15156, -186793, -96927, -113055, -207932, 0, 111647,
     51554, 320112, 174738, -170075, 0, 0, 39185, -27365, 16130)
B = (-538, -127941, 28695, -149360, -80659, 412878, -145477, 0, 0,
     41098, 358760, 127597, 0, 0, 0, 39790, -30291, 24946)
C = (-248, 45300, 25660, -120061, -61100, 256424, -347440, 0, 0,
     15420, 0, 89549, -242139, 0, -45992, 7413, 22244, -2842)

# T has the conflict. U is the uncharged side triangle. V carries the
# path contribution in case 2. A nonzero third digit is the local slot
# of the endpoint. The fourth digit is a nearest reference slot.
CASES = ("1U00", "1T30", "1T31", "1T50", "1T51",
         "2U00", "2V40", "2V41", "2T00")


def potential(coefficients, i, sign):
    """Terms of sign * 1600000 * P(i). Both input vectors are scaled by 4."""
    a = [linear((4, UNIT)), loss(0, 1, 2), linear((4, d(0, i))),
         linear((2, d(1, i)), (2, d(2, i)), (-3, UNIT)),
         linear((4, d(1, 2)), (-3, UNIT))]
    b = [linear((4, d(1, i)), (-4, d(2, i))),
         linear((4, d(0, 1)), (-4, d(0, 2)))]
    pairs = [p for v in (a, b) for p in combinations_with_replacement(v, 2)]
    return [(sign * c, u, v) for c, (u, v) in zip(coefficients, pairs, strict=True)]


def inequalities(case):
    mode, role, h, j = case
    h, j = int(h), int(j)
    forms, tests = base_inequalities()
    s, t = loss(0, 1, 2), loss(3, 4, 5)  # Four times the respective deficits.
    forms.extend((linear((1, t), (-1, s)),
                  linear((11, UNIT), (-5, t), (-30, s))))
    for i in ((3, 4) if role == "T" else (3,)):
        for k in (1, 2):
            forms.append(linear((2, d(i, k)), (-2, d(i, 0)),
                                (1, d(1, 2)), (-1, d(0, 3 - k))))

    if role == "U":
        for u, v in ((1, 5), (2, 4), (2, 5)):
            forms.append(linear((1, d(u, v)), (-1, d(1, 4))))
    elif j == 0:
        forms.append(linear((1, d(2, 3)), (-1, d(1, 3))))
    if h == 5:  # Both conflict vertices use A, so their order is free.
        forms.append(linear((1, d(0, 4)), (-1, d(0, 3))))
    if h:
        for k in range(3):
            if k != j:
                forms.append(linear((1, d(k, h)), (-1, d(j, h))))
        # delta_Q + 5*s_actual + G(h) <= 11/20.
        forms.append(linear((5501, UNIT), (-2500, t), (-10000, s),
                            (-5000, d(j, h))))

    # Add the negation of the claimed strict bound, scaled by 1600000.
    left, right = (A, A) if mode == "1" else (B, C)
    terms = [(-400000, UNIT, t)]
    if role == "T":
        terms.extend([(880000, UNIT, UNIT), (-1200000, UNIT, s)])
        terms.extend(potential(left, 3, -1))
        terms.extend(potential(right, 4, -1))
    else:
        terms.extend(potential(left if role == "U" else right, 3, 1))

    if h:
        # Subtract each of the two arguments of max in G(h).
        tests.append(quadratic(*terms, (-400000, UNIT, s)))
        tests.append(quadratic(*terms, (-800000, UNIT, d(j, h)),
                               (400000, UNIT, s), (160, UNIT, UNIT)))
    else:
        tests.append(quadratic(*terms))
    return forms, tests


def main():
    path = Path(__file__).with_name("conflict.json.gz")
    with gzip.open(path, "rt", encoding="utf-8") as source:
        trees = json.load(source)
    if set(trees) != set(CASES):
        raise ValueError("Missing or unexpected local inequality")
    total = 0
    for case in CASES:
        count = replay(trees[case], *inequalities(case))
        print(f"{case} verified {count} leaves")
        total += count
    print(f"Verified {total} conflict leaves")


if __name__ == "__main__":
    main()
