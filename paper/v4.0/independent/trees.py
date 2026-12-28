"""Independent checks for the 031 and 043 pentagon tree data."""

import gzip
import json
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path

from trees_blocking import BlockingModel, CASES
from trees_selection import SelectionModel


DATA = Path(__file__).resolve().parents[1] / "data"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_mapping(items):
    result = dict(items)
    require(len(result) == len(items), "duplicate JSON object key")
    return result


def read_certificate(file):
    with gzip.open(DATA / file, "rt", encoding="utf-8") as source:
        return json.load(source, object_pairs_hook=unique_mapping)


def check_blocking():
    trees = read_certificate("031-blokady/certyfikat.json.gz")
    expected = {(case, t) for case, t in product(CASES, range(4, 27))}
    require(set(trees) == {f"{case}_{t}" for case, t in expected}, "031 root cases")
    methods = Counter()
    nine_methods = Counter()
    for case, t in sorted(expected):
        key = f"{case}_{t}"
        model = BlockingModel(case, t)
        try:
            results = Counter(model.check_tree(trees[key]))
        except ValueError as exc:
            raise ValueError(f"{key}: {exc}") from exc
        methods.update(results)
        if t == 9:
            nine_methods.update(results)
    require(nine_methods.total() == 150, f"031 t=9 leaves: {nine_methods}")
    require(methods.total() == 2241, f"031 total leaves: {methods}")
    print(f"031: {methods.total()} exact witnesses in {len(trees)} trees ({dict(methods)})")
    print(f"031 t=9: {nine_methods.total()} exact witnesses in 8 trees ({dict(nine_methods)})")


def check_indexed_tree(root, model):
    """Cover the initial box by closed midpoint splits and check every dual."""
    upper = model.length_upper
    pending = [(root, ((Fraction(0), upper),) * 4, Fraction(1))]
    covered_volume = Fraction(0)
    methods = Counter()
    rows = 0
    while pending:
        node, box, volume = pending.pop()
        require(type(node) is list and node and type(node[0]) is int, "invalid node")
        coordinate = node[0]
        if coordinate == -1:
            require(len(node) == 2 and type(node[1]) is list and node[1], "invalid leaf")
            indexes = set()
            for entry in node[1]:
                require(type(entry) is list and len(entry) == 2, "invalid weighted row")
                index, weight = entry
                require(type(index) is int and index >= 0, "invalid row index")
                require(index not in indexes, "repeated row index")
                require(type(weight) is int and weight > 0, "invalid weight")
                indexes.add(index)
            methods[model.verify_dual(node[1], box)] += 1
            rows += len(indexes)
            covered_volume += volume
            continue
        require(len(node) == 3 and 0 <= coordinate < len(box), "invalid split")
        low, high = box[coordinate]
        midpoint = (low + high) / 2
        for subtree, interval in zip(node[1:], ((low, midpoint), (midpoint, high))):
            child_box = box[:coordinate] + (interval,) + box[coordinate + 1:]
            pending.append((subtree, child_box, volume / 2))
    require(covered_volume == 1, "incomplete box coverage")
    return methods, rows


def check_selection():
    trees = read_certificate("043-wybor/wagi9.json.gz")
    expected = {
        f"{case}_9_{start}_{h}": (case, start, end, Fraction(h, 1000))
        for case, (start, end), h in product(
            ("dd", "dj", "dy", "dy1"), ((0, 300), (300, 340), (340, 500)), (226, 330)
        )
    }
    require(set(trees) == set(expected), "043 t=9 root cases")
    methods = Counter()
    rows = 0
    for name, parameters in expected.items():
        model = SelectionModel(*parameters)
        try:
            tree_methods, row_count = check_indexed_tree(trees[name], model)
        except ValueError as exc:
            raise ValueError(f"{name}: {exc}") from exc
        finally:
            model.clear_cache()
        methods.update(tree_methods)
        rows += row_count
    leaves = methods.total()
    require(leaves == 9614, f"043 t=9 leaves: {leaves}")
    print(f"043 t=9: {len(trees)} trees, {leaves} exact witnesses, {rows} weights ({dict(methods)})")


if __name__ == "__main__":
    check_blocking()
    check_selection()
