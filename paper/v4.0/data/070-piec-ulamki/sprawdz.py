"""Kontrola trójek, czwórek i konfiguracji zachłannych z pracy 070."""
import gzip
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from runpy import run_path


ROOT = Path(__file__).resolve().parent
TRIPLES = run_path(str(ROOT.parent / "027-trzy-pieciokaty" / "sprawdz.py"))
FOUR = run_path(str(ROOT.parent / "034-sciezka-trzy" / "sprawdz.py"))
CASES4 = tuple(key for key in FOUR["cases"](4) if key.startswith(("joint", "middle", "far")))
GREEDY = ("DD_0", "DJ_0", "DJ_1", "DY_0", "DY1_0")
K, M, DELTA = (-1, -1), (-2, -2), (-3, -3)
SCALE = 10**17
A = Q(49, 10)
BOUND = Q(18, 1000)
FEE = Q(1, 2)
N = 12


def pattern(key):
    if key in CASES4:
        return (*FOUR["pattern"](key), [])
    if key not in GREEDY:
        return (*TRIPLES["pattern"](key), [])
    kind, bit = key.split("_")
    colors = dict.fromkeys(range(3 if kind == "DY1" else 4), 0)

    def new(color):
        i = len(colors)
        colors[i] = color
        return i

    cycles = [(0, new(1), 2 if kind == "DY1" else new(0), new(1), 1),
              (1, new(1), new(0), new(1), 2)]
    order, special, heights = [], [0], [(1, 0)]
    if kind == "DD":
        cycles.append((2, new(1), new(0), new(1), 3))
        special.append(3)
        heights += [(2, 1), (2, 3)]
    elif kind != "DY1":
        if kind == "DJ":
            colors[3] = 1
            cycles.append((3, 2, new(1), new(0), new(1)))
        else:
            cycles.append((3, new(1), 2, new(1), new(0)))
        v = cycles[-1][-1]
        order = [(3, v) if bit == "0" else (v, 3)]
        special.append(order[0][0])
    return cycles, colors, order, special, heights


