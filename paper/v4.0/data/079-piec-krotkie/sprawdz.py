"""Weryfikacja wspólnych nierówności dla 34 układów pięciokątów."""

from collections import Counter
from fractions import Fraction as Q
import gzip
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
P27 = run_path(str(HERE.parent / "027-trzy-pieciokaty" / "sprawdz.py"))
P34 = run_path(str(HERE.parent / "034-sciezka-trzy" / "sprawdz.py"))
CASES = list(P27["CASES"][1:]) + list(P34["cases"](5))[3:]
SCALE = 10**14
GRID = 10_000


def verify(key, lo, hi, tree):
    assert key in CASES and 0 <= lo < hi <= 150
    pat = P27 if key in P27["CASES"] else P34
    cycles, colors, order, special = pat["pattern"](key)
    p = len(colors)
    q, n = p + 1, p + 2
    colors[p], colors[q] = 0, 1
    assert len(cycles) in (3, 4, 5)
    low, high = Q(lo, 100), Q(hi, 100)
    A, B = low + Q(7, 2), high + Q(7, 2)
    H = 1 / (2 * A - 1)
    U = (1 + H) / 2
    if hi == 150:
        slope = (2 * A + 1) * (1 - (2 * A - 1) / 20)
        const = Q(1, 20)
    else:
        slope = 1 + (4 * A * B + 1) / (2 * (A+B))
        const = 1 / (2 * (A+B))

    def leaf(rows, bounds):
        C = Counter()

        def u(w):
            C["u"] += w

        def M(w):
            C["M"] += w

        def V(w):
            C["v"] += w

        def z(i, w):
            assert 0 <= i < n
            if i < p:
                C[i] += w

        def d(i, j, w):
            assert 0 <= i < n and 0 <= j < n
            if i != j:
                if min(i, j) == p:
                    u(w)
                else:
                    C[min(i, j), max(i, j)] += w

        def ell(i, w):
            d(i, p + colors[i], w)

        def t(i, w):
            u(w)
            d(i, q - colors[i], -w)

        def h(i, w):
            ell(i, w)
            t(i, -w)

        def x(i, w):
            ell(i, w)
            t(i, w)

        def perimeter(c, w):
            for i, j in zip(c, c[1:] + c[:1]):
                d(i, j, w)

        def excess(c, w):
            perimeter(c, w)
            u(-4*w)

        def interval(i, a, b):
            assert 0 <= i < p
            assert a == 0 or (i, a, 0) in bounds
            assert b == GRID or (i, b, 1) in bounds
            return Q(a, GRID), Q(b, GRID)

        def ell_max(b):
            return min(b, (b + H) / 2)

        def dist_bounds(i, bit, a, b):
            if bit == colors[i]:
                return a/2, ell_max(b)
            return 1-b/2, min(1, 1-(a-H)/2)

        for c in cycles:
            excess(c, SCALE)
        M(-(len(cycles)-1)*SCALE)

        for wt, code, *args in rows:
            assert type(wt) is int and wt > 0
            w = -wt
            if code not in ("min", "max"):
                assert all(type(a) is int for a in args)
            match code:
                case "min" | "max":
                    name, *idx = args
                    assert all(type(i) is int for i in idx)
                    sign = w if code == "max" else -w
                    if name == "d":
                        d(*idx, sign)
                    elif name == "z":
                        z(*idx, sign)
                    elif name == "M":
                        M(sign)
                    elif name == "v":
                        V(sign)
                    else:
                        raise ValueError(name)
                    if code == "max":
                        u(-w*H if name == "M" else -w)
                case "t":
                    i, j, r = args
                    d(i, j, w)
                    d(i, r, -w)
                    d(j, r, -w)
                case "c":
                    i, = args
                    x(i, w)
                    u(-w)
                case "h":
                    i, = args
                    h(i, w)
                    M(-w)
                case "r":
                    i, j = args
                    assert (i, j) in order
                    x(j, w)
                    x(i, -w)
                case "s":
                    assert key in ("jj0_00", "jj0_11", "yy0_00")
                    x(1, w)
                    x(0, -w)
                case "b1" | "b2" | "b3" | "zh" | "zl" | "vh" | "vl":
                    i, = args
                    if code in ("b1", "zh", "zl"):
                        a = Q(3, 2) if code == "b1" else high if code == "zh" else low
                        sign = -w if code == "zl" else w
                        z(i, sign)
                        h(i, -a*sign)
                    elif code == "b2":
                        z(i, w)
                        V(-w)
                    else:
                        a = Q(3, 2) if code == "b3" else high if code == "vh" else low
                        sign = -w if code == "vl" else w
                        V(sign)
                        z(i, -sign)
                        M(-a*sign)
                        h(i, a*sign)
                case "b4" | "Vh" | "Vl":
                    a = Q(3, 2) if code == "b4" else high if code == "Vh" else low
                    sign = -w if code == "Vl" else w
                    V(sign)
                    M(-a*sign)
                case "b5" | "b6":
                    assert code == "b5" or hi < 150
                    sign = w if code == "b5" else -w
                    V(sign)
                    M(3*sign)
                    u(-Q(sign, 2))
                case "ll":
                    i, j = args
                    z(i, w)
                    z(j, -w)
                    d(i, j, -2*high*w)
                case "o3" | "p3" | "px" | "px1":
                    i, j, *rest = args
                    assert colors[i] != colors[j]
                    d(i, j, w)
                    u(-w)
                    t(i, w)
                    if code == "o3":
                        h(j, -w*U)
                    elif code == "p3":
                        ell(i, -w*H)
                    else:
                        if code == "px":
                            assert any(i == c[2] for c in cycles)
                        else:
                            r, = rest
                            assert (i, r, 1) in bounds and 2*r <= GRID
                        ell(i, -Q(4*w, 49))
                case "e" | "w" | "j" | "a" | "nE":
                    i, = args
                    c = cycles[i]
                    if code == "e":
                        excess(c, w)
                        for a in c:
                            h(a, -w)
                    elif code == "w":
                        excess(c, 2*w)
                        u(6*w)
                        for a, b in combinations(c, 2):
                            d(a, b, -w)
                    elif code == "nE":
                        excess(c, -w)
                    else:
                        excess(c, 2*w)
                        for a in c:
                            h(a, Q(3*w, 2))
                            if code == "j":
                                z(a, w)
                        M(-Q(7*w, 2))
                        if code == "j":
                            V(-w)
                case "G":
                    for c in cycles:
                        excess(c, -w)
                        for a in c:
                            h(a, w)
                    M(-Q(7*w, 3))
                case "y":
                    i, = args
                    assert any(c[2] == i for c in cycles)
                    x(i, w)
                    M(-Q(7*w, 3))
                case "C":
                    i, j = args
                    r = Q(j, 14)
                    assert r > 0
                    h(i, 7*w)
                    u(-r*w)
                    t(i, r*w)
                    ell(i, -w/r)
                case "m" | "aM":
                    assert len(args) == n and min(args) >= 0
                    mass = [(i, Q(a, sum(args))) for i, a in enumerate(args) if a]
                    assert mass
                    factor = 64 if code == "m" else 4
                    for (i, a), (j, b) in combinations(mass, 2):
                        d(i, j, factor*w*a*b)
                    if code == "m":
                        for i, a in mass:
                            z(i, 8*w*a)
                        u(-Q(63*w, 4))
                        M(-Q(7*w, 2))
                        V(-w)
                    else:
                        u(-w+w*const/slope)
                        M(-w/slope)
                case "b":
                    i, r, upper = args
                    assert (i, r, upper) in bounds
                    sign = w if upper else -w
                    x(i, sign)
                    u(-Q(r*sign, GRID))
                case "l3":
                    i, j, r = args
                    assert colors[i] == colors[j]
                    a, _ = interval(i, r, GRID)
                    d(i, j, w)
                    ell(i, -w)
                    ell(j, -w)
                    t(j, a*w)
                    h(j, max(0, (a-H)/2)*w)
                case "a3":
                    i, j, r = args
                    assert colors[i] != colors[j]
                    _, b = interval(i, 0, r)
                    d(i, j, w)
                    u(-w)
                    t(i, w)
                    t(j, (1-b)*w)
                    h(j, -ell_max(b)*w)
                case "rv1" | "rv2":
                    i, j, r, s = args
                    a, b = interval(i, r, s)
                    near = ell_max(b)
                    far = min(1, 1-(a-H)/2)
                    d(i, p+colors[j], w)
                    d(i, j, -w)
                    if code == "rv2":
                        assert colors[i] != colors[j]
                        h(j, -near*w)
                        t(j, -(1+min(b, H))*w)
                    else:
                        if colors[i] != colors[j]:
                            near, far = far, near
                        t(j, -near*w)
                        ell(j, -far*w)
                case "pp":
                    s, c, j, sign, r1, r2, r3, r4, r5 = args
                    assert sign in (-1, 1)
                    bit = colors[j]
                    a = dist_bounds(s, bit, *interval(s, r1, r2))[0]
                    b = dist_bounds(c, bit, *interval(c, r3, r4))[0]
                    near = ell_max(interval(j, 0, r5)[1])
                    assert max(a, b) > 0
                    d(j, s, w*sign)
                    d(p+bit, s, -w*sign)
                    d(j, c, -w*sign)
                    d(p+bit, c, w*sign)
                    d(s, c, -2*near*w/max(a, b))
                case "pp2":
                    s, a, b, r1, r2, r3, r4 = args
                    bit = colors[a]
                    assert colors[b] == bit
                    domain = interval(s, r1, r2)
                    far = dist_bounds(s, 1-bit, *domain)[1]
                    l, r = dist_bounds(s, bit, *domain)
                    top = min(1, r+ell_max(interval(a, 0, r3)[1]))
                    bot = max(0, l-ell_max(interval(b, 0, r4)[1]))
                    d(s, a, w)
                    d(s, b, -w)
                    d(a, b, -far*w)
                    t(b, -top*w)
                    t(a, bot*w)
                case _:
                    raise ValueError(f"Nieznana nierówność {code}")

        upper = C["u"] + sum(max(0, v) * (H if j == "M" else 1)
                             for j, v in C.items() if j != "u")
        if upper <= 0:
            return "pudełko"
        eps = SCALE // 10000
        for i in range(p):
            if i in special:
                M(eps)
                h(i, -eps)
                d(i, special[0], eps)
            else:
                ell(i, eps)
        return projection(C, p, q, colors, special, low, high, eps)

    def visit(node, bounds):
        if isinstance(node[0], list):
            return Counter([leaf(node, bounds)])
        i, r, left, right = node
        assert type(i) is int and type(r) is int
        assert 0 <= i < p and 0 <= r <= GRID
        return visit(left, bounds + [(i, r, 1)]) + visit(right, bounds + [(i, r, 0)])

    return visit(tree, [])


