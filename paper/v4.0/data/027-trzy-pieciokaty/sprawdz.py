"""Sprawdza całkowitoliczbowe certyfikaty dla trzech pięciokątów."""

import json
from collections import Counter
from itertools import combinations
from pathlib import Path


CASES = (
    "triangle", "three", "threea", "threeb", "jj1_00", "jj2_00", "jj0_00",
    "jj0_01", "jj0_11", "jy0_00", "jy0_10", "yy0_00",
)
SCALE = 10**14
GRID = 10_000
ROW = 2 * GRID


def pattern(key):
    """Buduje cykle, barwy, porządek wartości x i punkty wyróżnione."""
    if key == "triangle":
        cycles = [(0, 3, 4, 5, 1), (1, 6, 7, 8, 2), (2, 9, 10, 11, 0)]
        order = [(0, 1), (1, 2)]
        special = [0]
    elif key.startswith("three"):
        cycles = [(0, 4, 3, 5, 1), (1, 6, 9, 7, 2), (2, 8, 0, 10, 3)]
        if key != "three":
            cycles[1:] = [(1, 6, 0, 7, 2), (2, 8, 9, 10, 3)]
        first = 2 if key == "threeb" else 1
        order = [(first, 3 - first)]
        special = [first]
    else:
        cycles = [(0, 2, 3, 4, 1)]
        case, flips = key.split("_")
        if case in ("jj1", "jj2"):
            cycles.extend([(5, 0, 6, 1, 7), (8, 9, 10, 11, 12)])
        else:
            cycles.append((5, 0, 6, 7, 8) if case[0] == "j" else (5, 6, 0, 7, 8))
            cycles.append((9, 1, 10, 11, 12) if case[1] == "j" else (9, 10, 1, 11, 12))
        order = [(c[4], c[0]) if s == "1" else (c[0], c[4])
                 for c, s in zip(cycles[1:], flips)]
        special = [i for i, _ in order]
    colors = {}
    first_colors = [0, int(key.startswith("j")), int(key.startswith(("jj0", "jj1")))]
    for cycle, bit in zip(cycles, first_colors):
        for j, i in enumerate(cycle):
            color = bit ^ (j % 2)
            assert colors.setdefault(i, color) == color
    assert set(colors) == set(range(len(colors)))
    return cycles, colors, order, special


def check_remainder(coeff, p, q, colors, special):
    """Najpierw ogranicza resztę przez średnicę, potem przez trzy punkty."""
    k = coeff.pop((-1, -1))
    constant = coeff.pop((p, q))
    upper = constant + sum(max(0, v) for v in coeff.values())
    if 1000 * upper + 101 * max(0, k) <= 0:
        return "średnica"

    s = special[0]
    proj = {i: s if i in special else p + colors[i] for i in colors}
    error, reduced = Counter(), Counter()
    for (i, j), v in coeff.items():
        a, b = proj[i], proj[j]
        if a == j:
            error[i] += v
        elif b == i:
            error[j] += v
        else:
            if i != a:
                error[i] += abs(v)
            if j != b:
                error[j] += abs(v)
            if a != b:
                reduced[min(a, b), max(a, b)] += v
    assert all(v <= 0 for v in error.values())
    alpha = reduced[s, p]
    assert alpha == reduced[s, q] and alpha >= 0
    assert 20 * (constant + reduced[p, q]) + 21 * alpha == 0
    assert 20 * k + 121 * alpha == 0
    return "trzy punkty"


def verify(key, tree):
    cycles, colors, order, special = pattern(key)
    p = len(colors)
    q, n = p + 1, p + 2
    colors[p], colors[q] = 0, 1

    def leaf(rows, bounds):
        # Para (p, q) reprezentuje stałą 1, a (-1, -1) zmienną k.
        coeff = Counter()

        def d(i, j, v):
            assert 0 <= i < n and 0 <= j < n
            if i != j:
                coeff[min(i, j), max(i, j)] += v

        def t(i, v):
            d(p, q, v)
            d(i, q - colors[i], -v)

        def ell(i, v):
            d(i, p + colors[i], v)

        def h(i, v):
            ell(i, v)
            t(i, -v)

        def x(i, v):
            ell(i, v)
            t(i, v)

        def perimeter(c, v):
            for i, j in zip(c, c[1:] + c[:1]):
                d(i, j, v)

        for cycle in cycles:
            perimeter(cycle, SCALE)
        d(p, q, -121 * SCALE // 10)
        coeff[-1, -1] -= 121 * SCALE // 10
        for weight, code, *args in rows:
            assert type(weight) is int and weight >= 0
            assert all(type(a) is int for a in args)
            v = -weight
            w = v * ROW
            match code:
                case "m":
                    assert len(args) == n and min(args) >= 0
                    for i, j in combinations(range(n), 2):
                        d(i, j, 4 * v * args[i] * args[j])
                    d(p, q, -v * sum(args)**2)
                    coeff[-1, -1] -= v * sum(args)**2
                case "t":
                    i, j, r = args
                    d(i, j, w)
                    d(i, r, -w)
                    d(j, r, -w)
                case "d":
                    i, j = args
                    d(i, j, w)
                    d(p, q, -w)
                case "n":
                    i, j = args
                    d(i, j, -w)
                case "c":
                    i, = args
                    x(i, w)
                    d(p, q, -w)
                case "s":
                    assert key in ("jj0_00", "jj0_11", "yy0_00")
                    x(1, w)
                    x(0, -w)
                case "r":
                    i, j = args
                    assert (i, j) in order
                    x(j, w)
                    x(i, -w)
                case "w":
                    r, = args
                    c = cycles[r]
                    perimeter(c, 2 * w)
                    d(p, q, -2 * w)
                    for i, j in combinations(c, 2):
                        d(i, j, -w)
                case "o" | "p" | "a":
                    i, j, *rest = args
                    assert colors[i] != colors[j]
                    d(i, j, w)
                    d(p, q, -w)
                    t(i, w)
                    if code == "o":
                        h(j, -14_360 * v)
                    elif code == "p":
                        ell(i, -8_720 * v)
                    else:
                        z, = rest
                        assert (i, z, 1) in bounds
                        t(j, (ROW - 2 * z) * v)
                        h(j, -min(2 * z, z + 4360) * v)
                case "l":
                    i, j, z = args
                    assert colors[i] == colors[j] and (i, z, 0) in bounds
                    d(i, j, w)
                    ell(i, -w)
                    ell(j, -w)
                    t(j, 2 * z * v)
                    h(j, max(0, z - 4360) * v)
                case "b":
                    i, z, upper = args
                    assert (i, z, upper) in bounds
                    sign = 1 if upper else -1
                    x(i, sign * w)
                    d(p, q, -sign * 2 * z * v)
                case _:
                    raise ValueError(f"Nieznany wiersz {code}")
        return check_remainder(coeff, p, q, colors, special)

    def walk(node, bounds):
        if isinstance(node[0], list):
            return Counter([leaf(node, bounds)])
        i, z, left, right = node
        assert type(i) is int and type(z) is int and 0 <= i < p and 0 <= z <= GRID
        return walk(left, bounds + [(i, z, 1)]) + walk(right, bounds + [(i, z, 0)])

    return walk(tree, [])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Uruchom bez opcji -O.")
    data = json.loads(Path(__file__).with_name("certyfikat.json").read_text(encoding="utf-8"))
    assert set(data) == set(CASES)
    total = sum((verify(key, data[key]) for key in CASES), Counter())
    print(f"Sprawdzono {len(CASES)} drzew, {total.total()} liści. {dict(total)}")
