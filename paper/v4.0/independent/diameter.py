"""Independent exact verifier for the finite diameter certificates."""

import json
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path


DATA = Path(__file__).resolve().parents[1] / "data"


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def kappa(s):
    return s**2 / (1 - s**2)


def excess_bound(k, s):
    return (s * (1 + s) + (k - 1) * (2 * s - Q(1, 2))**2) / (1 - s**2)


def monochrome_bound(ratio, edge):
    return (4 + Q(25, 4) * ratio - edge)**2 / 18


def colour_cases(length):
    for distance in range(1, length // 2 + 1):
        for code in range(1 << (length - 1)):
            colours = (0, *(int(bit) for bit in f"{code:0{length - 1}b}"))
            if colours[distance] != 1:
                continue
            same = {frozenset((i, (i + 1) % length)) for i in range(length)
                    if colours[i] == colours[(i + 1) % length]}
            if len(same) != 1:
                if length != 7 or len(same) != 3 or any({0, distance} & edge for edge in same):
                    continue
            reflected = tuple(1 - colours[(distance - i) % length] for i in range(length))
            if colours <= reflected:
                label = f"{distance}-" + "".join(map(str, colours))
                yield label, distance, colours


def short_rows(k, distance, colours, lo, hi):
    """Produce the affine inequalities in the JSON index order, with RHS zero."""
    length = len(colours)
    pairs = tuple(combinations(range(length), 2))
    pair_index = {frozenset(edge): i for i, edge in enumerate(pairs)}
    ratio, constant = len(pairs), len(pairs) + 1

    def position(i, j):
        return pair_index[frozenset((i, j))]

    def mass(weights):
        require(len(weights) == length and all(type(w) is int and w >= 0 for w in weights),
                "invalid mass vector")
        cap = -sum(weights)**2
        return {ratio: cap, constant: cap} | {
            i: 4 * weights[a] * weights[b] for i, (a, b) in enumerate(pairs)
            if weights[a] and weights[b]
        }

    edge_positions = ([position(i, (i + 1) % length) for i in range(length)] if k < 5
                      else [position(i, i + 1) for i in range(2, 7)])
    rows = []
    for j in range(5):
        s = lo + (hi - lo) * j / 4
        # Differentiate E_k(s), then divide by the derivative of kappa(s).
        numerator = s * (1 + s) + (k - 1) * (2 * s - Q(1, 2))**2
        derivative = 1 + 2 * s + 4 * (k - 1) * (2 * s - Q(1, 2))
        slope = derivative * (1 - s**2) / (2 * s) + numerator
        intercept = excess_bound(k, s) - slope * kappa(s)
        rows.append(dict.fromkeys(edge_positions, -1) | {
            ratio: slope, constant: intercept + len(edge_positions) - 1,
        })
    rows.append({constant: 1, position(0, distance): -1})
    for triple in combinations(range(length), 3):
        edges = [position(*pair) for pair in combinations(triple, 2)]
        for edge in edges:
            rows.append(dict.fromkeys(edges, -1) | {edge: 1})
    for i, colour in enumerate(colours):
        if i in (0, distance):
            continue
        endpoints = [position(i, 0), position(i, distance)]
        rows.append({endpoints[colour]: 1, endpoints[1 - colour]: -1})
        distances = dict.fromkeys(endpoints, 1)
        rows.append(distances | {constant: -1 / (1 - hi)})
        for s in (lo, (lo + hi) / 2, hi):
            parameter = 1 / (2 * s)
            rows.append(distances | {
                constant: -1 - 1 / (4 * parameter),
                ratio: -parameter - 1 - 1 / (4 * parameter),
            })
    for code in range(1 << length):
        if code.bit_count() >= 3:
            rows.append(mass([int(bit) for bit in f"{code:0{length}b}"]))

    # The format numbers the three opposing-edge matchings cyclically for each quadruple.
    opposing = []
    for quadruple in combinations(range(length), 4):
        anchor, *others = quadruple
        for partner in others:
            pair = tuple(v for v in others if v != partner)
            opposing.append((position(anchor, partner), position(*pair)))

    def decode(tag, box):
        if type(tag) is list:
            return mass(tag)
        require(type(tag) is int and 0 <= tag < len(rows) + 8 * len(opposing),
                "invalid inequality index")
        if tag < len(rows):
            return rows[tag]
        mask, matching = divmod(tag - len(rows), len(opposing))
        result = defaultdict(int)
        for offset in range(3):
            matching_index = matching - matching % 3 + (matching + offset) % 3
            a, b = opposing[matching_index]
            upper = (mask >> (2 - offset)) & 1
            subtracted = offset != 0
            # Same-side corners support the LHS product from below, and
            # opposite corners support the RHS product from above.
            u = box[a][upper ^ subtracted]
            v = box[b][upper]
            sign = -1 if subtracted else 1
            result[a] += sign * v
            result[b] += sign * u
            result[constant] -= sign * u * v
        return result

    return ratio, decode


def verify_short_tree(tree, k, distance, colours, lo, hi):
    variable_count, row = short_rows(k, distance, colours, lo, hi)
    initial = ((Q(0), Q(1)),) * variable_count + ((kappa(lo), kappa(hi)), (Q(1), Q(1)))
    pending = [(tree, initial, "")]
    leaves = 0
    while pending:
        node, box, steps = pending.pop()
        require(type(node) is list and node, f"invalid tree node at {steps}")
        if type(node[0]) is int:
            require(len(node) == 3 and 0 <= node[0] < variable_count, f"invalid split at {steps}")
            axis, low, high = node
            a, b = box[axis]
            midpoint = (a + b) / 2
            pending.append((high, box[:axis] + ((midpoint, b),) + box[axis + 1:], steps + "R"))
            pending.append((low, box[:axis] + ((a, midpoint),) + box[axis + 1:], steps + "L"))
            continue
        coefficients = defaultdict(int)
        for tag, multiplier in node:
            require(type(multiplier) is int and multiplier > 0, f"invalid multiplier at {steps}")
            for i, coefficient in row(tag, box).items():
                coefficients[i] += multiplier * coefficient
        # The value at the centre minus the sum of absolute directional variations.
        twice_minimum = sum(c * (a + b) - abs(c) * (b - a)
                            for i, c in coefficients.items() for a, b in (box[i],))
        require(twice_minimum > 0, f"k={k}, d={distance}, colours={colours}, branch {steps}: nonpositive slack")
        leaves += 1
    return leaves


def unique_keys(entries):
    result = dict(entries)
    require(len(entries) == len(result), "duplicate JSON key")
    return result


def check_short():
    path = DATA / "066-krotkie" / "certyfikat.json"
    forest = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
    for k, start, end, tree_count, leaf_count in (
        (3, 327, 382, 8, 64), (4, 327, 402, 10, 200), (5, 360, 389, 1, 105),
    ):
        for tick in range(start, end):
            a, b = Q(tick, 1000), Q(tick + 1, 1000)
            lower = excess_bound(k, a)
            if lower >= 1:
                continue
            cut = (2 + lower) / 3
            if k == 3:
                cut = min((4 + lower) / 5, (2 + lower - 1 / (2 * (1 - b))) / 2)
            require(0 < cut < 1 and monochrome_bound(kappa(b), cut) < cut,
                    f"monochromatic edge cutoff for k={k} at s={a}")
        cases = (list(colour_cases(2 * k + 1)) if k < 5
                 else [("path", 1, (0, 1, 0, 1, 0, 0, 1, 0))])
        require(len(cases) == tree_count, f"unexpected colour count for k={k}")
        leaves = sum(verify_short_tree(forest.pop(label), k, distance, colours,
                                       Q(start, 1000), Q(end, 1000))
                     for label, distance, colours in cases)
        require(leaves == leaf_count, f"unexpected leaf count for k={k}")
        print(f"066 k={k}: {tree_count} trees, {leaves} leaves")
    require(not forest, "unexpected trees in 066")


if __name__ == "__main__":
    from diameter_packing import check_packing
    from diameter_ranges import check_extended, check_further, check_high

    check_short()
    check_high()
    check_further()
    verified = check_extended(DATA, monochrome_bound)
    check_packing(verified, excess_bound)
