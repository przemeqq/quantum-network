"""Sprawdza opłaty na pojedynczym cyklu z zewnętrzną blokadą."""
import gzip
import json
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path


ROOT = Path(__file__).resolve().parent
VERIFY = run_path(str(ROOT.parent / "031-blokady" / "sprawdz.py"))["verify"]


def shape(key):
    kind, bit = key.split("_")
    assert kind in ("j", "y") and bit in ("0", "1")
    i = int(bit)
    colors = {0: 0, 1: 0, 2: 1, 3: 0, 4: 1}
    return [(0, 2, 3, 4, 1)], colors, [(i, 1-i)], [i]


def target(key, a, b):
    point = {"j": 2, "y": 3}[key.split("_")[0]]

    def objective(cycles, unit, coeff, d, t, ell, h, premium, excess, L):
        excess(cycles[0], unit)
        premium(L, -unit)
        t(point, a * unit)
        h(point, b * unit)

    return objective


def price(count):
    return Q(1, 2), Q(7, 20) if count in (6, 7) else Q(1, 4)


def cases():
    for count in range(6, 27):
        for key in ("j_0", "j_1", "y_0"):
            yield key, count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O.")
    with gzip.open(ROOT / "certyfikat.json.gz", "rt", encoding="utf-8") as file:
        trees = json.load(file)
    assert set(trees) == {f"{key}_{t}" for key, t in cases()}
    total = Counter()
    for key, t in cases():
        total.update(VERIFY(key, t, trees[f"{key}_{t}"], shape, target(key, *price(t))))
    print(f"OK. {len(trees)} drzew, {total.total()} liści. {dict(total)}")
