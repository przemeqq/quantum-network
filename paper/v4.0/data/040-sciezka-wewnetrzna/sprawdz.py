"""Dokładna kontrola certyfikatu, bez zewnętrznych bibliotek."""

from fractions import Fraction as Q
from gzip import open as otworz
from math import ceil, floor
from pathlib import Path

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

SKALA = 10**9
ALFABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijk"


def litera(znak):
    assert len(znak) == 1
    return (23 + 3 * ALFABET.index(znak)) * (SKALA // 100)


def lokalnie(k, L, H, u, v, v0, r, B, c, P, R, zwykle, blokady, koniec, h, m):
    """Wszystkie stałe w skali D, lewe strony testów w skali D^2."""
    N, D = len(zwykle), SKALA
    assert len(blokady) == N > 0
    L0, L1 = floor(L * D), ceil(L * D)
    X = ceil(min((1 + H) / 2, k * r, H + k*(r-h)) * D)
    H, u, v, v0, r = ceil(H*D), ceil(u*D), ceil(v*D), floor(v0*D), ceil(r*D)
    B, c, P, R = floor(B * D), ceil(c * D), floor(P * D), floor(R * D)
    krok = (D + H + 2 * N - 1) // (2 * N)
    nach = L1 + D - u + v
    A = L0 - u - r
    assert 0 < X < D and 0 < H < D and 0 <= v0 <= v <= 2*u < 4*D
    assert nach >= 2*D and A > 0 and R > 0
    # Skrajna pozycja przy przypisanym środku.
    p = litera(koniec)
    mian = D**2 - H * X
    z = (X * D**2 + mian - 1) // mian
    assert z <= D and p * X <= k * D**2
    T = p * A - D**2
    V = p * (A + m*X // k) + (-z * p * nach) // D
    assert min(T, V) * R >= p * p * D
    for i, (znak, drugi) in enumerate(zip(zwykle, blokady)):
        a, b = i * krok, (i + 1) * krok
        w = max(D // 2, a, D - b)
        wm = min(D, D + H - a)
        A = L0 - u - r + 2 * a // k
        g = u - (2*b + k - 1) // k
        E = max(0, ((2*D-u+v0)*a + min(w*g, wm*g)) // D - u)
        mian = k * (2*D-u+v) - w
        assert min(mian, wm, A) > 0
        # Zwykła pozycja przy punkcie wewnętrznym.
        p = litera(znak)
        beta = min(p * D // wm, (k * D**2 - p*b) * D // (b*mian))
        assert beta >= 0
        F = B + (-c * b) // D
        for y in (0, H):
            f = F + P * y // b
            q = min(beta, (D - H) * D**3 // (2 * L1 * H * b))
            T = p * A + q * E - D**2 + y * w * D // b + (-y * p * nach) // D
            z = ((b + y) * D + D + w - 1) // (D + w)
            assert z <= D
            q = min(beta, (D-z)*D**3 // (2 * L1 * H * b))
            V = p * A + q * E + (-z * p * nach) // D
            assert f > 0 and min(T, V) * f >= p * p * D
        # Ten sam punkt przy przypisanym środku.
        p1 = litera(drugi)
        n = b + X
        assert p1 * n >= p * b
        beta = min(p1 * D // wm, (k * D**2 - p1*n) * D // (n*mian))
        assert beta >= 0
        q = min(beta, D**4 // (2 * L1 * H * n))
        T = p1 * A + q * E - D**2
        dz = D*(D+w) - H*X
        z = (n*D**2 + dz - 1) // dz
        assert z <= D
        q = min(beta, (D-z)*D**3 // (2 * L1 * H * n))
        V = p1 * (A + m*X // k) + q * E + (-z * p1 * nach) // D
        for l in (a, b):
            f = B*l + (-c*l*l)//D + R*X
            assert f > 0 and min(T, V)*f >= p1*p1*(l+X)*D


def sprawdz(t, k, wiersze):
    """Przedziały średnicy i podziały względem V, v i r."""
    L = 3 + Q(4, t-1)
    lam, eta = 1 - 2/L, 1 + Q(1, k)
    rho = 1 - 2*eta/L
    m = 2*k+1
    assert min(lam, rho) > 0
    assert Q(1, 100) < 1 / (L * (L + 1)) and Q(1, 8) - Q(28, 100)**2 < 1 / (L * (L + 1))
    licznik = 0

    def przedzial(a, b):
        nonlocal licznik
        wiersz = next(wiersze)
        if wiersz == "s":
            przedzial(a, (a+b)/2)
            przedzial((a+b)/2, b)
            return
        znak, parametr = wiersz.split()
        z = Q(parametr)
        assert znak == "z" and z > 2
        U = 1/(2*(1-b))
        H = 2*U-1
        assert H <= Q(2, 5)

        def M(s, p=L):
            return ((p + 1) * s**2 + 1 / (4 * p)) / (1 - s**2)

        Ma, Mb = M(a), M(b)
        s0 = min(b, max(a, 1 / (2 * L)))
        O = Q(t-m, k)*(M(s0)-M(s0, max(Q(2), 1/(2*s0))))
        G = z/(z-2)*(max(Q(m, k)*M(s, z)-2*M(s) for s in (a, b))-O)
        assert O >= 0
        if G < 0:
            return
        assert G > 0
        Mz = M(b, max(Q(2), 1/(2*b)))
        stos = [(Q(0), G, Q(0), Mb+G/L, Q(0), min(2*U/k, G/min(1, 2*(1-U)/U)))]
        while stos:
            V0, V, v0, v, r0, r = stos.pop()
            v = min(v, Mb+V/L, Mz+V/2)
            v0 = max(v0, Ma+(V0+O-(G-V0-(1-H)*r0*(2-1/U))*U/(1-U))/2)
            wiersz = next(wiersze)
            if wiersz == "x" and v0 > v:
                continue
            u = Q(1, 2)+v/2+V/(1-H)
            w = min(Q(1),(1-U)/min(U, k*r))
            X = 2*(Ma-v)+V0+O
            h = max(Q(0),(2*w*r0-G+V0)/(2*w-1) if 2*w > 1 else Q(0),
                    (2*(1-H)*r0+U*(V0-G)+(1-U)*X)/(3-2*U))
            h1 = Mb-v0+(V+eta*r)/L
            Y = min(G-V0-min(1, 2*w)*r0, G-V0-(1-H)*r0*(2-1/U)-(1-U)/U*X)
            d = L*(Mb-v0)+V+min(eta*r-L*h, 0)
            if wiersz == "x":
                assert h > r or Y < 0 or d < 0
                continue
            assert d > 0
            Y = min(Y, G-V0-(1-U)/U*X-2*(1-H)*r0/U+(3-2*U)*h1/U,
                    G-V0-2*w*r0+max(2*w-1, 0)*h1)
            if wiersz in ("0", "1", "2"):
                i = 2*int(wiersz)
                lewy = [V0, V, v0, v, r0, r]
                prawy = lewy.copy()
                lewy[i+1] = prawy[i] = (lewy[i]+lewy[i+1])/2
                stos.extend([prawy, lewy])
                continue
            kod, j, l, o, p, zwykle, blokady, koniec = wiersz.split()
            assert kod == "1" or (kod == "2" and h*L >= eta*r)
            B, c, P, R = map(Q,(j, l, o, p))
            assert min(B, c, P, R) >= 0
            C = lam*V0+rho*r0+O
            # Nachylenia ograniczeń z §6.
            gV, gv, gr = lam/(2*d), L*C/(2*d*d), rho/(2*d)
            x = min(u, v/2+B/(2*c)) if c else u
            y = min(u, B/c) if c else u
            f = B*x-c*((x-v/2)**2+v0**2/8-V)
            f -= min(gV,(B-2*c*(x-v/2))/(1-H)+c)*(V-V0)+min(gv, B/2)*(v-v0)
            g = B*y-c*y*y/2
            g -= min(gV,(B-c*y)/(1-H))*(V-V0)+min(gv,(B-c*y)/2)*(v-v0)
            assert min(f, g)+P*Y+R*r-min(gr, R)*(r-r0) <= 1/L+C/(2*d)
            lokalnie(k, L, H, u, v, v0, r, B, c, P, R, zwykle, blokady, koniec, h, int(kod))
            licznik += 1

    for j in range(16):
        przedzial(Q(16+27*j, 1600), Q(16+27*(j+1), 1600))
    return licznik

dane = Path(__file__).with_name("certyfikat.txt.gz")
pary = pola = 0
with otworz(dane, "rt", encoding="ascii") as plik:
    wiersze = (wiersz.strip() for wiersz in plik)
    for t in range(6, 10):
        for k in range(2, (t-1)//2 + 1):
            assert next(wiersze) == f"para {t} {k}"
            pola += sprawdz(t, k, wiersze)
            pary += 1
    assert next(wiersze, None) is None
print(f"OK. 040, pary (t, k) {pary}, sprawdzone pola {pola}.")
