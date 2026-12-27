"""Sprawdza na ułamkach stałe z dowodu oszacowania dla obręczy."""

from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

TAU = F(79, 50)


def intervals():
    # L < 7 pociąga x = 5. Prawy koniec daje górną granicę na s.
    for i in range(500, 620):
        lo, hi = F(i, 100), F(i + 1, 100)
        # s <= (1+sqrt(1-30/(hi*(hi+1))))/10.
        # Wybieramy H zaokrąglone w górę z dokładnością 1/10000.
        left, right = 1111, 2500
        while right - left > 1:
            mid = (right + left) // 2
            test = F(10 * mid, 10000 + mid) - 1
            if test >= 0 and test**2 >= 1 - 30 / (hi * (hi + 1)):
                right = mid
            else:
                left = mid
        H = F(right, 10000)
        test = 10 * H / (1 + H) - 1
        assert test >= 0 and test**2 >= 1 - 30 / (hi * (hi + 1))
        yield lo, H
    yield F(31, 5), F(21, 100)
    yield F(7), F(1, 4)


def check(lo, H):
    lam = 1 - 2 / lo
    u = (1 + H) / 2
    corners = [F(0), H / 2, F(1, 2)]

    def cost(i, j):
        a, b = corners[i], corners[j]
        c, d = min(a, H / 2), min(b, H / 2)
        return max(F(0), a + b + c + d - lam * (2 * a * b - 2 * c * d) / H)

    P = max(cost(i, j) for i, j in product(range(3), repeat=2))
    T = max(cost(i, j) + cost(j, h) + cost(h, i)
            for i, j, h in product(range(3), repeat=3))
    assert 2 * TAU * u <= 2
    assert max(cost(i, j) for i, j in product(range(2), repeat=2)) <= 2 * H
    assert T >= 6 * H and T >= 2 * P + cost(2, 2)

    if lo < F(28, 5):
        eta = F(9, 2) * (H / (1 + H))**2
        theta = eta / (1 - eta)
        rho = min(1 - eta, 1 - H / (1 - F(5, 2) * H))
    else:
        theta = H / (1 - H)
        rho = 1 - H

    for z, p in product((0, 1), (F(0), u)):
        # z = 1/k. Wszystkie wielkości a, b, d, A, B są podzielone przez k.
        a = TAU * (2 * (1 - z) * P + z * T)
        b = TAU * z * (p + u)
        d = 1 - z + (a + b) / 2
        A = lo - 2 - (a + b) / 2 - theta * d
        B = z + (a - b) / 2
        assert a <= lo
        assert A >= 0
        assert 2 * TAU * u * d <= lo * rho, (lo, H, z, p, "rho")
        assert TAU * (A + p * B) >= lo / 2, (lo, H, z, p, "A")


if __name__ == "__main__":
    for count, args in enumerate(intervals(), 1):
        check(*args)
    print(f"OK: {count} przedziałów L, {4*count} sprawdzenia końców przedziałów.")
