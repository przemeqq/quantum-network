"""Kontrola sklejenia zakresów i konstrukcji z 067."""
from fractions import Fraction as Q
from itertools import product


def zakresy():
    koniec = 327
    for lo, hi, v in [(327, 335, 293), (335, 345, 325), (345, 360, 348)]:
        assert koniec == lo < hi
        koniec = hi
        a = Q(500, lo)
        v = Q(v, 100)
        assert v > 2 and (v-a)**2 < 4*v*(2-a)**2
    assert koniec == 360
    print("OK, przedziały 058 pomiędzy 065 i 066.")


def trzy_punkty():
    liczba = 0
    for i in range(1, 20):
        s = Q(i, 40)
        d = 1 - s*s
        h = s / (1-s)
        a, u = 1/(2*s), (1+h)/2
        assert u == a*h and d*u == (1+s)/2
        assert 4*d*(a*a + 2*a*u) == (2*a+1)**2
        for j, k in product(range(13), repeat=2):
            x, y = h*j/12, h*k/12
            rhs = (1+x)*(1-y/h) + (1+y)*(1-x/h)
            assert 2 - rhs == ((1-h)*(x+y) + 2*x*y)/h
            liczba += 1
    print(f"OK, {liczba} podstawień do testu Ptolemeusza z trzema punktami.")


def rozne_dlugosci():
    liczba = 0
    for t in range(1, 18):
        for shift in range(14):
            lista = [4 + 2*((shift + i) % 14) for i in range(t)]
            for nu in range(t//2 + 1):
                w, b = sum(lista), 2*nu
                profil = [0, 0, 0]  # AB, AS, BS
                for i, n in enumerate(lista):
                    if i < b and i % 2:
                        # Drogi od A do B, przy wierzchołku A pierwszy krok do S.
                        for dlugosc in (2, n-2):
                            profil[0] += dlugosc - 2
                            profil[1] += 1
                            profil[2] += 1
                    else:
                        profil[0] += n
                assert w >= 4*b and profil == [w-2*b, b, b]
                s = Q(nu, w-4*nu)
                wynik = profil[0]*(1-s*s) + sum(profil[1:])*(1+s)/2
                assert wynik == w-2*nu + Q(nu*nu, w-4*nu)
                liczba += 1
    print(f"OK, {liczba} profili przy różnych długościach parzystych.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O.")
    zakresy()
    trzy_punkty()
    rozne_dlugosci()
