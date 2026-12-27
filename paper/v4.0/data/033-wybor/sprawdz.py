"""Sprawdza czteropunktowy przykład i porządki wyboru S."""
from fractions import Fraction as Q
from itertools import permutations

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

a, w = Q(9, 50), Q(229, 250)
b, h = 2*a*w, a + w - 1
D = 1 - h*h/b
p = ((0, 1, a, a), (1, 0, w, w), (a, w, 0, b), (a, w, b, 0))
for i, j, k, l in permutations(range(4)):
    assert 0 < p[i][j] <= 1
    assert p[i][j] <= p[i][k] + p[k][j]
    assert p[i][j]*p[k][l] <= p[i][k]*p[j][l] + p[i][l]*p[j][k]

c = h/(b - h*h)
v = c*(a-w)/2
z = ((1-c)/2+v, (1-c)/2-v, c/2, c/2)
assert min(z) >= 0 and sum(z) == 1
assert 4*D*sum(z[i]*z[j]*p[i][j] for i in range(4) for j in range(i)) == 1
assert D == Q(1113, 1145) and c == Q(1000, 3339)
assert 4*D*(2+2*w+b) - Q(841, 52) == Q(1622147, 186062500) > 0


def wybor(kolejnosc):
    S = set()
    for i in kolejnosc:
        if i-1 not in S and i+1 not in S:
            S.add(i)
    return S


def sukces(S):
    return all((i in S) != (i+1 in S) for i in range(4))


assert wybor((0, 3, 1, 2, 4)) == {0, 3}
assert not sukces({0, 3}) and sukces({0, 2, 4})
n = sum(sukces(wybor(o)) for o in permutations(range(5)))
assert 0 < n < 120
print(f"OK. 120 porządków. Sukces dla {n}, niepokryta krawędź dla {120-n}.")
