"""Dowód 026. Dokładne ułamki, bez zewnętrznych bibliotek."""

from fractions import Fraction as F
from itertools import product
from math import isqrt

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

H, U, q, C = map(F, (".274", ".637", "5.6", "10.2"))
L0, L1 = F("3.086"), 3 + F(4, 26)
M0, M1 = F(".135"), F(".285")
u0 = (L0 - 2) / 2
lo, hi = F(".117"), F(".215")
assert max(lo - 3 * lo**2, hi - 3 * hi**2) < 1 / (L1 * (L1 + 1))
assert lo < F(1, 6) < hi
assert (4 * lo**2 + 1 / (4 * L1)) / (1 - lo**2) > M0
assert hi > 1 / (2 * L0)
assert ((L1 + 1) * hi**2 + 1 / (4 * L1)) / (1 - hi**2) < M1
assert hi / (1 - hi) < H and (1 + H) / 2 == U

# §1. Trzy zakresy długości krawędzi.
assert F(".4") * F(".85") <= 1 - 2 * F(".4") + F(".14")
assert (1 + U) * F(".14") <= (1 - H) / 3
assert (1 + F(".41")) / L0 <= F(".85") / F("1.85")
assert 2 / u0 + F(".4") * F("1.85") / F(".41") <= q
assert 8 / (3 * u0) <= q

# §2. Wiersz najlepszego cyklu.
delta_max = M1 / 27
assert L1 * delta_max < F(".183")**2
assert 2 * F(".183") < 1 - H
assert F(".24")**2 > L1 * delta_max + (L1 - 2) * (M1 + 2 * delta_max)**2 / 8
assert 2 * F(".31") - H >= F(".31")
for a in (F(".26"), F(".31")):
    k = (L0 - 2) * (2 * a - H)
    assert 0 < k <= 2 * (F(".5") - a)
    assert k * (F(".5") - a) - k**2 / 4 > L1 * delta_max
assert (L0 - 2) * (2 * F(".31") - H) >= 2 * F(".183")


