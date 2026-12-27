"""Sprawdza dokładnie przykłady ostre i wszystkie sklejenia dwóch kwadratów."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, count, permutations, product


def para(a, b):
    return (a, b) if a <= b else (b, a)


def krawedzie(cykl):
    assert len(cykl) >= 3 and len(set(cykl)) == len(cykl), cykl
    return {para(a, b) for a, b in zip(cykl, cykl[1:] + cykl[:1])}


def polacz(sciezka, druga):
    assert sciezka[0] == druga[0] and sciezka[-1] == druga[-1]
    return (*sciezka, *druga[-2:0:-1])


def podzial(krawedzie_grafu, kolor):
    return Counter(para(kolor[a], kolor[b]) for a, b in krawedzie_grafu)


def sprawdz_metryke(liczba_krawedzi):
    r = Fraction(1, liczba_krawedzi - 4)
    odleglosci = {(0, 1): 1 - r**2, (0, 2): (1 + r) / 2, (1, 2): (1 + r) / 2}

    def d(a, b):
        return odleglosci.get(para(a, b), Fraction(0))

    assert all(0 < odleglosc <= 1 for odleglosc in odleglosci.values())
    for a, b, c in product(range(3), repeat=3):
        assert d(a, b) <= d(a, c) + d(c, b)
    for a, b, c, e in product(range(3), repeat=4):
        assert d(a, b) * d(c, e) <= d(a, c) * d(b, e) + d(a, e) * d(b, c)

    # Te sześć wektorów wyznacza wszystkie współczynniki formy kwadratowej.
    for x, y, z in product((0, 1), repeat=3):
        if sum((x, y, z)) in (1, 2):
            suma = x * y * d(0, 1) + x * z * d(0, 2) + y * z * d(1, 2)
            zapas = (x + y + z) ** 2 - 4 * suma
            assert zapas == (r * (x + y) - z) ** 2 + (1 - r**2) * (x - y) ** 2
    return odleglosci


def sprawdz_konstrukcje(n, t):
    u, v = 0, 1
    nowe = count(2)
    sciezki = [
        (u, *(next(nowe) for _ in range(dlugosc - 1)), v)
        for dlugosc in (1, n - 1, 2, n - 2)
    ]
    for pierwsza, druga in combinations(sciezki, 2):
        assert set(pierwsza) & set(druga) == {u, v}
    cykle = [polacz(*sciezki[:2]), polacz(*sciezki[2:])]
    for _ in range(t - 2):
        cykl = (u, *(next(nowe) for _ in range(n - 1)))
        assert set(cykl) & set().union(*cykle) == {u}
        cykle.append(cykl)

    zbior = set()
    for cykl in cykle:
        assert len(cykl) == n
        nowe_krawedzie = krawedzie(cykl)
        assert len(nowe_krawedzie) == n and zbior.isdisjoint(nowe_krawedzie)
        zbior.update(nowe_krawedzie)
    liczba_krawedzi = n * t
    assert len(zbior) == liczba_krawedzi

    trojkat, dlugi = polacz(sciezki[0], sciezki[2]), polacz(sciezki[1], sciezki[3])
    assert (len(trojkat), len(dlugi)) == (3, 2 * n - 3)
    pierwsze, drugie = krawedzie(trojkat), krawedzie(dlugi)
    assert pierwsze.isdisjoint(drugie)
    assert pierwsze | drugie == krawedzie(cykle[0]) | krawedzie(cykle[1])

    kolor = {u: 0, v: 1}
    for sciezka in sciezki:
        for i, wierzcholek in enumerate(reversed(sciezka[1:-1])):
            kolor[wierzcholek] = i % 2
        if len(sciezka) % 2 == 1:
            kolor[sciezka[1]] = 2
    for cykl in cykle[2:]:
        kolor.update((wierzcholek, i % 2) for i, wierzcholek in enumerate(cykl))

    liczebnosci = podzial(zbior, kolor)
    assert liczebnosci == {(0, 1): liczba_krawedzi - 4, (0, 2): 2, (1, 2): 2}
    odleglosci = sprawdz_metryke(liczba_krawedzi)
    wynik = sum(liczba * odleglosci[typ] for typ, liczba in liczebnosci.items())
    assert wynik == liczba_krawedzi - 2 + Fraction(1, liczba_krawedzi - 4)


def nieparzyste_cykle(krawedzie_grafu):
    sasiedzi = {}
    for a, b in sorted(krawedzie_grafu):
        sasiedzi.setdefault(a, []).append(b)
        sasiedzi.setdefault(b, []).append(a)

    def szukaj(sciezka):
        for nastepny in sasiedzi[sciezka[-1]]:
            if nastepny == sciezka[0] and len(sciezka) >= 3 and len(sciezka) % 2:
                # Kierunek wyznacza kolejność sąsiadów najmniejszego wierzchołka.
                if sciezka[1] < sciezka[-1]:
                    yield krawedzie(sciezka)
            elif nastepny > sciezka[0] and nastepny not in sciezka:
                yield from szukaj((*sciezka, nastepny))

    for start in sorted(sasiedzi):
        yield from szukaj((start,))


def sprawdz_kwadraty():
    kwadrat = tuple(range(4))
    pierwsze = krawedzie(kwadrat)
    statystyki = Counter()
    wszystkie = 0
    for wspolne in range(5):
        for pozycje in combinations(kwadrat, wspolne):
            for obrazy in permutations(kwadrat, wspolne):
                wszystkie += 1
                drugi = list(range(4, 8))
                for pozycja, obraz in zip(pozycje, obrazy):
                    drugi[pozycja] = obraz
                drugie = krawedzie(drugi)
                if pierwsze & drugie:
                    continue
                assert len(set(kwadrat) & set(drugi)) == wspolne
                zbior = pierwsze | drugie
                wierzcholki = sorted(set(kwadrat) | set(drugi))
                maksymalne_ciecie = max(
                    sum(kolor[a] != kolor[b] for a, b in zbior)
                    for barwy in product(range(2), repeat=len(wierzcholki))
                    for kolor in (dict(zip(wierzcholki, barwy)),)
                )
                cykle = list(nieparzyste_cykle(zbior))
                dwudzielny = maksymalne_ciecie == len(zbior)
                assert dwudzielny == (not cykle), drugi
                if not dwudzielny:
                    assert maksymalne_ciecie == 6, drugi
                    assert any(
                        sorted((len(a), len(b))) == [3, 5] and a.isdisjoint(b)
                        for a, b in combinations(cykle, 2)
                    ), drugi
                    assert any(
                        podzial(zbior, dict(zip(wierzcholki, barwy)))
                        == {(0, 1): 4, (0, 2): 2, (1, 2): 2}
                        for barwy in product(range(3), repeat=len(wierzcholki))
                    ), drugi
                statystyki[(wspolne, maksymalne_ciecie)] += 1

    assert wszystkie == 209
    assert statystyki == {(0, 8): 1, (1, 8): 16, (2, 8): 8, (2, 6): 32}
    print(f"Identyfikacje kwadratów: {wszystkie}, w tym {sum(statystyki.values())} z rozłącznymi krawędziami.")
    for (wspolne, ciecie), liczba in sorted(statystyki.items()):
        typ = "dwudzielne" if ciecie == 8 else "niedwudzielne"
        print(f"  Wspólne wierzchołki: {wspolne}, {typ}, maksymalne cięcie: {ciecie}, liczba: {liczba}.")
    print("Każde sklejenie niedwudzielne ma rozłączne krawędziowo cykle 3 i 5 oraz trójpodział (4, 2, 2).")


def main():
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O.")
    parametry = list(product(range(4, 31, 2), range(2, 17)))
    for n, t in parametry:
        sprawdz_konstrukcje(n, t)
    print(f"Sprawdzono {len(parametry)} konstrukcji dla parzystych n od 4 do 30 i t od 2 do 16.")
    sprawdz_kwadraty()


if __name__ == "__main__":
    main()
