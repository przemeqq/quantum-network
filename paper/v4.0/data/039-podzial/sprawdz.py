"""Sprawdza podział długiej ścieżki na grupy i ich oszacowania."""

import gzip
import json
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parent
BASE = run_path(str(ROOT.parent / "031-blokady" / "sprawdz.py"))
TYPES = ("j", "y", "jj", "plain", "A", "B", "l", "lr", "lA", "lB", "lC")
FEES = {  # Współczynnik przy delta w celu, w dziesiątych.
    "j": -1, "y": -1, "jj": -5, "plain": 5, "A": 3, "B": 3,
    "l": 0, "lr": 0, "lA": -4, "lB": -4, "lC": -2,
}


def cases():
    for kind in TYPES:
        for bit in ("0",) if kind in ("y", "jj", "plain", "A") else ("0", "1"):
            yield kind + "_" + bit


def shape(key):
    kind, bit = key.split("_")
    i = int(bit)
    if kind in ("j", "y", "jj"):
        cycles = [(0, 2, 3, 4, 1)]
        colors = [0, 0, 1, 0, 1]
    elif kind.startswith("l"):
        # 2 jest końcem całej ścieżki. Ostatnie dwa punkty tworzą półcykl przy 1.
        cycles = [(0, 4, 3, 5, 1), (0, 7, 6, 8, 2)]
        colors = [0, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1]
    else:
        cycles = [(0, 3, 2, 4, 1)]
        colors = [0, 0, 0, 1, 1, 0, 1, 0, 1]
    return cycles, dict(enumerate(colors)), [(i, 1-i)], [i]


def target(key):
    kind = key.split("_")[0]
    p = len(shape(key)[1])

    def objective(cycles, unit, coeff, d, t, ell, h, premium, excess, L):
        assert unit % 40 == 0

        def part(v, j, y):
            d(v, j, unit)
            d(j, y, unit)
            ell(v, unit)
            d(p, p+1, -2*unit)

        def price(v, sign=1, second=False):
            assert sign in (-1, 1)
            a, b = (20, 2) if second else (14, 5)
            t(v, sign*a*(unit//20))
            h(v, sign*b*(unit//20))

        def half_price(v):
            t(v, 14*(unit//40))
            h(v, 5*(unit//40))

        for cycle in cycles:
            excess(cycle, unit)
        coeff[BASE["DELTA"]] += FEES[kind]*(unit//10)
        if kind in ("j", "y", "jj"):
            premium(L, -unit)
            price(3 if kind == "y" else 2)
            if kind == "jj":
                price(4, second=True)
        else:
            premium(L, -2*unit)
            if kind.startswith("l"):
                part(1, 10, 9)
                price(2, -1, kind == "lr")
                if kind in ("lA", "lB"):
                    price(3 if kind == "lA" else 6)
                if kind == "lC":
                    half_price(9)
            else:
                part(0, 6, 5)
                part(1, 8, 7)
                if kind == "A":
                    price(2)
                if kind == "B":
                    half_price(5)

    return objective


def check_groups(t):
    """Wylicza zewnętrzne położenia świadków i sprawdza saldo w 1/10 delta."""
    count = 0
    for m in range(7, t, 2):
        k = (m-1)//2
        # Oba końce na wspólnym cyklu lub na dwóch osobnych cyklach.
        for same in (True, False):
            if not same and m+2 > t:
                continue
            fee = FEES["jj"] if same else 2*FEES["j"]
            fee += FEES["l"] + FEES["lr" if same else "l"]
            assert fee + (k-2)*FEES["plain"] >= 0
            count += 1
        # Pierwszy koniec na ścieżce, drugi na osobnym cyklu.
        for mark in range(1, m):
            fee = FEES["j"]
            paid = 0
            for i in range(k):
                a = 2*i+1
                if i == 0 or i == k-1:
                    outer = 0 if i == 0 else m-1
                    if mark == a:
                        kind = "lA"
                    elif mark == outer:
                        kind = "lB"
                    elif abs(mark-a) == 1:
                        kind = "lC"
                    else:
                        kind = "l"
                elif mark == a:
                    kind = "A"
                else:
                    kind = "B" if abs(mark-a) == 1 else "plain"
                paid += 2 if kind in ("lA", "lB", "A") else int(kind in ("lC", "B"))
                fee += FEES[kind]
            assert paid == 2 and fee >= 0
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O.")
    counts = (8, 9)
    assert FEES["j"] == FEES["y"]
    with gzip.open(ROOT / "certyfikat.json.gz", "rt", encoding="utf-8") as file:
        data = json.load(file)
    assert set(data) == {f"{key}_{t}" for key, t in product(cases(), counts)}
    total = Counter()
    for key, t in product(cases(), counts):
        total.update(BASE["verify"](key, t, data[f"{key}_{t}"], shape, target(key), half=True))
    print(f"OK. Położenia blokad: {sum(map(check_groups, counts))}. "
          f"Drzewa: {len(data)}, liście: {total.total()}. {dict(total)}")
