#!/usr/bin/env python3
"""Verify the six-point path-potential certificates with exact integer arithmetic."""

import gzip
import json
from pathlib import Path

from verify_uniform import UNIT, base_inequalities, d, linear, loss, replay


EXPECTED_LEAVES = {"0a": 2, "1a": 4, "0b": 6, "1b": 11}


def path_inequalities(case):
    """Build the non-negative slacks in certificate order."""
    nearest, step = case
    j = int(nearest)
    first_step = step == "a"
    forms, quadratics = base_inequalities()

    # Slots 0,1,2 form the reference triangle R. Slots 3,4,5 are x,y,z in Q.
    # Here s and t are four times the deficits of R and Q, respectively.
    s, t = loss(0, 1, 2), loss(3, 4, 5)
    forms.extend((
        linear((1, t), (-1, s)),  # R has minimum deficit.
        linear((79, UNIT), (-250, s)),  # The deficit of R is at most 79/1000.
        linear((1, d(1, 3)), (-1, d(0, 3))),  # Slot 0 is nearest to x.
        linear((1, d(2, 3)), (-1, d(0, 3))),
    ))

    # G(u) = max(deficit(R), distance to R / 2 - deficit(R) - 1/10000).
    # A failed step implies both slacks. For the first step, d(j,4) = 0
    # and the second upper bound follows from the first by deficit(R) >= 0.
    forms.extend((
        linear((5000, d(0, 3)), (-2500 if first_step else -5000, s),
               (-2500, t), (-1, UNIT)),
        linear((5000, d(0, 3)), (-5000, d(j, 4)), (-2500, t),
               (-1 if first_step else 0, UNIT)),
    ))
    if first_step:
        forms.append(linear((-1, d(j, 4))))  # y starts at slot j of R.
    for k in range(3):
        if k != j:
            forms.append(linear((1, d(k, 4)), (-1, d(j, 4))))  # j is nearest to y.
    if j == 0:
        # If x and y share a nearest slot, order the other slots by distance to z.
        forms.append(linear((1, d(2, 5)), (-1, d(1, 5))))
    return forms, quadratics


def main():
    path = Path(__file__).with_name("transport.json.gz")
    with gzip.open(path, "rt", encoding="utf-8") as source:
        trees = json.load(source)
    if set(trees) != set(EXPECTED_LEAVES):
        raise ValueError(f"Expected certificate trees 0a, 1a, 0b and 1b in {path.name}")
    for case, expected in EXPECTED_LEAVES.items():
        leaves = replay(trees[case], *path_inequalities(case))
        if leaves != expected:
            raise ValueError(f"{path.name} {case}: expected {expected} leaves, got {leaves}")
        print(f"{path.name} {case}: verified {leaves} leaves")


if __name__ == "__main__":
    main()
