"""Kontrola stałych w dowodzie od n = 17. Obliczenia na ułamkach."""

from fractions import Fraction as F


def oznaczenia():
    x = F(15)
    d_min = 1 - 1 / x**2
    g = (2 * x + 1) / (2 * x * (x - 1))
    j = ((x + 1) / x**2 + 1 / (4 * x) + g) / d_min
    eps = g / (d_min * (1 - j))
    assert j < F(1, 6) and eps < F(1, 10)
    roznica = F(1, 3) - 1 / (x - 1)
    assert roznica > 2 * eps and roznica**2 > eps / 2
    # s² < 1/x² odpowiada x³ + x² - 8x - 4 > 0 dla x >= 15.
    assert x**3 + x**2 - 8 * x - 4 > 0


def male_u():
    k = F(44, 3)
    tau = F(1, 4)
    z0 = k / (k - tau)
    t0 = k / 60 - tau**2
    assert z0 == F(176, 173) and t0 == F(131, 720)
    c1 = z0**2 - 2 * tau * z0
    assert c1 / 3 < t0 and k * (1 - F(8, 225)) > 14
    dolne = [
        ("8.29", "0.72", "0"), ("11.42", "1.26", "0.022"),
        ("0.24", "1.14", "0"), ("0.39", "1.66", "0.034"),
    ]
    for j, gamma in ((1, F(1, 2)), (2, F(79, 100))):
        a = z0 * (1 + gamma / 3)
        b = z0 * (j + gamma / 3)
        assert a < F("1.3") and b < F("2.31")
        assert a * b <= (1 - gamma) * k
        assert 4 + 4 * tau + 2 * a + 2 * b < 14
        assert a + b + 2 * (3 - j) < 9
        if j == 1:
            assert a == b < F("1.2") and 4 + 4 * a + 4 * b < 14
        else:
            assert 4 + 4 * a < 14 and 2 * b < k

        cj = (j * z0)**2 - 2 * tau * j * z0
        h0 = (2 * gamma * k - (2 * (1 + j) * gamma + 2 * gamma**2 / 3) * z0**2
              + 4 * tau * gamma)
        assert h0 > 0
        for i, z in enumerate((F(0), F(1, 225))):
            w = t0 + 4 * k * z / 3
            c = c1 + cj + 4 * (1 + j) * k * z
            # Współczynniki w kolejnych potęgach K−K0.
            a0 = 4 * h0 * w - c**2
            a1 = 4 * (2 * gamma * w + h0 * 4 * z / 3) - 2 * c * 4 * (1 + j) * z
            a2 = 4 * 2 * gamma * 4 * z / 3 - (4 * (1 + j) * z)**2
            for wartosc, minimum in zip((a0, a1, a2), dolne[2 * (j - 1) + i]):
                assert wartosc >= F(minimum) >= 0
            print(f"j={j}, z={z}. Współczynniki dolne {dolne[2 * (j - 1) + i]}.")


def duze_u():
    assert 1 + F(1, 14) - F(1, 3) < F(3, 4)
    n, m = F("8.3"), F("8.4")
    assert 15 * (1 - F(8, 225) - F(1, 3) - F(1, 14)) > n
    assert 15 * (1 - F(8, 225)) - 4 - 2 > m
    a, b = F("1.75"), F("2.75")
    assert b + a + 2 < 9 and 2 * a + 4 < 9
    assert a**2 + a * b < n and b**2 < n and 2 * a < m
    assert 2 * a**2 < n and a**2 + 2 * F("2.1") < n
    assert 4 * a + F("1.4") == m and F("1.4") + F("2.1") == 2 * a


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Sprawdzian wymaga uruchomienia bez opcji -O.")
    oznaczenia()
    male_u()
    duze_u()
    print("Wszystkie stałe od n = 17 są poprawne.")
