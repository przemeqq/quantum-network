"""Kontrola (3), przejść między przedziałami i przykładów z dwiema długościami."""

from fractions import Fraction as F
from itertools import product


if not __debug__:
    raise SystemExit("Uruchom bez -O.")

half, z0 = F(1, 2), F(26, 25)
s0, s1 = F(2, 5), F(43, 100)
assert z0*s1 < half and (z0-1)/2 == F(1, 50)
assert (1-s0-2*s0*s0)/3 == F(7, 75) < s1*s1*2/3
for c, B in ((s0, s0*s0), (s1, s1*s1*2/3)):
    assert B/50 < (half-z0*c)**2/z0
assert ((z0+1)*s1*s1+1/(4*z0))/(1-s1*s1) > 1-F(49, 200)


def energy(weight, points, d):
    return sum(weight[i]*weight[j]*d[points[i]][points[j]]
               for i in range(len(points)) for j in range(i))


def compare(z, l, q, X, Y, phi, g3, g, gap):
    K = 1+(l-1)*q
    r = (z-1)/(2*(l-1))
    assert 0 <= q <= 2*r < 1 and K <= z
    e = (1-q)*(X-2)+q*(Y-2*l)
    R, S = gap+l*X+Y-l+1, phi+l*Y-l*(l-1)
    original = ((1-q)**2*X+q*q*S+q*(1-q)*R
                +(z-K)*((1-q)*(g3+X+1)+q*(g+Y+1))+(z-K)**2)
    transformed = (z*(z+1+e)+q*q*phi+q*(1-q)*gap
                   +(z-K)*((1-q)*g3+q*g))
    assert original == transformed
    if q == r:
        assert z-K == (l-1)*q


cases = examples = 0
for den, l in product((2, 3, 5, 23, 24, 25, 26, 100, 10000), range(2, 32)):
    z = 1+F(1, den)
    r = (z-1)/(2*(l-1))
    for q, values in product((F(0), r/2, r, 2*r), (
            (2, 2*l, 0, 0, 0, 0),
            (F(15, 7), 2*l+F(1, 2), F(1, 9), F(2, 3), 0, -F(1, 5)),
            (F(13, 5), 2*l+F(3, 4), 2, F(4, 5), F(1, 3), F(2, 5)))):
        compare(z, l, q, *values)
        cases += 1
    s = 1/(2*z)
    D, U = 1-s*s, (1+s)/2
    d = [[0, D, U], [D, 0, U], [U, U, 0]]
    T, C = [2, 0, 1], [2]+[0, 1]*l
    def perimeter(points):
        return sum(d[points[i-1]][p] for i, p in enumerate(points))
    assert (1-r)*3+r*(2*l+1) == z+2
    assert (1-r)*perimeter(T)+r*perimeter(C) == z+1+1/(4*z)
    for q in (F(0), r, 2*r):
        extra = z-1-(l-1)*q
        w = [1-q]*3+[q]*(2*l+1)+[extra]*2
        assert 4*energy(w, T+C+[0, 1], d) == (sum(w))**2
    examples += 1

print(f"OK. Testy tożsamości: {cases}. Przykłady z równością: {examples}.")
