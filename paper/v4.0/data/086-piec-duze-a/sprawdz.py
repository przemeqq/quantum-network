"""Potwierdzenie oszacowania niezgodnych trójek dla 5 ≤ L ≤ 7."""

from collections import Counter
from fractions import Fraction as Q
import gzip
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
P27 = run_path(str(HERE.parent / "027-trzy-pieciokaty" / "sprawdz.py"))
CASES = list(P27["CASES"])
SCALE = 10**14
GRID = 10_000


def verify(key, A, B, tree):
    assert key in CASES and 5 <= A < B <= 7 and B-A <= 1
    cycles, colors, order, special = P27["pattern"](key)
    p = len(colors)
    q, n = p + 1, p + 2
    colors[p], colors[q] = 0, 1
    assert len(cycles) == 3
    assert any(not set(special).intersection(c) for c in cycles)
    H = Q(167, 1000)
    U = (1 + H) / 2
    low, high = 0, B-A
    ceilings = {"M": Q(174, 1000), "D": Q(11, 1000), "N": Q(6, 100)}

    def leaf(rows, bounds):
        C = Counter()

        def u(w):
            C["u"] += w

        def M(w):
            C["M"] += w

        def D(w):
            C["D"] += w

        def N(w):
            C["N"] += w

        def k(w):
            D(w)
            M(w / (2*A+1))
            D(-6*w / (2*A+1))

        def V(w):
            u(w/2)
            M((Q(1, 2)-A)*w)
            D(-5*w/2)
            N(6*w)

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

        def collect(entry):
            wt, code, *args = entry
            assert type(wt) is int and wt > 0
            w = -Q(wt)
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
                    elif name == "D":
                        D(sign)
                    elif name == "N":
                        N(sign)
                    else:
                        raise ValueError(name)
                    if code == "max":
                        u(-w*ceilings.get(name, 1))
                case "t":
                    i, j, r = args
                    d(i, j, w)
                    d(i, r, -w)
                    d(j, r, -w)
                case "c":
                    i, = args
                    x(i, w)
                    u(-w)
                case "r":
                    i, j = args
                    assert (i, j) in order
                    x(j, w)
                    x(i, -w)
                case "s":
                    assert key in ("jj0_00", "jj0_11", "yy0_00")
                    x(1, w)
                    x(0, -w)
                case "zh" | "zl" | "vh" | "vl":
                    i, = args
                    a = high if code.endswith("h") else low
                    sign = w if code.endswith("h") else -w
                    if code.startswith("z"):
                        z(i, sign)
                        h(i, -a*sign)
                    else:
                        V(sign)
                        z(i, -sign)
                        M(-a*sign)
                        h(i, a*sign)
                case "Vh" | "Vl":
                    a = high if code == "Vh" else low
                    sign = w if code == "Vh" else -w
                    V(sign)
                    M(-a*sign)
                case "Nh" | "Nl":
                    sign = w if code == "Nh" else -w
                    N(sign)
                    D(-(B if code == "Nh" else A)*sign)
                case "dM":
                    N(2*w)
                    D(7*w)
                    M(-w)
                case "o3" | "p3" | "px1":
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
                        r, = rest
                        assert (i, r, 1) in bounds and 2*r <= GRID
                        ell(i, -4*w/49)
                case "w" | "nE" | "g":
                    i, *extra = args
                    c = cycles[i]
                    if code == "w":
                        excess(c, 2*w)
                        u(6*w)
                        for a, b in combinations(c, 2):
                            d(a, b, -w)
                    elif code == "nE":
                        excess(c, -w)
                    else:
                        y, = extra
                        assert y >= 2
                        excess(c, 2*w)
                        for a in c:
                            h(a, (y-2)*w)
                        k(-Q(2*y+1, 2)**2*w)
                        u(-w/4)
                case "mix" | "mix0":
                    if code == "mix":
                        num, den, typ, *ids = args
                        f = Q(num, den)
                    else:
                        typ, *ids = args
                        f = Q(0)
                    j = 2 if typ == 5 else 1
                    assert f == 0 or Q(2, 9) <= f <= 1-Q(7, 6)/(A-j)
                    beta = (1-f)*(1-j/A)
                    if typ == 1:
                        i, = ids
                        h(i, w)
                    elif typ == 2:
                        i, b, a = ids
                        assert a in (p, q)
                        c = (i, b, a)
                        perimeter(c, (1-beta)*w)
                        u(-2*(1-beta)*w)
                        h(i, beta*w)
                        h(b, beta*w)
                    else:
                        assert typ == 5
                        i, = ids
                        excess(cycles[i], (1-beta)*w)
                        for a in cycles[i]:
                            h(a, beta*w)
                    M(-w)
                    coef = 2*f*f + 24*f*(1-f)/7
                    N((coef-1)*w)
                    D((5+coef*(j*j/B-2*j))*w)
                case "m" | "aM":
                    assert len(args) == n and min(args) >= 0
                    mass = [(i, Q(a, sum(args))) for i, a in enumerate(args) if a]
                    assert mass
                    factor = (2*A+1)**2 if code == "m" else 4
                    for (i, a), (j, b) in combinations(mass, 2):
                        d(i, j, factor*w*a*b)
                    if code == "m":
                        for i, a in mass:
                            z(i, (2*A+1)*w*a)
                        u(-A*(A+1)*w)
                        M(-A*w)
                        V(-w)
                        N(-(A+B-5)*w)
                        D(A*B*w)
                    else:
                        u(-w)
                        k(-w)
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

        for c in cycles:
            excess(c, SCALE)
        M(-2*SCALE)
        for row in rows:
            collect(row)
        upper = C["u"] + sum(max(0, v) * ceilings.get(j, 1)
                             for j, v in C.items() if j != "u")
        if upper < 0:
            return "pudełko"
        eps = SCALE // 10000
        for i in range(p):
            if i in special:
                M(eps)
                h(i, -eps)
                d(i, special[0], eps)
            else:
                ell(i, eps)
        return projection(C, colors, special, A, B, eps)

    def visit(node, bounds):
        if isinstance(node[0], list):
            return Counter([leaf(node, bounds)])
        i, r, left, right = node
        assert type(i) is int and type(r) is int
        assert 0 <= i < p and 0 <= r <= GRID
        return visit(left, bounds + [(i, r, 1)]) + visit(right, bounds + [(i, r, 0)])

    return visit(tree, [])


