"""Verify the finite pentagon blocking certificates from Supplement C."""

import gzip
import json
from collections import Counter

from blocks_cases import (
    ONE_WITNESS, THREE_PENTAGONS, check_group_balance, five_edge_cases, five_edge_path,
    group_cases, one_witness, split_group, three_edge_cases, three_edge_path, three_pentagons,
)
from trees import DATA, unique_mapping
from trees_blocking import require


def verify_dataset(file, counts, cases, make_model, expected_leaves):
    path = DATA / file
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as source:
        trees = json.load(source, object_pairs_hook=unique_mapping)
    expected = {(case if count == 3 else f"{case}_{count}"): (case, count)
                for count in counts for case in cases(count)}
    require(set(trees) == set(expected), f"incorrect root set for {file}")
    methods = Counter()
    for key, (case, count) in sorted(expected.items()):
        model = make_model(case, count)
        try:
            methods.update(model.check_tree(trees[key]))
        except ValueError as exc:
            raise ValueError(f"{file} {key}: {exc}") from exc
    require(methods.total() == expected_leaves, f"{file}: expected {expected_leaves} leaves, got {methods.total()}")
    print(f"{file}: {len(trees)} trees, {methods.total()} exact witnesses ({dict(methods)})", flush=True)


def main():
    verify_dataset("027-trzy-pieciokaty/certyfikat.json", (3,), lambda _: THREE_PENTAGONS, three_pentagons, 108)
    for name, counts, leaves in (("cztery", (4,), 218), ("piec", (5,), 1251), ("od-szesciu", range(6, 27), 1702)):
        verify_dataset(f"034-sciezka-trzy/{name}.json.gz", counts, three_edge_cases, three_edge_path, leaves)
    verify_dataset("037-oplaty/certyfikat.json.gz", range(6, 27), lambda _: ONE_WITNESS, one_witness, 255)
    verify_dataset("039-podzial/certyfikat.json.gz", (8, 9), group_cases, split_group, 1302)
    print(f"039-podzial: {check_group_balance()} witness allocations with nonnegative balance", flush=True)
    for name, counts, leaves in (("piec", (5,), 337), ("zewnetrzne", range(6, 10), 1203)):
        verify_dataset(f"041-piec-krawedzi/{name}.json.gz", counts, five_edge_cases, five_edge_path, leaves)


if __name__ == "__main__":
    main()
