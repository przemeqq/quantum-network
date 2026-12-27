"""Kontrola tabel i świadków nierówności w 020, bez zaokrągleń."""
from fractions import Fraction as F

if not __debug__:
    raise SystemExit("Uruchom bez -O.")


def kontrola(k):
    r = 2 * k + 1
    t = r + 1
    eps = F(1, 8 * t)
    slowo = "S" + "AB" * k
    srodek = {"AB": "BAS", "BA": "SAB", "SA": "BAB", "BS": "ABA"}
    odleglosc = lambda a, b: F(0) if a == b else F(3, 5) if "S" in (a, b) else F(1)
    cykle = []
    for a, b in zip(slowo, slowo[1:] + slowo[0]):
        cykl = a + srodek[a+b] + b
        assert cykl.count("S") == 1
        assert sum(odleglosc(u, v) for u, v in zip(cykl, cykl[1:]+cykl[0])) * F(35, 36) == F(49, 12)
        cykle.append(cykl)
    def srednia(i, kotwica):
        return sum(odleglosc(c[i], kotwica) for c in cykle) / r
    l = F(1, 2) + F(1, 10*r)
    assert srednia(0, "A") == srednia(0, "B") == l
    for i, kotwica in enumerate("ABABA"):
        assert srednia(i, kotwica) <= srednia(i, "B" if kotwica == "A" else "A")
    d = sum(odleglosc(c[0], c[-1]) for c in cykle) / r
    assert d == 1 - F(4, 5*r)
    assert d > 2*l*((1-eps)*l+eps)
    assert t * ((1-eps)*F(49, 12) + eps*F(35, 9)) > 4*t + F((t-1)**2, 4*(3*t+1))


if __name__ == "__main__":
    for k in range(1, 101):
        kontrola(k)
    print("020 OK · 100 obręczy, r od 3 do 201")