def upper_sqrt(x):
    """Górne przybliżenie z błędem nie większym niż 1/100000."""
    n = 100_000
    return F(1 + isqrt(x.numerator * n * n // x.denominator), n)


def parabola(t, L, m, K, N, P, theta, r):
    A, B = (1 + r) / L, 1 / r
    if B > P:
        return False
    alpha = m * (2 + theta) * K / (3 * A)
    beta = m * q / A
    for v in (F(0), F(1, t)):
        edge = (1 + theta) * P - alpha * (
            (1 - B * v) * (P - N) + (P - B) * (1 - N * v)
        ) + beta * (1 + (P - 2 * B) * v)
        peak = (1 + 2 * theta) * B * v - theta + (
            1 + 2 * theta + 2 * (alpha * (N - B) + beta) * v
        )**2 / (8 * alpha)
        if edge > C or peak > C * v:
            return False
    return True


choices = [(F(a), F(b)) for a, b in [
    (".4", ".30"), (".7", ".34"), (".7", ".42"), (".5", ".38")
]]
used = [0] * len(choices)
for t in range(27, 48):
    L = 3 + F(4, t - 1)
    u = (L - 2) / 2
    assert L0 <= L <= L1
    slope = (1 + U) * F("1.28") / L - (1 - H)
    assert slope < 0 and F(".4") * slope * t / M1 + (1 + U) / F(".28") <= q * U
    for i in range(27, 57):
        m, n = F(i, 200), F(i + 1, 200)
        h = min(H, n)
        e = upper_sqrt(L * n / t)
        lam = (1 + h) / 2 + e
        z = max(L, (n + L + 1) / (4 * L * n - 1))
        r = min(3 * (z - 2) * (1 - 2 * e - h) / 8,
                (z - 2) * (1 - h) / 4, F(".42"))
        K = (z - r) / (lam + r)
        N = (1 / r + 4 / (3 * z * u)) * z / (z - r)
        assert 0 < r <= z - 2 and K >= 3 and N <= F("7.6"), (t, i, K, N)
        # §3. Przedział małego h_d.
        a = 2 * K / 3
        P = N + q / a
        S = C - q * (2 * U - 4 * U**2 / 3)
        assert S > 1 / u
        if S < P:
            assert 3 * P + q * U <= t + C
            for d in (S, P):
                assert C - q * U - P - 2 * d <= 0
                y = 2 * m * (1 + (C - q * U - P - 2 * d) / t) * (d - 1 / u)
                assert d + U * (q - a * (d - N)) - a * y <= C, (t, i, d)
        # §3. Przedział dużego h_d.
        for index, (theta, r0) in enumerate(choices):
            if parabola(t, L, m, K, N, P, theta, r0):
                used[index] += 1
                break
        else:
            raise AssertionError((t, i, "parabola"))


# §4. Wagi w jednostkach 1/10000. Pierwsza litera identyfikuje
# wiersz (9) z 023. Dwie kolejne wskazują wartości X oraz Y.
weights = {
    "x0U": [0, 4709, 8461, 0, 0, 13406, 0, 0, 0, 0, 0, 0, 2414, 1760, 3999, 8630, 758, 0, 0, 613],
    "xpp": [0, 11250, 5921, 0, 0, 0, 7796, 0, 0, 0, 1358, 0, 3374, 0, 4798, 6021, 3366, 0, 0, 613],
    "xpU": [0, 11799, 4947, 0, 0, 3063, 6419, 0, 0, 0, 0, 0, 4174, 0, 3999, 6870, 2518, 0, 0, 613],
    "xU0": [0, 16326, 3426, 0, 0, 0, 194, 0, 0, 0, 1232, 7025, 0, 0, 8172, 1271, 8117, 0, 0, 613],
    "xUp": [0, 11389, 6199, 0, 0, 0, 6665, 0, 0, 0, 2489, 0, 2708, 0, 5464, 5315, 4073, 0, 0, 613],
    "xUU": [0, 0, 16099, 0, 0, 0, 3539, 3024, 0, 0, 0, 2080, 3153, 0, 5019, 5440, 3947, 0, 0, 613],
    "y0U": [0, 0, 0, 0, 0, 0, 7411, 0, 0, 14287, 3817, 0, 2252, 6933, 0, 4638, 4547, 0, 815, 0],
    "yUU": [0, 0, 4105, 0, 0, 4739, 0, 0, 0, 17526, 0, 0, 3417, 5768, 0, 4051, 5133, 0, 307, 508],
    "b0U": [0, 0, 0, 13500, 0, 16326, 3426, 0, 2631, 0, 0, 3462, 0, 0, 0, 0, 0, 0, 6742, 8172, 0, 0],
    "bUU": [0, 0, 17921, 74, 0, 0, 17921, 74, 2633, 0, 0, 4414, 0, 0, 0, 0, 0, 0, 8172, 8172, 0, 0],
}


class Form(tuple):
    """Współczynniki formy w dziewięciu nieujemnych zmiennych."""

    def __add__(self, other):
        return Form(x + y for x, y in zip(self, other, strict=True))

    def __sub__(self, other):
        return self + (-1) * other

    def __rmul__(self, scalar):
        return Form(scalar * x for x in self)


j, hj, k, hk, y, hy, bj, bk, rho = [
    Form(F(i == n) for i in range(9)) for n in range(9)
]
cases = {
    "x": (F(".75"), F(".25"), F(".75"), hj, 10),
    "y": (F(".5"), F(".5"), F(".5"), hy, 10),
    "b": (F(".75"), F(".75"), F(".75"), hj + hk - rho, 11),
}
assert set(weights) == {
    "x0U", "xU0", "xpp", "xpU", "xUp", "xUU", "y0U", "yUU", "b0U", "bUU"
}
nodes = {"0": F(0), "p": H / (1 - H), "U": U}
assert 0 < nodes["p"] < U
for label, raw in weights.items():
    mode, cx, cy = label
    X, Y = nodes[cx], nodes[cy]
    u, v, w, fee, cost = cases[mode]
    forms = []
    for length, h in ((j, hj), (k, hk), (y, hy)):
        forms.append((h - length, 0))
        for r in (F(".25"), F(".40"), F(".54")):
            assert r <= u0
            forms.append((h - ((1 + r) / L0) * length, 1 / r))
    for length, h, b in ((j, hj, bj), (k, hk, bk)):
        forms.extend([
            ((1 - H) * length - h - b, 0),
            ((1 - H) * y - hy - b, 0),
            (length - h - U * hy - b, 0),
        ])
    if mode == "b":
        for length, h, b in ((j, hj, bj), (k, hk, bk)):
            forms.append((length - h + F(1, 3) * y - F(2, 3) * hy - b, 0))
    forms.extend([(rho - 2 * j, 0), (rho - 2 * k, 0)])
    assert min(raw) >= 0 and len(raw) == len(forms)
    certificate = 0 * j
    burden = F(0)
    for a, (form, price) in zip(raw, forms):
        certificate += F(a, 10000) * form
        burden += F(a, 10000) * price
    assert burden <= cost, (label, burden)
    for ell in (L0, L1):
        bound = (w - w * (u + v) / ell) * hy
        bound += (w * (u + v - 1 - w) / ell) * y - (u * v / ell) * rho
        for r, x, other, length, h, b in (
            (u, X, Y, j, hj, bj), (v, Y, X, k, hk, bk)
        ):
            gain = max(x, (x - H) / H) if mode == "x" else x
            assert ell - r >= (ell - 1 - w) * other >= 0
            penalty = (1 - r / ell) * x - (ell - 1 - w) / ell * other * gain
            bound += (r - r * (1 + w) / ell - penalty) * h
            bound += (r * (w - r) / ell) * length + (1 - r * w / ell) * b
        gap = certificate - (fee - bound)
        assert min(gap) >= 0, (label, ell, gap)

# §5. Jeden lub dwa użyte cykle.
assert 2 * C + q * U <= 24
assert C + F("7.6") + 2 * q * U <= 25
assert 11 + 2 * q * U <= 25
assert C + 10 / (3 * u0) + 2 * q * U <= 25
print(f"OK. Sprawdzono {sum(used)} przedziałów oraz {2 * len(weights)} porównań z §4.")
