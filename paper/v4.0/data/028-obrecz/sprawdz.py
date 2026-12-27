"""Sprawdza na ułamkach oszacowania dla obręczy krawędzi jednobarwnych."""

from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise SystemExit("Uruchom bez -O.")


def sprawdz(t, a, b):
    """Przedział a <= s <= b. Zwraca liczbę sprawdzonych prostokątów."""
    L = 3 + Q(4, t - 1)
    n = t - 3

    def masa(s, z=L):
        return ((z + 1) * s**2 + 1 / (4 * z)) / (1 - s**2)

    s0 = max(a, min(b, 1 / (2 * L)))
    O = n * (masa(s0) - masa(s0, max(Q(2), 1 / (2 * s0))))
    H = b / (1 - b)
    u = (1 + H) / 2
    r = (L - 2) * (1 - H) / 4
    assert O >= 0 and (1 + r) * (1 + u) <= L * (1 - H)
    parametry = [L, Q(21, 10), Q(23, 10), Q(5, 2), Q(11, 4), Q(3), Q(7, 2), Q(4), Q(5), Q(6), Q(8)]
    G = min(z / (z - 2) * (max(3 * masa(s, z) - 2 * masa(s) for s in (a, b)) - O)
            for z in parametry)

    def wyklucz(v, U, e, S):
        # v <= suma l_i <= U, e <= suma h_i <= S.
        if e > U or e > masa(b) + G / L:
            return True
        R = max(0, v - S) * max(0, v - u)
        X = (1 - 2 / L) * R + 2 * max(0, L * (masa(a) - S) + R) / L
        Y = G - R - (1 - u) / u * (X + O)
        if Y < 0:
            return True
        y = min(H, Y)
        theta = y / (1 - y)
        A = L - U - S * theta
        if A < max(u, 2 * U / 3) or (A + 2 * u) * (1 - u) < 2 * u * S * (1 + theta):
            return False
        c = r * (1 - (1 + r) * (1 + theta) / L)
        F = 4 * (1 + theta) * U / (A + 2 * U / 3)**2
        for f, o in [(F, O), (F * (1 - n * c / (2 * U)), 0)]:
            if L * f <= 1:
                return True
            skrajne_R = R if 2 * f <= 1 else G
            if 2 * (L * f - 1) * (masa(b) - e) + (2 * f - 1) * skrajne_R <= o:
                return True
        return False

    stos = [(Q(0), 3 * u, Q(0), 3 * H)]
    licznik = 0
    while stos:
        v, U, e, S = stos.pop()
        licznik += 1
        if wyklucz(v, U, e, S):
            continue
        assert max(U - v, S - e) > Q(1, 10000), (t, a, b, v, U, e, S)
        if U - v > S - e:
            m = (v + U) / 2
            stos.extend([(v, m, e, S), (m, U, e, S)])
        else:
            m = (S + e) / 2
            stos.extend([(v, U, e, m), (v, U, m, S)])
    return licznik


assert 58 * Q(5, 72) >= 4
liczba = 0
for t in range(4, 61):
    L = 3 + Q(4, t - 1)
    assert Q(1, 100) < 1 / (L * (L + 1)) and Q(1, 8) - Q(3, 10)**2 < 1 / (L * (L + 1))
    for i in range(1, 30):
        a = Q(i, 100)
        if Q(1, 8) - a**2 <= 1 / (L * (L + 1)):
            break
        liczba += sprawdz(t, a, a + Q(1, 100))
print(f"OK. Trójkąt, 4 <= t <= 60, sprawdzone prostokąty: {liczba}.")

# Dłuższe obręcze. Zmienna E ogranicza d = delta / r.
for t in range(15, 48):
    L = 3 + Q(4, t - 1)
    x = 1 - 12 / (L * (L + 1))
    s = (1 + Q(1 + isqrt(10**8 * x.numerator // x.denominator), 10**4)) / 6
    assert 1 / Q(6) < s < Q(1, 4) and s - 3 * s**2 < 1 / (L * (L + 1))
    H, u = s / (1 - s), 1 / (2 * (1 - s))
    r, p = (L - 2) / 4, (L - 2) / 6
    E = ((L + 1) * s**2 + 1 / (4 * L)) / (1 - s**2) / (t * r)
    c, f = (1 - E) / (1 - 2 * E), Q(19, 100)
    assert 0 < E < f < H and 1 - 2 * E >= u and 4 * f >= u
    assert f >= (1 + 2 * f) * E
    alpha = ((1 - H) * (L - 1 - p) - H) / (2 + p * (1 - H))
    beta = (1 - H) * L * r / (p * (2 + p * (1 - H)))
    assert 0 < alpha < u
    for d in (0, E):
        assert H + f - 5 * H * f + (3 * (H + f) - 2) * d - 2 * d**2 >= u * (H - c * d)
        assert alpha * (H + f) - beta * d >= u * (H - c * d)
    assert 4 * c * E <= u - E
    k = t // 7
    assert (2 * k * u + 2 * E) * c <= (t - 2 * k - 1) * r
print("OK. Dłuższe obręcze, 15 <= t <= 47 oraz 2 <= k <= t/7.")
