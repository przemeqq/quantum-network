"""Sprawdza certyfikaty blokad na pozycjach wewnętrznych pięciokątów."""

import gzip
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path


CASES = (
    "jj0_00", "jj0_01", "jj0_11", "jy0_00", "jy0_10", "yy0_00",
    "jj1_00", "jj2_00",
)
SCALE = 10**17
GRID = 10_000
ROW = 2 * GRID
K = (-1, -1)
DELTA = (-2, -2)


def pattern(key):
    """Wspólne pozycje, barwy i porządek końców w dwóch cyklach."""
    cycles = [(0, 2, 3, 4, 1)]
    case, flips = key.split("_")
    if case in ("jj1", "jj2"):
        cycles.extend([(5, 0, 6, 1, 7), (8, 9, 10, 11, 12)])
    else:
        cycles.append((5, 0, 6, 7, 8) if case[0] == "j" else (5, 6, 0, 7, 8))
        cycles.append((9, 1, 10, 11, 12) if case[1] == "j" else (9, 10, 1, 11, 12))
    order = [(c[4], c[0]) if s == "1" else (c[0], c[4]) for c, s in zip(cycles[1:], flips)]
    colors = {}
    first_colors = [0, int(case.startswith("j")), int(case in ("jj0", "jj1"))]
    for cycle, bit in zip(cycles, first_colors):
        for j, i in enumerate(cycle):
            color = bit ^ (j % 2)
            assert colors.setdefault(i, color) == color
    assert set(colors) == set(range(len(colors)))
    return cycles, colors, order, [i for i, _ in order]


def by_diameter(coeff, p, q):
    upper = 101 * max(0, coeff[K]) + 2000 * max(0, coeff[DELTA])
    upper += 1000 * coeff[p, q]
    upper += 1000 * sum(max(0, v) for ij, v in coeff.items() if ij not in (K, DELTA, (p, q)))
    return upper <= 0


def by_projection(coeff, p, q, colors, special, L):
    s = special[0]
    proj = {i: s if i in special else p + colors[i] for i in colors}
    error, reduced = Counter(), Counter()
    for (i, j), v in coeff.items():
        if (i, j) in (K, DELTA):
            continue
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
    alpha, beta = reduced[s, p], reduced[s, q]
    for other in special[1:]:
        if colors[s] != colors[other]:
            error[other] += abs(alpha - beta)
            alpha = beta = Q(alpha + beta, 2)
            break
    return (
        coeff[DELTA] <= 0 and all(v <= 0 for v in error.values())
        and alpha == beta and alpha >= 0
        and reduced[p, q] + (1 + 1 / (4 * L)) * alpha == 0
        and coeff[K] + (L + 1 + 1 / (4 * L)) * alpha == 0
    )


