"""Sprawdzenie nierówności w dowodzie dla krawędzi z dwoma zakazami S."""

from fractions import Fraction as F
from itertools import product
from math import isqrt

if not __debug__:
    raise SystemExit("Uruchom bez -O.")


def intervals():
    # r = 2/(t-1). Dla t=2,...,5 wartości pojedyncze.
    for t in range(2, 6):
        yield F(2, t-1), F(2, t-1)
    for i in range(8):
        yield F(i, 20), F(i+1, 20)


def check_gain(A, B, D, L, H):
    """Górne ograniczenie przez styczne na prostokątach."""
    u = (1 + H) / 2
    assert A > 0 and B > 0
    values = sorted({F(i, 16) for i in range(9)} | {H / 2})
    ranges = list(zip(values, values[1:]))

    def small(x):
        return min(x, H / 2)

    def tangent(pair, x):
        mid = sum(pair) / 2
        h = mid + small(mid)
        d = A+B*h
        return h/d + A*(x+small(x)-h)/d**2

    for ix, iy in product(ranges, repeat=2):
        for x, y in product(ix, iy):
            R = 2*(x*y-small(x)*small(y))
            bound = L*(tangent(ix, x)+tangent(iy, y)) - D*R/(H*(A+B*u))
            assert bound <= 1, (L, A, B, x, y, bound)


def check(r0, r1):
    L0, L1 = 5+3*r0, 5+3*r1
    s2 = F(1, 24) - F(3, 4)/(L1*(L1+1))
    s = F(1+isqrt(s2.numerator*10**10//s2.denominator), 10**5)
    assert s*s >= s2
    H = s/(1-s)
    u = (1+H)/2
    assert H < F(1, 4)
    c = F(3, 2)
    assert 4 <= L0*(1-H)
    assert c*(c+2*r1) <= L0*(1-H)
    assert 2*(r1+c) <= L0
    A_same = 2*(4+r0-2/(1-H))
    A = c*(L0-1-(c+2*r0)/(1-H))
    B = c+2*r0
    check_gain(A_same, F(2), 4+r0, L1, H)
    check_gain(A, B, L0-1, L1, H)

    S = s2/(1-s2)
    for j in range(500):
        z, z1 = F(j, 500), F(j+1, 500)
        upper = min(F(1, 2-z1), H/z if z else u)
        eta = 4*s2
        if upper >= F(1, 3):
            def bound(l):
                return (9*S+(1-3*z)*l)/(2+l)
            eta = max(eta, bound(F(1, 3)), bound(upper))
        eta = min(H, 1-z, eta)
        eta0 = min(eta, 4*s2/(1-H))
        V = L0*(1-eta-eta0)-2*(1+r1)-2*z1
        assert V >= 0, (L1, z, V)
        # b = 0, .1, ..., 1.5. Dolna granica na obu końcach z.
        def reserve(b, y):
            return (V+r0+b*(L0-1)*y-b*(2*r1+b)
                    -A*y-max(F(0), B-r0-b)*u*y)
        assert any(min(reserve(F(i, 10), y) for y in (z, z1)) >= 0
                   for i in range(16)), (L1, z, 'reserve')


if __name__ == "__main__":
    for count, args in enumerate(intervals(), 1):
        check(*args)
    print(f"OK: {count} zakresów r, {count * 500} zakresów z.")
