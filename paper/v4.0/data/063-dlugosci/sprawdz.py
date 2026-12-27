"""Ścisłe porównania dla wszystkich długości z 063. Tylko biblioteka standardowa."""
from fractions import Fraction as Q


def porownania():
    # Górne końce kolejnych zakresów pochodzą z 054 i 058.
    # Ostatnia granica dla r=4 w 058 to 381/1000.
    dane = [(250, 277, 200), (277, 310, 250), (310, 325, 282),
            (325, 335, 293), (335, 345, 325), (345, 360, 348),
            (360, 370, 385), (370, 374, 396), (374, 377, 400),
            (377, 500, None)]
    z = Q(9, 4)
    koniec = 250
    testy = []
    for lo, hi, r100 in dane:
        assert koniec == lo < hi
        koniec = hi
        a = Q(500, lo)
        assert 1 <= a <= 2 < z < 3

        def f(v):
            return max(0, v - a) ** 2 / Q(v)

        c = 4 * a**2 - 2 * a - 2
        assert c >= 0 and f(z) > 0
        if r100 == 200:
            assert f(2) <= f(z) and z - 1 < 2
            continue
        if r100 is not None:
            r = Q(r100, 100)
            assert r > z
            c = min(c, f(r))
        for k in (3, 4, 5):
            gora = c if k == 5 else min(f(k), c)
            stosunek = (z - 1) * gora / (2 * (k - 1) * f(z))
            assert 0 <= stosunek < Q(499, 500)
            testy.append(stosunek)
    assert koniec == 500 and len(testy) == 27
    print(f"OK, {len(testy)} porównań, największy iloraz {max(testy)}.")


def przyklady():
    liczba = 0
    for h in (Q(17, 4), Q(43, 10), Q(19, 4), Q(5), Q(11, 2), Q(137, 5)):
        for m in range(7, 208, 2):
            if m <= 2 * h - 3:
                continue
            b = Q(17, 11)
            x, y = b * (m - h) / (m - 3), b * (h - 3) / (m - 3)
            w = h * b
            assert x > 0 and y > 0 and x + y == b and 3*x + m*y == w
            profil = (x + (m - 2)*y, x + y, x + y)
            assert profil == (w - 2*b, b, b)
            u = b / (2*(w - 2*b))
            p, q = 1 - u**2, (1 + u)/2
            assert profil[0]*p + sum(profil[1:])*q == w - b + b*u/2
            liczba += 1
    print(f"OK, {liczba} profili równości poza dawnym zakresem.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O.")
    porownania()
    przyklady()
