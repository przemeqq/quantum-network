"""Weryfikacja 035 na liczbach całkowitych i ułamkach. Bez zewnętrznych bibliotek."""

from fractions import Fraction as Q
from math import ceil, floor
from pathlib import Path

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

SKALA = 10**7
ALFABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijk"


def lokalnie(k, L, H, u, v, v0, B, c, P, slowo):
    """§5. Każda litera daje jeden przedział odległości i współczynnik p."""
    N, D = len(slowo), SKALA
    L0, L1 = floor(L * D), ceil(L * D)
    H, u, v, v0 = ceil(H * D), ceil(u * D), ceil(v * D), floor(v0 * D)
    B, c, P = floor(B * D), ceil(c * D), floor(P * D)
    krok = (D + H + 2 * N - 1) // (2 * N)
    nachylenie = L1 + D - u + v
    assert 0 < H < D and 0 <= v0 <= v and v <= 2 * u < 4 * D
    for i, litera in enumerate(slowo):
        a, b = i * krok, (i + 1) * krok
        w = max(D // 2, a, D - b)
        wm = min(D, D + H - a)
        A = L0 - u + 2 * a // k
        g = u - (2 * b + k - 1) // k
        E = max(0, ((2 * D - u + v0) * a + min(w * g, wm * g)) // D - u)
        p = (23 + 3 * ALFABET.index(litera)) * (D // 100)
        mianownik = k * (2 * D - u + v) + D - w
        assert min(mianownik, wm, A, nachylenie) > 0
        beta = min(p * D // wm, (k * D**2 - p * b) * D // (b * mianownik))
        assert beta >= 0
        # F w skali D. Obie lewe strony T i V w skali D^2.
        F = B + (-c * b) // D
        for y in (0, H):
            f = F + P * y // b
            q = min(beta, (D - H) * D**3 // (2 * L1 * H * b))
            T = p * A + q * E - D**2 + y * w * D // b + (-y * p * nachylenie) // D
            z = ((b + y) * D + D + w - 1) // (D + w)
            assert z <= D
            q = min(beta, (D - z) * D**3 // (2 * L1 * H * b))
            V = p * A + q * E + (-z * p * nachylenie) // D
            assert f > 0 and min(T, V) * f >= p * p * D


def suma(B, c, k, v0, v, R, u):
    """§4. Mniejsza z górnych granic dwóch funkcji wklęsłych."""
    m = 2 + Q(1, k)
    x = min(u, v / 2 + B / (2 * c)) if c else u
    y = min(u, B * m / (2 * c)) if c else u
    return min(B * x - c * ((x - v / 2)**2 + v0**2 / (4 * m) - R),
               B * y - c * y**2 / m)


def sprawdz(t, k, wiersze):
    """§6. Odtworzenie wszystkich podziałów niezależnie od szukania stałych."""
    L = 3 + Q(4, t - 1)
    m = 2 * k + 1
    beta = Q(k + 1, 2 * k)
    lam = 1 - 2 * beta / L
    assert Q(1, 100) < 1 / (L * (L + 1)) and Q(1, 8) - Q(28, 100)**2 < 1 / (L * (L + 1))
    licznik = 0

    def przedzial(a, b):
        nonlocal licznik
        wiersz = next(wiersze)
        if wiersz == "s":
            przedzial(a, (a + b) / 2)
            przedzial((a + b) / 2, b)
            return
        znak, parametr = wiersz.split()
        z = Q(parametr)
        assert znak == "z" and z > 2
        U = 1 / (2 * (1 - b))
        H = 2 * U - 1
        assert H <= Q(2, 5)

        def M(s, p=L):
            return ((p + 1) * s**2 + 1 / (4 * p)) / (1 - s**2)

        Ma, Mb = M(a), M(b)
        s0 = min(b, max(a, 1 / (2 * L)))
        O = Q(t - m, k) * (M(s0) - M(s0, max(Q(2), 1 / (2 * s0))))
        G = z / (z - 2) * (max(Q(m, k) * M(s, z) - 2 * M(s) for s in (a, b)) - O)
        assert O >= 0
        if G < 0:
            return
        stos = [(Q(0), G, Q(0), Mb + beta * G / L)]
        while stos:
            R0, R, v0, v = stos.pop()
            v = min(v, Mb + beta * R / L, M(b, max(Q(2), 1 / (2 * b))) + beta * R / 2)
            v0 = max(v0, Ma + (R0 + O - (G - R0) * U / (1 - U)) / 2)
            if v0 > v:
                continue
            u = Q(1, 2) + v / 2 + R / (1 - H)
            Y = G - R0 - (1 - U) / U * (max(lam * R0, 2 * (Ma - v) + R0) + O)
            d = L * (Mb - v0) + R * beta
            if Y < 0 or d < 0:
                continue
            assert d > 0
            wiersz = next(wiersze)
            if wiersz == "-":
                if 2 * (R - R0) > v - v0:
                    mid = (R + R0) / 2
                    stos.extend([(mid, R, v0, v), (R0, mid, v0, v)])
                else:
                    mid = (v + v0) / 2
                    stos.extend([(R0, R, v0, mid), (R0, R, mid, v)])
                continue
            i, j, h, slowo = wiersz.split()
            B, c, P = Q(i), Q(j), Q(h)
            assert min(B, c, P) >= 0 and slowo
            assert suma(B, c, k, v0, v, R, u) + P * Y <= 1 / L + (lam * R0 + O) / (2 * d)
            lokalnie(k, L, H, u, v, v0, B, c, P, slowo)
            licznik += 1

    przedzial(Q(1, 100), Q(28, 100))
    return licznik


dane = iter(Path(__file__).with_name("certyfikat.txt").read_text(encoding="ascii").splitlines())
pary = pola = 0
for t in range(5, 27):
    for k in range(2, (t - 1) // 2 + 1):
        assert next(dane) == f"para {t} {k}"
        pola += sprawdz(t, k, dane)
        pary += 1
assert next(dane, None) is None
print(f"OK. 035, pary (t, k) {pary}, sprawdzone pola {pola}.")
