"""Sprawdza przypadki ścieżki długości trzy dla 4 do 26 pięciokątów."""

import gzip
import json
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path


def cases(count):
    yield "inner0"
    yield from ("head0", "head1", "joint0", "joint1")
    for pos, side in product(("middle", "far"), ("0", "1")):
        for mode in (("j0", "j1", "y0") if count <= 5 else ("",)):
            yield pos + side + mode
    if count == 5:
        for first, last in product(("j0", "j1", "y0"), repeat=2):
            if first[0] <= last[0]:
                yield "outer0" + first + last
                if first[0] < last[0]:
                    yield "outer1" + first + last
    elif count >= 6:
        yield "dual0"


def charged(key):
    """Końce blokowane w różnych pominiętych cyklach zewnętrznych."""
    if key == "dual0":
        return (0, 3)
    if key in ("middle0", "middle1", "far0", "far1"):
        return (3,)
    return ()


def pattern(key):
    """Trzy kolejne krawędzie 01, 12, 23. Cyfra główna wskazuje większy koniec 12."""
    name = key.rstrip("01jy")
    args = key[len(name):]
    side = args[0]
    if name == "joint":
        side = "0"
    first = 1 if side == "0" else 2
    order = [(first, 3 - first)]
    colors = {i: 0 for i in range(4)}
    cycles = []

    def new(bit):
        i = len(colors)
        colors[i] = bit
        return i

    y = [None] * 3
    if name in ("inner", "head"):
        y[0] = 3
    if name in ("inner", "far"):
        y[2] = 0
    if name in ("head", "middle"):
        y[1] = 0
    for i, mid in enumerate(y):
        cycles.append((i, new(1), new(0) if mid is None else mid, new(1), i + 1))

    def blocked(v, mode):
        if mode[0] == "j":
            return new(1), v, new(1), new(0), new(1)
        return new(0), new(1), v, new(1), new(0)

    if name == "joint":
        cycles.append((new(1), 0, new(1), 3, new(1)))
        flips = args
    elif charged(key):
        flips = ""
    elif name in ("middle", "far"):
        cycles.append(blocked(3, args[1:]))
        flips = args[2:]
    elif name == "outer":
        cycles.extend((blocked(0, args[1:3]), blocked(3, args[3:5])))
        flips = args[2] + args[4]
    else:
        assert name in ("inner", "head")
        flips = ""
    for c, bit in zip(cycles[3:], flips, strict=True):
        order.append((c[4], c[0]) if bit == "1" else (c[0], c[4]))
    for c in cycles:
        assert len(set(c)) == 5
        assert all(colors[i] == colors[c[0]] ^ (j % 2) for j, i in enumerate(c))
    for v in (0, 3):
        assert any(v in c[1:4] for c in cycles) == (v not in charged(key))
    return cycles, colors, order, [a for a, _ in order]


def reduced_target(count, endpoints, delta):
    """Zastępuje każdy zewnętrzny cykl oszacowaniem z 037."""
    assert 6 <= count <= 26 and endpoints in ((3,), (0, 3))

    def target(cycles, unit, coeff, d, t, ell, h, premium, excess, L):
        assert len(cycles) == 3 and unit % 20 == 0
        for cycle in cycles:
            excess(cycle, unit)
        premium(L, -2 * unit)
        coeff[delta] -= (count - 3 - len(endpoints)) * unit
        for v in endpoints:
            t(v, -unit // 2)
            h(v, -(7 if count <= 7 else 5) * (unit // 20))

    return target


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Uruchom bez opcji -O.")
    folder = Path(__file__).resolve().parent
    base = run_path(str(folder.parent / "031-blokady" / "sprawdz.py"))
    for name, counts in [("cztery", [4]), ("piec", [5]), ("od-szesciu", range(6, 27))]:
        with gzip.open(folder / f"{name}.json.gz", "rt", encoding="utf-8") as file:
            data = json.load(file)
        assert set(data) == {f"{key}_{t}" for t in counts for key in cases(t)}
        total = Counter()
        for count in counts:
            for key in cases(count):
                endpoints = charged(key)
                target = reduced_target(count, endpoints, base["DELTA"]) if endpoints else None
                total.update(base["verify"](key, count, data[f"{key}_{count}"], pattern, target))
        print(f"{name} · {len(data)} drzew, {total.total()} liści. {dict(total)}")
