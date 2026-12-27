"""Sprawdza rogi prostokątów i oszacowania dla rozmiarów bloków kwadratów."""

from fractions import Fraction as Q

if not __debug__:
    raise SystemExit("Uruchom bez opcji -O.")

lo, hi = Q(500, 287), Q(500, 277)
r, mid = Q(197, 500), Q("1.7542")


def f(a, k):
    return max(Q(0), k-a)**2/k


def cap(a):
    return 4*a*a-2*a-2


def slope(a, m, capped):
    top = cap(a) if capped else f(a, m)
    return (f(a, m-1)+top-f(a, 2))/(4*(m-2))


assert 1 < lo < mid < hi < 2
for m in range(3, 10):
    assert slope(lo, m, False) < r
assert slope(mid, 10, True) < r
assert slope(mid, 10, False) < r
assert slope(hi, 11, True) < r
assert cap(hi) < 20*r
assert 1 - (lo/Q("2.10"))**2 < r
for a, z in ((hi, Q("2.05")), (Q(5000, 2831), Q("2.10"))):
    assert lo <= a <= hi
    gap = f(a, z)-f(a, 2)/2-r*(z-2)
    assert gap > 0
    print(f"OK. a={a}, z={z}, zapas {gap}.")
