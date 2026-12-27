"""Kontrola granic liczbowych w dziewiec.md na ułamkach."""
from fractions import Fraction as F


def q(n):
    return F(n, 1000)


def test(warunek):
    if not warunek:
        raise ArithmeticError("Niespełniona nierówność")


def e0(k):
    return (1 + 81 * k) / 20


def bound(k, z):
    return ((z + F(1, 2)) ** 2 * k + F(1, 4) - z * e0(k)) / (z - 2)


def main():
    maximum = F(3, 37)
    for k in (F(0), maximum):
        test(bound(k, 3) < q(109))
        test(e0(k) + 2 * bound(k, q(2530)) < q(519))

    left = F(0)
    for right, z, h, g, a in (
        (q(75), 3, q(360), q(109), q(45)),
        (q(78), q(2400), q(368), q(81), q(33)),
        (q(80), q(2250), q(375), q(68), q(28)),
        (maximum, q(2150), q(378), q(54), q(22)),
    ):
        u = (1 + h) / 2
        test(right / (1 + right) <= (h / (1 + h)) ** 2)
        test(max(bound(left, z), bound(right, z)) <= g)
        test(h * g / (1 - g) <= a and h / (1 - g) < 2)
        test(2 - a - u > 1)
        test(q(3825) * u - q(3750) + 5 * a + q(12250) * right <= 0)
        test(4 * u - 2 + a + q(1175) + q(175) * g / (1 - g) < 2)
        test(q(175) / (1 - g) < 2)
        left = right

    test(q(109) / q(311) < q(351))
    test(q(311) * q(481) > q(109))
    test(q(109) + q(378) ** 2 / 2 < q(181) < 2 * q(301) ** 2)
    test(q(622) / 4 + q(362) / q(622) < q(738))
    test(q(738) + q(378) + q(689) < 2 and 4 * q(301) + q(378) < 2)
    test(q(109) + q(689) * q(19) / q(311) < q(152))
    test(F(8, 15) * q(481) - q(109) / q(1200) > q(152))
    print("036. Test przeniesienia połowy masy dla t >= 5 potwierdzony.")


if __name__ == "__main__":
    main()
