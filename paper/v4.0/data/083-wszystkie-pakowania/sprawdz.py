"""Kontrola profili, tożsamości i osiągalności w 083. Rachunek wymierny."""
from fractions import Fraction as Q
from itertools import product


def wartosc(a, b):
    s = b / (2 * a)
    assert 0 <= s <= Q(1, 2)
    return a * (1 - s * s) + b * (1 + s)


def wzor(n, t, v):
    if n % 2:
        return (n - 1) * t + (t - v) ** 2 / (4 * ((n - 2) * t + v))
    return n * t - 2 * v + v**2 / (n * t - 4 * v)


def profil(cykle, barwy):
    wynik = dict(AB=0, AS=0, BS=0)
    krawedzie = set()
    for c in cykle:
        for i, x in enumerate(c):
            y = c[i - 1]
            krawedzie.add(tuple(sorted((x, y))))
            if barwy[x] != barwy[y]:
                wynik["".join(sorted((barwy[x], barwy[y])))] += 1
    assert len(krawedzie) == 5 * len(cykle)
    return tuple(wynik.values())


def zgodne(cykle, barwy):
    for c in cykle:
        b = [barwy[x] for x in c]
        if b.count("S") != 1 or any(b[i - 1] == x for i, x in enumerate(b)):
            return False
    return True


para = [(0, 1, 2, 3, 4), (1, 3, 0, 2, 5)]
trojka = [(0, 1, 2, 3, 4), (0, 3, 5, 1, 6), (1, 4, 6, 3, 7)]
assert profil(para, "ABBABA") == (8, 0, 0)
assert profil(trojka, "ABABAASA") == (10, 2, 2)
for rodzina in (para, trojka):
    n = 1 + max(map(max, rodzina))
    assert not any(zgodne(rodzina, b) for b in product("ABS", repeat=n))
    bez_drugiego = rodzina[:1] + rodzina[2:]
    assert any(zgodne(bez_drugiego, ("A",) + b) for b in product("ABS", repeat=n - 1))

licznik = 0
for n, i, j in product(range(4, 24), range(18), range(19)):
    v, q = Q(i, 7), Q(j, 11)
    t = (3 if n == 5 else 2) * v + q
    if not t:
        continue
    a, b = ((n - 2) * t + v, t - v) if n % 2 else (n * t - 4 * v, 2 * v)
    assert wartosc(a, b) == wzor(n, t, v)
    assert wzor(n, t, v) - (n - 1) * t >= 0
    if n == 5:
        assert wzor(n, t, v) - 4*t - (4*t-8*v)/49 == (t-9*v)**2/(196*(3*t+v))
    licznik += 1

for i, j in product(range(40), repeat=2):
    if i + j == 0:
        continue
    p, r = Q(i, 13), Q(j, 17)
    v, t = p + r, 2*p + 3*r
    dol = wartosc(8*p+10*r, 2*r)
    gora = 4*t + (t-2*v)/10
    assert dol == 4*t + r*r/(2*t+4*v)
    assert gora == 49*t/12 - p/6 - 3*r/20
    assert wzor(5,t,v) - gora == (9*v*v-t*t)/(20*(3*t+v))
    assert gora - dol == 4*p*r/(5*(8*p+10*r)) < t/100
    licznik += 1
print("OK, para i trójka oraz", licznik, "profili wymiernych.")