def projection(C, p, q, colors, special, low, high, eps):
    """Sprawdza resztę przez rzut na trzy pozycje z błędem do eps razy F."""
    norm = sum(abs(v) for j, v in C.items() if not isinstance(j, str))
    assert 5*norm <= eps, ("reszta", norm, C.most_common(5))
    vertices = [(1/(6+2*b), b/(6+2*b)) for b in [low, high]]
    if high == Q(3, 2):
        vertices.append((Q(1, 20), Q(3, 40)))
    bits = {colors[i] for i in special}
    ends = [0] if len(bits) == 2 else [0, 2*bits.pop()-1]
    for m, v in vertices:
        for sign in ends:
            diff = sign*(1-m)
            ds = ((1+m+diff)/2, (1+m-diff)/2)
            result = C["u"] + m*C["M"] + v*C["v"] + v*sum(C[i] for i in special)
            for pair, coeff in C.items():
                if not isinstance(pair, tuple):
                    continue
                i, j = pair
                if i in special and j in special:
                    continue
                if i in special:
                    result += coeff * ds[colors[j]]
                elif j in special:
                    result += coeff * ds[colors[i]]
                elif colors[i] != colors[j]:
                    result += coeff
            assert result <= 0, ("rzut", m, v, sign, result, norm)
    return "rzut"


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Uruchom bez opcji -O.")
    intervals = [(0, 20), (20, 45), (45, 80), (80, 150)]
    assert len(set(CASES)) == len(CASES) == 34
    with gzip.open(HERE / "certyfikat.json.gz", "rt", encoding="utf-8") as f:
        data = json.load(f)
    assert set(data) == set(CASES)
    total = Counter()
    for key in CASES:
        assert len(data[key]) == len(intervals)
        for (lo, hi), tree in zip(intervals, data[key], strict=True):
            total += verify(key, lo, hi, tree)
    print(f"Układy {len(CASES)}, drzewa {len(CASES)*len(intervals)}, "
          f"liście {total.total()}, w tym {dict(total)}.")
