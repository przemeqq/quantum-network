#!/usr/bin/env python3
"""Sprawdza porównania wymierne w dowodzie H47 dla większego s."""

from decimal import Decimal
from fractions import Fraction

if not __debug__:
    raise SystemExit("Uruchom bez opcji -O.")


def f(a: Fraction, k: int | Fraction) -> Fraction:
    return max(Fraction(0), k - a) ** 2 / k


def cap(a: Fraction) -> Fraction:
    return 4 * a**2 - 2 * a - 2


def pair_bound(a: Fraction, m: int) -> Fraction:
    return (min(f(a, m - 1), cap(a)) + min(f(a, m), cap(a))) / 2


def slope_bound(left: Fraction, right: Fraction, m: int) -> Fraction:
    upper_pair = (
        min(f(left, m - 1), cap(right)) + min(f(left, m), cap(right))
    ) / 2
    lower_base = f(right, 2) / 2
    return (upper_pair - lower_base) / (2 * (m - 2))


def exact_slope(a: Fraction) -> Fraction:
    return (5 - 2 * a + Fraction(65, 18) * a**2) / 32


def signed_square_difference(a: Fraction, slope: Fraction) -> Fraction:
    remainder = a + 1 + a**2 / 4 - 2 * slope
    assert remainder > 0
    assert 0 < slope < 1
    return 4 * a**2 * (1 - slope) - remainder**2


def decimal(value: Fraction) -> Decimal:
    return Decimal(value.numerator) / Decimal(value.denominator)


def main() -> None:
    left = Fraction(87, 50)
    right = Fraction(7, 4)
    fixed_slope = Fraction(391, 1000)
    assert (1 + Fraction(8, 5) / 4) ** 2 < 2
    assert cap(left) < 18 * fixed_slope
    for i in range(80, 87):
        for m in range(3, 11):
            assert slope_bound(Fraction(i, 50), Fraction(i + 1, 50), m) <= fixed_slope
    assert signed_square_difference(left, fixed_slope) > 0

    assert f(left, 2) <= cap(left)
    assert f(left, 9) <= cap(left)
    assert cap(right) <= f(right, 10)
    assert Fraction(3, 8) < exact_slope(left) <= exact_slope(right) < Fraction(1, 2)
    assert 1 - exact_slope(left) < Fraction(4, 5) ** 2
    assert left**2 > 4 * (1 - exact_slope(left))
    assert right**2 < 18**2 * (1 - exact_slope(right))
    for m in range(3, 10):
        assert slope_bound(left, right, m) <= exact_slope(left)

    assert signed_square_difference(left, exact_slope(left)) > 0
    assert signed_square_difference(right, exact_slope(right)) < 0
    lower = Fraction(174327548004, 10**11)
    upper = Fraction(174327548005, 10**11)
    assert signed_square_difference(lower, exact_slope(lower)) > 0
    assert signed_square_difference(upper, exact_slope(upper)) < 0
    assert f(right, Fraction(9, 4)) < (63 * f(right, 2) / 2 + pair_bound(right, 10)) / 64
    assert Fraction(2, 9) > (63 * Fraction(1, 8) + 2) / 64

    print("Porównania dokładne: OK")
    print(f"{decimal(1 / (2 * upper))} < s_* < {decimal(1 / (2 * lower))}")


if __name__ == "__main__":
    main()
