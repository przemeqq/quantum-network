"""Independently verify the 060, 064 and 070 published weight certificates."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product

from support_tangent import INTERVALS, LOW_HEIGHT, TangentRows, check_constants
from trees import read_certificate, require
from trees_blocking import Form
from trees_selection import variable


MODES = ("dd", "dj", "dy", "dy1", "jj", "jy", "yy", "both")
OMITTED = {0, 4, 8, 9, 11, 12, 31}
# Register from the file format for the mirrored witness. The omitted
# coordinates can be reused by lengths, heights and losses from that witness.
MIRROR = {1: 2, 2: 1, 3: 0, 5: 6, 6: 5, 7: 4, 22: 8, 23: 9,
          24: 11, 25: 12, 26: 16, 29: 31, 10: 17, 17: 10, 13: 20,
          20: 13, 14: 21, 21: 14}
SHARED = {22: 1, 23: 5, 26: 15}


class CombinedRows:
    """Identify the common pair and keep separate coordinates for its witnesses."""

    def __init__(self, mode, n, height):
        self.shared = mode == "both"
        self.length_upper = (1 + height) / 2
        roles = "j" if self.shared else mode
        self.models = tuple(TangentRows("d" + role, n, height, include_two_transfers=False)
                            for role in roles)
        self.initial_rows = tuple(self.identify(None))
        d, m, e0, e1, e2 = (variable(i) for i in (32, 35, 31, 30, 29))
        self.objective = (e1 + e2 - m - (n - 2) * d if self.shared
                          else e0 + e1 + e2 - 2 * m - (n - 3) * d)

    def identify(self, box):
        for j, model in enumerate(self.models):
            if box is None:
                rows = model.initial_rows
            elif j == 0:
                rows = model.localized_rows(box)
            else:
                rows = model.localized_rows(tuple(box[MIRROR.get(i, i)] for i in range(4)))
            for row in rows:
                if OMITTED.intersection(row.coefficients):
                    continue
                if j == 0 and not self.shared:
                    yield row
                    continue
                index_map = MIRROR if j else SHARED
                coefficients = defaultdict(int)
                for key, coefficient in row.coefficients.items():
                    if self.shared and key == 26:
                        coefficient = Q(coefficient, 2)
                    coefficients[index_map.get(key, key)] += coefficient
                yield Form(coefficients, row.constant)

    def localized_rows(self, box):
        return self.identify(box)

    def clear_cache(self):
        for model in self.models:
            model.clear_cache()


def verify_leaf(records, model, box):
    require(type(records) is list and records, "empty weight list")
    catalog = model.initial_rows + tuple(model.localized_rows(box))
    residual = defaultdict(int)
    model.objective.accumulate(residual, 1)
    used = set()
    for entry in records:
        require(type(entry) is list and len(entry) == 3 and all(type(x) is int for x in entry),
                "invalid rational weight")
        index, numerator, denominator = entry
        require(0 <= index < len(catalog) and index not in used
                and numerator > 0 and denominator > 0, f"invalid row or multiplier {entry}")
        used.add(index)
        catalog[index].accumulate(residual, -Q(numerator, denominator))
    positive = {key: value for key, value in residual.items() if value > 0}
    require(not positive, f"positive residual coefficients {positive}; box {box}")
    return len(records)


def verify_tree(root, model):
    """Traverse both closed children of each midpoint split."""
    stack = [(root, ((Q(0), model.length_upper),) * 4)]
    leaves = weights = 0
    while stack:
        node, box = stack.pop()
        require(type(node) is list and node and type(node[0]) is int, "invalid node")
        position = node[0]
        if position == -1:
            require(len(node) == 2, "invalid leaf")
            weights += verify_leaf(node[1], model, box)
            leaves += 1
        else:
            require(len(node) == 3 and 0 <= position < len(box), "invalid split")
            low, high = box[position]
            split = (low + high) / 2
            for child, interval in zip(node[1:], ((low, split), (split, high))):
                stack.append((child, box[:position] + (interval,) + box[position + 1:]))
    return leaves, weights


def verify_tangent(path, counts, expected_leaves, suffix=""):
    data = read_certificate(path)
    cases = {
        f"{mode}_{n}_{int(height * 1000)}{suffix}": (mode, n, height)
        for n in counts for mode, height in product(MODES, (LOW_HEIGHT, INTERVALS[n][2]))
    }
    require(set(data) == set(cases), f"{path}: missing or extra root configurations")
    leaves = weights = 0
    for name, (mode, n, height) in cases.items():
        model_class = TangentRows if mode.startswith("d") else CombinedRows
        model = model_class(mode, n, height)
        try:
            a, b = verify_tree(data[name], model)
        except ValueError as exc:
            raise ValueError(f"{name}: {exc}") from exc
        finally:
            model.clear_cache()
        leaves += a
        weights += b
    require(leaves == expected_leaves, f"{path}: expected {expected_leaves} leaves, found {leaves}")
    print(f"{path[:3]}: {len(cases)} trees, {leaves} exact witnesses, {weights} rational weights")


def main():
    check_constants()
    verify_tangent("060-piec-ciagle/wagi.json.gz", (9, 11, 17), 608)
    verify_tangent("064-piec-styczna/wagi.json.gz", (6, 7), 1490, "_inside")
    from support_070 import main as verify_prices

    verify_prices()


if __name__ == "__main__":
    main()
