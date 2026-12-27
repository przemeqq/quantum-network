"""Sprawdza wszystkie drzewa z certyfikat.json. Tylko biblioteka standardowa."""

import json
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise SystemExit("Uruchom bez -O.")


def kappa(s):
    return s*s/(1-s*s)


def target(k, s):
    return s/(1-s)+(k-1)*(2*s-F(1, 2))**2/(1-s*s)


def check_colours(k, start, end):
    for j in range(start, end):
        a, b = F(j, 1000), F(j+1, 1000)
        e = target(k, a)
        if e >= 1:
            continue
        if k == 3:
            U = 1/(2*(1-b))
            v = min((4+e)/5, (2+e-U)/2)
        else:
            v = (2+e)/3
        assert 0 < v < 1 and (1+(F(25, 4)*kappa(b)+1-v)/3)**2/2 < v


def cases(n):
    for d in range(1, n//2+1):
        for bits in product((0, 1), repeat=n):
            if bits[0] != 0 or bits[d] != 1:
                continue
            if bits > tuple(1-bits[(d-i) % n] for i in range(n)):
                continue
            bad = [i for i in range(n) if bits[i] == bits[(i+1) % n]]
            if len(bad) == 1 or (n == 7 and len(bad) == 3 and
                                 all(i not in (0, d) and (i+1) % n not in (0, d)
                                     for i in bad)):
                yield str(d)+'-'+''.join(map(str, bits)), d, bits


def verify(tree, k, d, bits, s0, s1):
    n = len(bits)
    pairs = list(combinations(range(n), 2))
    index = {p: i for i, p in enumerate(pairs)}
    K, C = len(pairs), len(pairs)+1  # kappa i stała

    def p(i, j):
        return index[min(i, j), max(i, j)]

    edges = ([p(i, (i+1) % n) for i in range(n)] if k != 5
             else [p(i, i+1) for i in range(2, n-1)])

    def mass(u):
        assert len(u) == n and all(type(a) is int and a >= 0 for a in u)
        m = sum(u)**2
        return [(C, -m), (K, -m)] + [
            (p(i, j), 4*u[i]*u[j]) for i, j in pairs if u[i] and u[j]
        ]

    # Każdy wiersz ma postać sum(c*x[i]) <= 0. Stała ma x[C]=1.
    rows = []
    for l in range(5):
        t = s0+(s1-s0)*l/4
        a = F(17*k-13, 4)-(2*k-3)*(t+1/t)/2
        b = F(k-1, 4)-(2*k-3)*t/2
        rows.append([(K, a), (C, b+len(edges)-1)] + [(i, -1) for i in edges])
    rows.append([(C, 1), (p(0, d), -1)])
    for i, j, l in combinations(range(n), 3):
        for x, y, z in [(i, j, l), (i, l, j), (j, l, i)]:
            rows.append([(p(x, y), 1), (p(x, z), -1), (p(y, z), -1)])
    for i in range(n):
        if i in (0, d):
            continue
        a, b = (0, d) if bits[i] == 0 else (d, 0)
        rows.append([(p(i, a), 1), (p(i, b), -1)])
        distances = [(p(i, 0), 1), (p(i, d), 1)]
        rows.append(distances + [(C, -1/(1-s1))])
        for t in (s0, (s0+s1)/2, s1):
            z = 1/(2*t)
            rows.append(distances + [(C, -1-1/(4*z)), (K, -z-1-1/(4*z))])
    for u in product((0, 1), repeat=n):
        if sum(u) >= 3:
            rows.append(mass(u))

    pt = []
    for i, j, l, r in combinations(range(n), 4):
        factors = [(p(i, j), p(l, r)), (p(i, l), p(j, r)), (p(i, r), p(j, l))]
        for a in range(3):
            pt.append(factors[a:]+factors[:a])

    def row(tag, box):
        if isinstance(tag, list):
            return mass(tag)
        assert type(tag) is int and tag >= 0
        if tag < len(rows):
            return rows[tag]
        mask, j = divmod(tag-len(rows), len(pt))
        assert 0 <= mask < 8
        out = []
        for l, (x, y) in enumerate(pt[j]):
            bit = (mask >> (2-l)) & 1
            sign = 1 if l == 0 else -1
            u = box[x][bit if l == 0 else 1-bit]
            v = box[y][bit]
            out.extend([(x, sign*v), (y, sign*u), (C, -sign*u*v)])
        return out

    def visit(t, box):
        if type(t[0]) is int:
            j, left, right = t
            assert 0 <= j < K
            a, b = box[j]
            m = (a+b)/2
            lbox, rbox = box.copy(), box.copy()
            lbox[j], rbox[j] = (a, m), (m, b)
            return visit(left, lbox)+visit(right, rbox)
        coeff = [0]*(C+1)
        for tag, weight in t:
            assert type(weight) is int and weight > 0
            for j, v in row(tag, box):
                coeff[j] += weight*v
        assert sum(min(c*a, c*b) for c, (a, b) in zip(coeff, box, strict=True)) > 0
        return 1

    return visit(tree, [(F(0), F(1))]*K+[(kappa(s0), kappa(s1)), (F(1), F(1))])


data = json.loads(Path(__file__).with_name("certyfikat.json").read_text(encoding="utf-8"))
for k, start, end in [(3, 327, 382), (4, 327, 402), (5, 360, 389)]:
    check_colours(k, start, end)
    patterns = list(cases(2*k+1)) if k < 5 else [('path', 1, (0, 1, 0, 1, 0, 0, 1, 0))]
    count = sum(verify(data.pop(tag), k, d, bits, F(start, 1000), F(end, 1000))
                for tag, d, bits in patterns)
    print(f"OK: k={k}, drzewa {len(patterns)}, liście {count}")
assert not data
