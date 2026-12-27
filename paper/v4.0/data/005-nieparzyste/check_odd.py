"""Sprawdza niezgodne pary cykli nieparzystych na dokładnych ułamkach."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, count, permutations, product


A, B, S = range(3)


def para(a, b):
    return (a, b) if a <= b else (b, a)


def krawedzie(cykl):
    assert len(cykl) >= 3 and len(set(cykl)) == len(cykl), cykl
    return {para(a, b) for a, b in zip(cykl, cykl[1:] + cykl[:1])}


def wzorzec(cykl, pozycja_s, pierwsza_barwa):
    za_s = cykl[pozycja_s + 1 :] + cykl[:pozycja_s]
    kolor = {wierzcholek: (pierwsza_barwa + i) % 2 for i, wierzcholek in enumerate(za_s)}
    kolor[cykl[pozycja_s]] = S
    return kolor


def zgodne(pierwszy, drugi):
    wspolne = sorted(set(pierwszy) & set(drugi))
    ograniczenia = []
    for cykl in (pierwszy, drugi):
        n = len(cykl)
        pozycje = [cykl.index(wierzcholek) for wierzcholek in wspolne]
        restrykcje = set()
        # Sprawdź każdy z 2n wzorców na wspólnych wierzchołkach.
        for pozycja_s in range(n):
            odstepy = [(pozycja - pozycja_s) % n for pozycja in pozycje]
            for barwa in (A, B):
                restrykcje.add(
                    tuple(S if odstep == 0 else (barwa + odstep - 1) % 2 for odstep in odstepy)
                )
        ograniczenia.append(restrykcje)
    return not ograniczenia[0].isdisjoint(ograniczenia[1])


def liczebnosci(zbior, kolor):
    typy = Counter(para(kolor[a], kolor[b]) for a, b in zbior)
    mono = typy[A, A] + typy[B, B] + typy[S, S]
    return typy[A, B], typy[A, S], typy[B, S], mono


def dolacz_cykl(zbior, kolor, a, n, nowe):
    dodatkowy = (a, *(next(nowe) for _ in range(n - 1)))
    assert set(dodatkowy) & kolor.keys() == {a}
    rozszerzenie = wzorzec(dodatkowy, 1, 1 - kolor[a])
    assert rozszerzenie[a] == kolor[a]
    kolor.update(rozszerzenie)
    zbior.update(krawedzie(dodatkowy))


def sprawdz_wynik(zbior, kolor, n, t):
    assert len(zbior) == n * t
    waga_ab, waga_as, waga_bs, mono = liczebnosci(zbior, kolor)
    x = n - 2
    assert (waga_ab, waga_as, waga_bs, mono) == (t * x + 1, t - 1, t - 1, 1), (n, t)
    s = Fraction(t - 1, 2 * (t * x + 1))
    ab = 1 - s**2
    as_bs = (1 + s) / 2
    assert waga_ab * ab + (waga_as + waga_bs) * as_bs == (
        t * (n - 1) + Fraction((t - 1) ** 2, 4 * (t * x + 1))
    ), (n, t)


def sprawdz_dlugosc(n, proby_t):
    a, b, c, d = wspolne = tuple(range(4))
    nowe = count(4)

    def cykl(dlugosci):
        konce = wspolne[1:] + wspolne[:1]
        sciezki = [
            (u, *(next(nowe) for _ in range(dlugosc - 1)), v)
            for u, v, dlugosc in zip(wspolne, konce, dlugosci)
        ]
        return tuple(w for sciezka in sciezki for w in sciezka[:-1])

    pierwszy = cykl((2, n - 6, 2, 2))
    drugi = cykl((1, n - 4, 1, 2))
    pierwsze, drugie = krawedzie(pierwszy), krawedzie(drugi)
    assert len(pierwsze) == len(drugie) == n
    assert pierwsze.isdisjoint(drugie)
    assert set(pierwszy) & set(drugi) == set(wspolne)
    assert not zgodne(pierwszy, drugi), n

    kolor = wzorzec(pierwszy, 1, B)
    assert pierwszy[0] == a and pierwszy[2] == b
    assert pierwszy[1] not in drugi and kolor[pierwszy[1]] == S
    pozycja_c = drugi.index(c)
    for i, wierzcholek in enumerate(drugi):
        barwa = (i - (i > pozycja_c)) % 2
        if wierzcholek in kolor:
            assert kolor[wierzcholek] == barwa
        kolor[wierzcholek] = barwa
    assert {para(u, v) for u, v in drugie if kolor[u] == kolor[v]} == {para(c, d)}

    zbior = pierwsze | drugie
    for t in range(2, max(proby_t) + 1):
        if t > 2:
            dolacz_cykl(zbior, kolor, a, n, nowe)
        if t in proby_t:
            sprawdz_wynik(zbior, kolor, n, t)


def sprawdz_wynik_pary_piatek(pierwszy, drugi, zbior):
    wspolne = set(pierwszy) & set(drugi)
    klika = set(combinations(sorted(wspolne), 2))
    assert klika <= zbior
    granica_kliki = Fraction(len(wspolne) ** 2, 4)  # Jednostkowe masy na klice.
    if len(wspolne) == 4:
        (prywatny,) = set(pierwszy) - wspolne
        sasiedzi = {b if a == prywatny else a for a, b in zbior if prywatny in (a, b)}
        (drugi_prywatny,) = set(drugi) - wspolne
        strona = sasiedzi | {drugi_prywatny}
        suma = sum((a in strona) != (b in strona) for a, b in zbior)
        assert suma == granica_kliki + len(zbior - klika) == 8
    else:
        assert len(wspolne) == 5 and klika == zbior
        # Stała odległość 5/8 spełnia Ptolemeusza. Warunek masy wynika
        # z nierówności (sum w)^2 <= 5 sum(w^2).
        odleglosc = Fraction(5, 8)
        assert len(zbior) * odleglosc == granica_kliki == Fraction(25, 4)


def sprawdz_trojke_piatek():
    cykle = ((0, 1, 2, 3, 4), (0, 3, 5, 1, 6), (1, 4, 6, 3, 7))
    zbior = set()
    for cykl in cykle:
        nowe_krawedzie = krawedzie(cykl)
        assert zbior.isdisjoint(nowe_krawedzie)
        zbior.update(nowe_krawedzie)
    assert set(combinations((0, 1, 4, 6), 2)) <= zbior
    klasy = ((0, 2, 4, 5, 7), (1, 3), (6,))
    kolor = {w: barwa for barwa, klasa in enumerate(klasy) for w in klasa}
    nowe = count(8)
    for t in range(3, 17):
        if t > 3:
            dolacz_cykl(zbior, kolor, 0, 5, nowe)
        sprawdz_wynik(zbior, kolor, 5, t)


def sprawdz_piatki():
    pierwszy = tuple(range(5))
    pierwsze = krawedzie(pierwszy)
    wszystkie = 0
    statystyki = Counter()
    liczba_swiadkow = 0
    pierwszy_swiadek = None
    for wspolne in range(6):
        for pozycje in combinations(pierwszy, wspolne):
            for obrazy in permutations(pierwszy, wspolne):
                wszystkie += 1
                drugi = list(range(5, 10))
                for pozycja, obraz in zip(pozycje, obrazy):
                    drugi[pozycja] = obraz
                drugie = krawedzie(drugi)
                if pierwsze & drugie:
                    continue
                zgodna_para = zgodne(pierwszy, drugi)
                statystyki[wspolne, zgodna_para] += 1
                if zgodna_para:
                    continue
                zbior = pierwsze | drugie
                sprawdz_wynik_pary_piatek(pierwszy, drugi, zbior)
                wierzcholki = sorted(set(pierwszy) | set(drugi))
                for barwy in product((A, B, S), repeat=len(wierzcholki)):
                    kolor = dict(zip(wierzcholki, barwy))
                    if liczebnosci(zbior, kolor) == (7, 1, 1, 1):
                        liczba_swiadkow += 1
                        if pierwszy_swiadek is None:
                            pierwszy_swiadek = (drugi, kolor)
                        break
    print(f"Identyfikacje pięciokątów: {wszystkie}, w tym {sum(statystyki.values())} rozłączne krawędziowo.")
    for (wspolne, zgodna_para), liczba in sorted(statystyki.items()):
        typ = "zgodne" if zgodna_para else "niezgodne"
        print(f"  Wspólne wierzchołki: {wspolne}, {typ}, liczba: {liczba}.")
    print(f"Niezgodne pary z liczebnościami (7, 1, 1) i jedną krawędzią jednobarwną: {liczba_swiadkow}.")
    if pierwszy_swiadek is not None:
        drugi, kolor = pierwszy_swiadek
        barwy = {w: "ABS"[k] for w, k in kolor.items()}
        print(f"Przykład: cykle {pierwszy} i {tuple(drugi)}, barwy {barwy}.")
    assert wszystkie == 1546
    assert statystyki == {
        (0, True): 1,
        (1, True): 25,
        (2, True): 150,
        (3, True): 200,
        (4, False): 50,
        (5, False): 10,
    }
    assert liczba_swiadkow == 0
    print("Sprawdzono wartości 8 przy czterech i 25/4 przy pięciu wspólnych wierzchołkach.")


def main():
    if not __debug__:
        raise SystemExit("Uruchom skrypt bez opcji -O, aby wykonać kontrole.")
    dlugosci = range(7, 102, 2)
    proby_t = range(2, 17)
    for n in dlugosci:
        sprawdz_dlugosc(n, proby_t)
    print(f"Sprawdzono {len(dlugosci) * len(proby_t)} konstrukcji dla nieparzystych n od 7 do 101 i t od 2 do 16.")
    for n in (403, 405, 501, 1001):
        sprawdz_dlugosc(n, (2, 3, 7))
    print("Sprawdzono 12 konstrukcji dla n = 403, 405, 501, 1001 oraz t = 2, 3, 7.")
    sprawdz_piatki()
    sprawdz_trojke_piatek()
    print("Sprawdzono konstrukcję z trzech pięciokątów i jej rozszerzenia dla t od 3 do 16.")


if __name__ == "__main__":
    main()
