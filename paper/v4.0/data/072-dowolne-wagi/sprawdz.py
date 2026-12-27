"""Sprawdza certyfikaty nierówności dwóch cykli. Tylko liczby całkowite."""

import json
from itertools import combinations, combinations_with_replacement, product
from math import comb
from pathlib import Path


if not __debug__:
    raise SystemExit("Uruchom bez -O.")


# Formy liniowe w bazie 1, eta_0..2, tau, f_0..2, g_0..2.
# Jednomian x_i x_j ma numer 11*min(i,j)+max(i,j), a x_0=1.
# Sześć dodatkowych symboli od numeru 121 oznacza iloczyny z obcięciem.
def add(*args):
    a = {}
    for row in args:
        for i, v in row.items():
            a[i] = a.get(i, 0) + v
    return {i: v for i, v in a.items() if v}


def scale(k, v):
    return {i: c*k for i, c in v.items()}


def sub(v, *args):
    return add(v, scale(-1, add(*args)))


def mul(v, w):
    a = {}
    for i, vi in v.items():
        for j, wj in w.items():
            assert 0 <= i < 11 and 0 <= j < 11
            k = 11*min(i, j)+max(i, j)
            a[k] = a.get(k, 0) + vi*wj
    return a


def cases():
    for m in (1, 2, 3):
        opts = [("++", "+-", "-+") if i < m else ("--", "+-", "-+")
                for i in range(3)]
        for signs in product(*opts):
            for h in range(6 if m == 1 else 1):
                yield m, signs, h


def forms(m, signs, h):
    one, a, b, c, tau, d0, d1, d2, e0, e1, e2 = ({i: 1} for i in range(11))
    eta, f, g = (a, b, c), (d0, d1, d2), (e0, e1, e2)
    I = range(3)
    x, d = add(*eta), sub(one, tau)
    length = {(i, j): sub(one, eta[3-i-j]) for i, j in combinations(I, 2)}
    for i in I:
        length[i, 3], length[i, 4] = f[i], g[i]
    length[3, 4] = d
    linear = [one]
    for v in length.values():
        linear += [v, sub(one, v)]
    for i, j, k in combinations(range(5), 3):
        a, b, c = length[i, j], length[j, k], length[i, k]
        linear += [sub(add(a, b), c), sub(add(a, c), b), sub(add(b, c), a)]
    quadratic = []
    for i, j, k, l in combinations(range(5), 4):
        a = mul(length[i, j], length[k, l])
        b = mul(length[i, k], length[j, l])
        c = mul(length[i, l], length[j, k])
        quadratic += [sub(add(a, b), c), sub(add(a, c), b), sub(add(b, c), a)]

    p = [sub(add(f[i], g[i]), d) for i in I]
    cost = sub(add(*p, x), one, tau)
    linear += [cost, sub(x, cost), sub(scale(2, one), scale(3, x)), sub(x, tau)]
    linear += [sub(scale(2, one), scale(5, r)) for r in eta]
    quadratic.append(sub(scale(3, cost), mul(x, tau)))
    linear += [sub(p[0], p[1]), sub(p[1], p[2])]
    if m == 1:
        u = scale(3, sub(add(f[2], g[1]), f[1], g[2]))
        linear += [sub(u, scale(h, one)), sub(scale(h+1, one), u)]
    else:
        linear.append(sub(g[0], f[0]))

    # Nadwyżka z trzech kierunków Ptolemeusza dla boków i badanej krawędzi.
    slack = sub(add(*(mul(f[i], g[j]) for i in I for j in I if i != j)),
                mul(sub(scale(3, one), x), d))
    target = scale(2, add(mul(x, tau), slack))
    neighbours = sub(x, scale(3, tau))
    for i in I:
        L = {}
        for side, (v, other) in enumerate(((f, g), (g, f))):
            w = sub(one, v[(i+1) % 3], v[(i+2) % 3])
            L = add(L, w)
            if signs[i][side] == "+":
                linear.append(w)
                neighbours = add(neighbours, mul(v[i], w))
            else:
                linear.append(scale(-1, w))
            z = {121+3*side+i: 1}
            target = add(target, z)
            quadratic += [z, add(z, mul(sub(one, other[i]), add(w, eta[i])))]
        if i < m:
            linear.append(L)
            target = sub(target, L)
        else:
            linear.append(scale(-1, L))
    quadratic.append(neighbours)
    return target, linear, quadratic


def check_certificates():
    data = json.loads(Path(__file__).with_name("certyfikat.json").read_text(encoding="utf-8"))
    assert len(data) == 216
    count = [0, 0, 0]
    products = 0
    for case, (den, rows) in zip(cases(), data, strict=True):
        assert type(den) is int and den > 0
        target, linear, quadratic = forms(*case)
        left = {}
        for i, j, weight in rows:
            assert all(type(v) is int for v in (i, j, weight)) and weight > 0
            if i == -1:
                assert 0 <= j < len(quadratic)
                row = quadratic[j]
            else:
                assert 0 <= i <= j < len(linear)
                row = mul(linear[i], linear[j])
            left = add(left, scale(weight, row))
        assert left == scale(den, target), case
        count[case[0]-1] += 1
        products += len(rows)
    assert count == [162, 27, 27]
    print(f"OK. Tożsamości: {count}. Liczba składników: {products}.")


def polynomial(*args):
    a = [1]
    for v in args:
        out = [0]*(len(a)+len(v)-1)
        for i, x in enumerate(a):
            for j, y in enumerate(v):
                out[i+j] += x*y
        a = out
    return a


def check_bound():
    # v=t(1-t), B=6+17v, N=80 B (A-E), E=4v^2/B.
    v, B = [0, 1, -1], [6, 17, -17]
    N = [i-j for i, j in zip(polynomial([5, 32, 12], B),
                              polynomial([320], v, v), strict=True)]
    P = polynomial([1, 2], N, N)
    for i, x in enumerate(polynomial([51200], v, v, B)):
        P[i] -= x
    assert len(P) == 10
    coeff = [sum(x*2**(9-i)*comb(15-i, j-i) for i, x in enumerate(P) if i <= j)
             for j in range(16)]
    assert min(coeff) == 460800
    print(f"OK. Dolna granica współczynników po podstawieniu: {min(coeff)}.")


if __name__ == "__main__":
    check_bound()
    check_certificates()