def projection(C, colors, special, A, B, eps):
    """Sprawdza resztę przez rzut na trzy pozycje z błędem do eps razy F."""
    norm = sum(abs(v) for j, v in C.items() if j != "u")
    assert 20*norm < eps, ("reszta", norm, C.most_common(5))
    vertices = [(1/(2*b-1), (b-A)/(2*b-1)) for b in [A, B]]
    bits = {colors[i] for i in special}
    ends = [0] if len(bits) == 2 else [0, 2*bits.pop()-1]
    for m, v in vertices:
        for sign in ends:
            diff = sign*(1-m)
            ds = ((1+m+diff)/2, (1+m-diff)/2)
            result = C["u"] + m*C["M"] + v*sum(C[i] for i in special)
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
    assert len(set(CASES)) == len(CASES) == 12
    with gzip.open(HERE / "trojki.json.gz", "rt", encoding="utf-8") as f:
        data = json.load(f)
    assert set(data) == set(CASES)
    total = Counter()
    count = 0
    for key in CASES:
        ends = [5, 6, 7] if key != "triangle" else [5, 6, Q(13, 2), 7]
        for lo, hi, tree in zip(ends[:-1], ends[1:], data[key], strict=True):
            total += verify(key, Q(lo), Q(hi), tree)
            count += 1
    print(f"Układy {len(CASES)}, drzewa {count}, "
          f"liście {total.total()}, w tym {dict(total)}.")
