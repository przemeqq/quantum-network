"""Dokładne rachunki z 057. Certyfikaty przypadków są w pracach 023–043."""

from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise SystemExit("Uruchom bez -O.")


def target(x):
    return (x-1)**2 / (4*(3*x+1))


def slope(a, b):
    return F(1, 12) - 4/(3*(3*a+1)*(3*b+1))


# §1. Tożsamość dla list, osobno współczynnik stały i przy u.
for j in range(3, 49):
    L = F(3*j+1, j-1)
    for D in (F(1), F(7, 8)):
        M = ((L+1)*(1-D)+1/(4*L))/D
        assert D*(4*j+(j-1)*M) == 4*j+target(F(j))
        for r in range(1, j+1):
            for u in (F(0), F(1, 12)):
                e = (4+u)/D-4
                delta = M-e
                bound = (r-1)*M+(j-r)*delta
                assert D*(4*r+bound)+(j-r)*(4+u) == 4*j+target(F(j))
                if r == 2:
                    assert bound+e == 2*M+(j-3)*delta

# §2. Przedziały z odrębnych dowodów, a następnie dwa koszty świadków.
assert sorted([9, 10, 11, *range(12, 27), *range(27, 48)]) == list(range(9, 48))
assert 2*F("10.2")+F("5.6")*F(".637") <= 27-3
assert 25 <= 27-2
assert 37+F("7.6") <= 48-3
assert 46 <= 48-2

# §3. Wierzchołki grafu incydencji oznaczone indeksami cykli. Elementy
# ciągu 0,...,p-1 to kolejne cykle ścieżki, p,p+1 to świadkowie zewnętrzni.
for p in (1, 3, 5, 7):
    for left, right in product(range(p+2), repeat=2):
        path = list(range(p))
        used = set(path) | {left, right}
        if left >= p:
            path.insert(0, left)
        if right >= p and right != left:
            path.append(right)
        assert len(path) == len(set(path)) and set(path) == used
assert F(3, 12)-target(F(3)) == F(3, 20)

# §4. Po pomnożeniu wzorów przez (3j+1)(3j+4)(3τ+1) stopnie
# wielomianów w j oraz τ-j są najwyżej 4. Wystarcza pięć wartości każdej.
for j, h in product(map(F, range(9, 14)), (F(n, 6) for n in range(1, 6))):
    tau = j+h
    assert target(tau)-target(j) == slope(j, tau)*h
    assert target(j+1)-target(tau) == slope(tau, j+1)*(1-h)
    width = 4/((3*j+1)*(3*j+4)*(3*tau+1))
    assert slope(tau, j+1)-slope(j, tau) == width
    error = (1-h)*target(j)+h*target(j+1)-target(tau)
    assert error == h*(1-h)*width
assert 28*31*28 == 24304
print("OK. 057 · listy, świadkowie i wzory dla rzeczywistego ilorazu.")