def verify(key, count, tree, shape=pattern, target=None, *, half=False):
    """Cel domyślny pochodzi z 031. Inne cele definiują skrypty dowodowe."""
    cycles, colors, order, special = shape(key)
    assert 4 <= count <= 26 and 1 <= len(cycles) <= count
    p = len(colors)
    q, n = p + 1, p + 2
    colors[p], colors[q] = 0, 1
    L = Q(3 * count + 1, count - 1)
    # 039 korzysta z rozszerzenia 036/dziewiec.md. Wcześniejsze dowody
    # zachowują własne granice z 024 i 030.
    assert not half or count >= 5
    factor = Q(1, 2) if count >= 12 or half else Q(2, 5)
    h_limit = 313 if count >= 12 else 401
    # Dodatkowe wiersze z 037. Skala 10 000 pozwala na dzielenie przez 2.
    h3 = 3380 if count >= 9 else 3790

    def leaf(rows, bounds):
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

        def premium(z, v):
            assert type(z) is Q and z >= 2
            d(p, q, v / (4 * z))
            coeff[K] += v * (z + 1 + 1 / (4 * z))

        def excess(c, v):
            for i, j in zip(c, c[1:] + c[:1]):
                d(i, j, v)
            d(p, q, -4 * v)

        if target is None:
            for cycle in cycles:
                excess(cycle, SCALE * ROW)
            premium(L, -(len(cycles) - 1) * SCALE * ROW)
            coeff[DELTA] -= (count - len(cycles)) * SCALE * ROW
        else:
            target(cycles, SCALE * ROW, coeff, d, t, ell, h, premium, excess, L)
        for weight, code, *args in rows:
            assert type(weight) is int and weight >= 0
            assert all(type(a) is int for a in args)
            v = -weight
            w = v * ROW
            match code:
                case "m":
                    assert len(args) == n and min(args) >= 0
                    for i, j in combinations(range(n), 2):
                        d(i, j, 4 * w * args[i] * args[j])
                    d(p, q, -w * sum(args)**2)
                    coeff[K] -= w * sum(args)**2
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
                case "H":
                    i, = args
                    h(i, w)
                    d(p, q, -20 * h_limit * v)
                case "q":
                    coeff[K] -= w
                case "k":
                    coeff[K] += w
                    d(p, q, -2020 * v)
                case "dn":
                    coeff[DELTA] -= w
                case "du":
                    coeff[DELTA] += w
                    d(p, q, -2 * w)
                case "tm":
                    assert not args
                    coeff[DELTA] += count * w
                    premium(L, -w)
                case "cmin":
                    r, = args
                    coeff[DELTA] += (count - 1) * w
                    excess(cycles[r], -w)
                case "s":
                    assert key in ("jj0_00", "jj0_11", "yy0_00")
                    x(1, w)
                    x(0, -w)
                case "r":
                    i, j = args
                    assert (i, j) in order
                    x(j, w)
                    x(i, -w)
                case "e" | "w" | "dd":
                    r, = args
                    c = cycles[r]
                    if code == "e":
                        excess(c, w)
                        for i in c:
                            h(i, -w)
                    elif code == "w":
                        excess(c, 2 * w)
                        d(p, q, 6 * w)
                        for i, j in combinations(c, 2):
                            d(i, j, -w)
                    else:
                        excess(c, w)
                        coeff[DELTA] += w
                        premium(L, -w)
                case "g":
                    r, y = args
                    assert y >= 4
                    c = cycles[r]
                    excess(c, 2 * w)
                    for i in c:
                        h(i, (y - 4) * w // 2)
                    coeff[K] -= (y + 1)**2 * w // 4
                    d(p, q, -w // 4)
                case "delta" | "sup" | "gamma":
                    if code == "gamma":
                        y, = args
                        z = Q(y, 20)
                    else:
                        i, y = args
                        z = L if code == "delta" else Q(y, 20)
                        r = Q(y, 20) if code == "delta" and y else factor * (z - 2)
                        assert 0 < r <= factor * (z - 2)
                        h(i, r * w)
                        ell(i, -r * (1 + r) * w / z)
                    premium(L, w)
                    premium(z, -w)
                    coeff[DELTA] -= w
                case "o" | "p" | "a":
                    i, j, *rest = args
                    assert colors[i] != colors[j]
                    d(i, j, w)
                    d(p, q, -w)
                    t(i, w)
                    if code == "o":
                        h(j, -10 * (1000 + h_limit) * v)
                    elif code == "p":
                        ell(i, -20 * h_limit * v)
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
                case "rev":
                    i, j, z = args
                    assert (i, z, 0) in bounds
                    near, far = 14_020, min(ROW, ROW + 4010 - z)
                    if colors[i] != colors[j]:
                        near, far = far, near
                    d(i, p + colors[j], w)
                    d(i, j, -w)
                    t(j, -near * v)
                    ell(j, -far * v)
                case "H3" | "o3" | "p3" | "a3" | "l3" | "rv1" | "rv2":
                    assert count >= 5
                    if code == "H3":
                        i, = args
                        h(i, w)
                        d(p, q, -2 * h3 * v)
                        continue
                    i, j, *rest = args
                    if code == "l3":
                        z, = rest
                        assert colors[i] == colors[j] and (i, z, 0) in bounds
                        d(i, j, w)
                        ell(i, -w)
                        ell(j, -w)
                        t(j, 2 * z * v)
                        h(j, max(0, z - h3) * v)
                    elif code in ("rv1", "rv2"):
                        low, high = rest
                        assert low == 0 or (i, low, 0) in bounds
                        assert high == GRID or (i, high, 1) in bounds
                        near = min(2 * high, high + h3)
                        far = min(ROW, ROW + h3 - low)
                        d(i, p + colors[j], w)
                        d(i, j, -w)
                        if code == "rv1":
                            if colors[i] != colors[j]:
                                near, far = far, near
                            t(j, -near * v)
                            ell(j, -far * v)
                        else:
                            assert colors[i] != colors[j]
                            t(j, -(ROW + 2 * min(high, h3)) * v)
                            h(j, -near * v)
                    else:
                        assert colors[i] != colors[j]
                        d(i, j, w)
                        d(p, q, -w)
                        t(i, w)
                        if code == "o3":
                            h(j, -(GRID + h3) * v)
                        elif code == "p3":
                            ell(i, -2 * h3 * v)
                        else:
                            z, = rest
                            assert (i, z, 1) in bounds
                            t(j, (ROW - 2 * z) * v)
                            h(j, -min(2 * z, z + h3) * v)
                case "b":
                    i, z, upper = args
                    assert (i, z, upper) in bounds
                    sign = 1 if upper else -1
                    x(i, sign * w)
                    d(p, q, -sign * 2 * z * v)
                case _:
                    raise ValueError(f"Nieznany wiersz {code}")

        if by_diameter(coeff, p, q):
            return "średnica"
        if by_projection(coeff, p, q, colors, special, L):
            return "trzy punkty"
        # Dodajemy nieujemne wyrażenie F z opisu, aby skasować małe reszty.
        w = SCALE * ROW // 5000
        for i in range(p):
            if i not in special:
                ell(i, w)
        premium(L, w)
        h(special[0], -w)
        for other in special[1:]:
            d(special[0], other, w)
        coeff[DELTA] += w
        assert by_diameter(coeff, p, q), (key, count, bounds)
        return "średnica"

    def walk(node, bounds):
        if isinstance(node[0], list):
            return Counter([leaf(node, bounds)])
        i, z, left, right = node
        assert type(i) is int and type(z) is int and 0 <= i < p and 0 <= z <= GRID
        # Dla x_a >= x_b górna granica x_a obowiązuje też dla x_b.
        upper = [(i, z, 1)] + [(b, z, 1) for a, b in order if i == a]
        lower = [(i, z, 0)] + [(a, z, 0) for a, b in order if i == b]
        return walk(left, bounds + upper) + walk(right, bounds + lower)

    return walk(tree, [])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Uruchom bez opcji -O.")
    with gzip.open(Path(__file__).with_name("certyfikat.json.gz"), "rt", encoding="utf-8") as file:
        data = json.load(file)
    expected = {f"{key}_{t}" for key in CASES for t in range(4, 27)}
    assert set(data) == expected
    total = Counter()
    for key in CASES:
        for t in range(4, 27):
            total.update(verify(key, t, data[f"{key}_{t}"]))
    print(f"Sprawdzono {len(data)} drzew, {total.total()} liści. {dict(total)}")
