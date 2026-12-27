"""Sprawdza granice w teście przeniesienia masy dla t >= 4."""

from fractions import Fraction as Q


H, U, G = Q(".401"), Q(".701"), Q(".251")
A = Q("2.5")
step = Q("0.01")


def constants():
    L = Q(13, 3)
    q = Q(1, 8) - 1 / (L * (L + 1))
    assert q == Q(17, 208) and q < (H / (1 + H))**2
    assert (1 + H) / 2 < U and 2 * U * (1 - U) <= Q(1, 2)
    assert q > Q(1, 36)
    assert ((L + 1) * q + 1 / (4 * L)) / (1 - q) < Q(".539")
    assert Q(13, 28) * Q(".539") < G
    assert G / (1 - U) < Q(".84")
    assert 2 * Q(".608") * (Q(".608") - H) > G
    assert Q("1.16") / (1 - H) + H / (1 - G) < A
    assert Q(".32") / (1 - H)**2 < Q(".892")
    assert A * (1 - U) - U == Q(".0465")
    assert A * (U - Q(".608")) == Q(".2325") > Q(".892") * G
    assert 5 * (G - Q(".6") * (1 - U))**2 / (4 * (1 - U)) < Q(".022")


def same_side():
    def v(w):
        return G - (1 - U) * w

    assert 81 * step >= 2 * H and v(81 * step) > 0
    for i in range(81):
        lo, hi = i * step, (i + 1) * step
        factor = 2 / (1 - Q(".42") * hi) + H * hi / (1 - v(hi)) - A
        cost = Q(".0465") * lo + (Q(".2325") - Q(".892") * v(lo)) * max(0, lo - H)
        assert v(lo) * max(0, factor) <= cost, (lo, hi)


def other_side():
    assert 40 * step == 1 / A and 141 * step >= 2 * U
    for i in range(40, 141):
        lo, hi = i * step, (i + 1) * step
        r = max(0, lo - U) * max(0, lo - 2 * H)
        v = (G - r) / (1 - U)
        if v < 0:
            continue
        w = min(U, (A * hi - 1) / 2)
        f = 2 - A + A * w - w * (1 + w) / hi
        assert (A - 1 / lo) * r >= Q(".022") + f * (v if f >= 0 else Q(".6")), (lo, hi)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Uruchom bez opcji -O.")
    constants()
    same_side()
    other_side()
    print("Sprawdzono stałe oraz 81 i 101 przedziałów dla a >= 5/2.")
