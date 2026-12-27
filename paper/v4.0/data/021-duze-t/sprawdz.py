"""Sprawdza na ułamkach wszystkie stałe dowodu z 021."""

from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

T_MIN = 10_000
L_MAX = 3 + F(4, T_MIN - 1)
H, U = F(".205"), F(".603")
a, r = F(".339"), F(".017")
delta, eps = H / T_MIN, F(".007")

# §1. Porównanie ze średnim obwodem i niezależne granice na M.
lower = 1 / (L_MAX * (L_MAX + 1))
lo, hi = F(".164"), F(".1693")
assert lower > F(1, 16)
assert lo < F(1, 6) < hi
assert max(s - 3 * s**2 for s in (lo, hi)) < lower
assert (4 * lo**2 + 1 / (4 * L_MAX)) / (1 - lo**2) > F(".196")
assert ((L_MAX + 1) * hi**2 + F(1, 12)) / (1 - hi**2) < H
assert (1 + H) / 2 < U

# §2–3. Oszacowanie najlepszego cyklu i przeniesienie masy.
assert (1 - U) * (1 - H) >= F(".31")
assert 3 * (1 / F(".31") + 1 / (1 - H)) <= 14
margin = F(1, 2) - F(".491") - 14 * delta
assert 0 < margin < 1 and L_MAX * delta < margin**2
assert 2 * F(".245") - H >= F(".285")
assert 3 * delta / F(".285") < F(".001")
assert F(".491") - F(".001") >= F(".49")
mu = F(".3875")
assert min((2 * F(".49") - H) / 2, 1 - U) >= mu
assert (1 + r) / 3 <= a and (1 + 3 * (1 / mu - 1)) / r <= 338
assert 338 * delta < eps

# §4. Ekstrema funkcji afinicznych w każdej zmiennej oraz paraboli.
for x, y in product((0, U), repeat=2):
    assert a * (x + y) - 2 * (1 - a) * x * y <= H
assert 9 * a**2 / (8 * (1 - a)) < F(".196")
assert H + 2 * (2 + 2 * U) * eps < F(".251") <= 1 - H - a - U * a
for s, y in product((0, 1), (0, U)):
    b = (1 - a - U * a) * s + (2 * (1 - a) - (1 + (1 - a)**2) * s) * y
    assert b >= a * max(s, y)

# §5. Jeden lub dwa cykle przypisane końcom niepokrytej krawędzi.
for count in (1, 2):
    loss = 4 + 2 * U + count * ((3 + 2 * U) + (6 + 2 * U))
    assert loss <= 22 + 10 * U
assert (22 + 10 * U) * 338 < T_MIN - 3
print(f"OK. Stałe z 021 dla t >= {T_MIN}.")
