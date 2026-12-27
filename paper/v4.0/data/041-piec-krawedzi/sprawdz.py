"""Sprawdza ścieżkę pięciu krawędzi jednobarwnych."""

import gzip
import json
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path


def cases(count):
    """Wybór blokad i porządków z dokładnością do odwrócenia ścieżki."""
    for a, b in product(range(2), repeat=2):
        if count == 5:
            for i, j in product(range(1, 5), range(4)):
                if i != j and (i, j, a, b) <= (4 - j, 4 - i, 1 - b, 1 - a):
                    yield f"{i}{j}{a}{b}"
        else:
            for i in range(1, 5):
                yield f"{i}E{a}{b}"
            yield f"JJ{a}{b}"
            if count >= 7 and a + b <= 1:
                yield f"EE{a}{b}"


def pattern(key):
    i, j, a, b = key
    colors = dict.fromkeys(range(6), 0)

    def new(bit):
        v = len(colors)
        colors[v] = bit
        return v

    cycles = []
    for k in range(5):
        left = new(1)
        y = 0 if str(k) == i else 5 if str(k) == j else new(0)
        cycles.append((k, left, y, new(1), k + 1))
    a, b = int(a), int(b)
    order = [(1 + a, 2 - a), (3 + b, 4 - b)]
    if i == "J":
        cycles.append((new(1), 0, new(1), 5, new(1)))
        order.append((cycles[5][0], cycles[5][4]))
    for v, mode in [(0, i), (5, j)]:
        assert any(v in c[1:4] for c in cycles) == (mode != "E")
    assert all(len(set(c)) == 5 for c in cycles)
    return cycles, colors, order, [u for u, _ in order]


def target(count, key, delta):
    endpoints = [v for v, mode in zip((0, 5), key[:2]) if mode == "E"]
    if not endpoints:
        return None
    assert 5 + len(endpoints) <= count <= 9

    def reduced(cycles, unit, coeff, d, t, ell, h, premium, excess, L):
        assert len(cycles) == 5 and unit % 20 == 0
        for cycle in cycles:
            excess(cycle, unit)
        premium(L, -4 * unit)
        coeff[delta] -= (count - 5 - len(endpoints)) * unit
        for v in endpoints:
            t(v, -unit // 2)
            h(v, -(7 if count <= 7 else 5) * (unit // 20))

    return reduced


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Uruchom bez opcji -O.")
    folder = Path(__file__).resolve().parent
    base = run_path(str(folder.parent / "031-blokady" / "sprawdz.py"))
    for name, counts in [("piec", [5]), ("zewnetrzne", range(6, 10))]:
        with gzip.open(folder / f"{name}.json.gz", "rt", encoding="utf-8") as file:
            data = json.load(file)
        assert set(data) == {f"{key}_{t}" for t in counts for key in cases(t)}
        total = Counter()
        for count in counts:
            for key in cases(count):
                goal = target(count, key, base["DELTA"])
                total.update(base["verify"](key, count, data[f"{key}_{count}"], pattern, goal))
        print(f"{name} · {len(data)} drzew, {total.total()} liści. {dict(total)}")