def check(key, tree, large):
    cycles, colors, order, special, heights = pattern(key)
    p = len(colors)
    q = p+1
    colors[p], colors[q] = 0, 1
    n = len(colors)
    assert all(len(set(c)) == 5 and all(colors[v] == colors[c[0]] ^ (i % 2)
               for i, v in enumerate(c)) for c in cycles)
    H = Q(436 if large else 160, 1000)
    U = (1+H)/2
    kmax = Q(101, 1000) if large else BOUND
    groups = [2 if i in special else colors[i] for i in range(n)]

    def leaf(rows, bounds):
        r = Counter()

        def d(i, j, a):
            assert 0 <= i < n and 0 <= j < n
            if i != j:
                r[min(i, j), max(i, j)] += a

        def unit(a):
            d(p, q, a)

        def ell(i, a):
            d(i, p+colors[i], a)

        def t(i, a):
            unit(a)
            d(i, q-colors[i], -a)

        def h(i, a):
            ell(i, a)
            t(i, -a)

        def x(i, a):
            ell(i, a)
            t(i, a)

        def excess(c, a):
            for i, j in zip(c, c[1:]+c[:1]):
                d(i, j, a)
            unit(-4*a)

        for c in cycles:
            excess(c, SCALE)
        r[M] -= (len(cycles)-1)*SCALE
        if key in CASES4:
            r[DELTA] -= Q(17, 4)*SCALE
        elif key in GREEDY:
            r[DELTA] -= (N-len(cycles))*SCALE
        elif not large:
            r[DELTA] += FEE*SCALE
        for weight, tag, *args in rows:
            assert type(weight) is int and weight >= 0 and all(type(i) is int for i in args)
            a = -weight
            match tag:
                case "m":
                    assert len(args) == n and min(args) >= 0
                    for i, j in combinations(range(n), 2):
                        d(i, j, 4*a*args[i]*args[j])
                    unit(-a*sum(args)**2)
                    r[K] -= a*sum(args)**2
                case "mp":
                    assert len(args) == n and min(args) >= 0
                    sums = [sum(w for w, g in zip(args, groups) if g == j) for j in range(3)]
                    assert sums[0] == sums[1] == sums[2] > 0
                    v = Q(a, sums[0]**2)
                    for i, j in combinations(range(n), 2):
                        b, c = groups[i], groups[j]
                        if b == c == 2:
                            factor = Q(1, 5)
                        elif 2 in (b, c):
                            factor = 1
                        else:
                            factor = A if b == c else 5
                        d(i, j, v*factor*args[i]*args[j])
                    unit(-6*a)
                    r[M] -= a
                case "t":
                    i, j, b = args
                    d(i, j, a)
                    d(i, b, -a)
                    d(j, b, -a)
                case "d" | "n":
                    i, j = args
                    d(i, j, a if tag == "d" else -a)
                    if tag == "d":
                        unit(-a)
                case "M":
                    r[K] += a*(A+Q(21, 20))
                    unit(Q(a, 20))
                    r[M] -= a
                case "k" | "lo":
                    if tag == "k":
                        r[K] += a
                        unit(-a*kmax)
                    else:
                        assert large
                        r[K] -= a
                        unit(a*BOUND)
                case "dn":
                    r[DELTA] -= a
                case "cap":
                    assert not large
                    r[DELTA] += N*a
                    r[M] -= a
                case "c":
                    i, = args
                    x(i, a)
                    unit(-a)
                case "r":
                    i, j = args
                    assert (i, j) in order
                    x(j, a)
                    x(i, -a)
                case "hh":
                    i, j = args
                    assert (i, j) in heights
                    h(i, a)
                    h(j, -a)
                case "tr":
                    i, z = args
                    u = Q(z, 10)
                    assert key in GREEDY and 0 < u <= 2*(A-2)/5
                    h(i, a*u)
                    ell(i, -a*u*(1+u)/A)
                    r[DELTA] -= a
                case "w" | "g" | "dd":
                    idx, *rest = args
                    c = cycles[idx]
                    if tag == "dd":
                        excess(c, a)
                        r[M] -= a
                        r[DELTA] += a
                    elif tag == "w":
                        excess(c, 2*a)
                        unit(6*a)
                        for i, j in combinations(c, 2):
                            d(i, j, -a)
                    else:
                        z = Q(rest[0], 2)
                        assert z >= 2
                        excess(c, 2*a)
                        for i in c:
                            h(i, (z-2)*a)
                        r[K] -= a*(z+Q(1, 2))**2
                        unit(Q(-a, 4))
                case "b":
                    i, z, up = args
                    assert (i, z, up) in bounds
                    v = a if up else -a
                    x(i, v)
                    unit(Q(-v*z, 10000))
                case "o3" | "p3" | "a3" | "l3" | "rv1" | "rv2":
                    i, j, *rest = args
                    assert 0 <= i < p and 0 <= j < p
                    same = colors[i] == colors[j]
                    if tag == "l3":
                        z, = rest
                        assert same and (i, z, 0) in bounds
                        u = Q(z, 10000)
                        d(i, j, a)
                        ell(i, -a)
                        ell(j, -a)
                        t(j, a*u)
                        h(j, a*max(0, (u-H)/2))
                    elif tag in ("rv1", "rv2"):
                        lo, hi = rest
                        assert lo == 0 or (i, lo, 0) in bounds
                        assert hi == 10000 or (i, hi, 1) in bounds
                        b, c = Q(lo, 10000), Q(hi, 10000)
                        near, far = min(c, (c+H)/2), min(1, 1+(H-b)/2)
                        d(i, p+colors[j], a)
                        d(i, j, -a)
                        if tag == "rv1":
                            t(j, -a*(near if same else far))
                            ell(j, -a*(far if same else near))
                        else:
                            assert not same
                            t(j, -a*(1+min(c, H)))
                            h(j, -a*near)
                    else:
                        assert not same
                        d(i, j, a)
                        unit(-a)
                        t(i, a)
                        if tag == "o3":
                            h(j, -a*U)
                        elif tag == "p3":
                            ell(i, -a*H)
                        else:
                            z, = rest
                            assert (i, z, 1) in bounds
                            b = Q(z, 10000)
                            t(j, a*(1-b))
                            h(j, -a*min(b, (b+H)/2))
                case _:
                    raise ValueError(tag)

        # Resztę oceniamy na przedziałach albo przez projekcję z pracy 031.
        def cap():
            upper = r[p, q]+max(0, r[K])*kmax+max(0, r[M])+2*max(0, r[DELTA])
            upper += sum(max(0, v) for ij, v in r.items() if ij not in (K, M, DELTA, (p, q)))
            return upper
        if cap() <= 0:
            return "przedziały"
        original = r.copy()
        v = SCALE // 10000
        for i in range(p):
            if i not in special:
                ell(i, v)
        r[M] += v
        h(special[0], -v)
        for i in special[1:]:
            d(special[0], i, v)
        r[DELTA] += v
        if cap() <= 0:
            return "zapas"
        r = original
        s = special[0]
        proj = [s if i in special else p+colors[i] for i in range(n)]
        errors, reduced = Counter(), Counter()
        for (i, j), v in r.items():
            if i < 0:
                continue
            b, c = proj[i], proj[j]
            if b == j:
                errors[i] += v
            elif c == i:
                errors[j] += v
            else:
                if i != b:
                    errors[i] += abs(v)
                if j != c:
                    errors[j] += abs(v)
                if b != c:
                    reduced[min(b, c), max(b, c)] += v
        v, w = reduced[s, p], reduced[s, q]
        for j in special[1:]:
            if colors[j] != colors[s]:
                errors[j] += abs(v-w)
                v = w = Q(v+w, 2)
                break
        assert r[DELTA] <= 0 and r[K] == 0 and all(b <= 0 for b in errors.values()), (key, r[DELTA], r[K], errors)
        assert v == w == -r[M] == -reduced[p, q] and v >= 0, (key, v,w,r[M],reduced[p,q])
        return "projekcja"

    def walk(node, bounds):
        if isinstance(node[0], list):
            return Counter([leaf(node, bounds)])
        i, z, left, right = node
        assert type(i) is int and 0 <= i < p and type(z) is int and 0 <= z <= 10000
        return walk(left, bounds+[(i, z, 1)])+walk(right, bounds+[(i, z, 0)])

    return walk(tree, [])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Uruchom bez opcji -O.")
    # Zależności liczbowe w dowodzie.
    tau = 3 + Q(2, 19)
    assert 3 + 4/(tau-1) == A
    assert Q(19, 4)*(tau-3) == FEE
    assert Q(19, 4)-FEE == Q(17, 4)
    assert (Q(19, 4)+FEE)/N <= Q(1, 2)
    assert N-5 <= 2*Q(19, 4)-FEE
    assert Q(11, 109) < Q(101, 1000)
    for k, height in ((BOUND, Q(16, 100)), (Q(101, 1000), Q(436, 1000))):
        assert k*(1+2*height) <= height**2
    assert (12*A-1)*BOUND >= 1
    assert Q(94, 9)-Q(34, 9)*(A-2) < 0
    assert -Q(23, 72)+Q(34, 9)*(Q(1, 8)-1/(4*A)) < 0
    for k in (0, BOUND):
        low = (A+Q(21, 20))*k+Q(1, 20)
        assert low >= 8*k
    assert 6*Q(101, 1000)+Q(1101, 20000) < 1

    total = Counter()
    with gzip.open(ROOT / "wagi.json.gz", "rt", encoding="utf-8") as file:
        data = json.load(file)
    for mode in ("s12", "b12", "g12"):
        for key in GREEDY if mode == "g12" else TRIPLES["CASES"]:
            tree = data.pop(f"{mode}_{key}")
            total.update(check(key, tree, mode == "b12"))
    assert not data
    with gzip.open(ROOT / "cztery.json.gz", "rt", encoding="utf-8") as file:
        data = json.load(file)
    assert len(CASES4) == 14
    for key in CASES4:
        total.update(check(key, data.pop(key), False))
    assert not data
    print(f"OK. 43 drzewa, {total.total()} liści. {dict(total)}")
