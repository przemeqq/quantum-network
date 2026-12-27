"""Sprawdza granice i współczynniki z mniejszy-prog.md na ułamkach."""

from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

t = 140
L, H, U, delta = map(F, ("3.029", ".235", ".62", ".00168"))
r, lam = F(".135"), F(".725")

# §1. Najlepszy cykl.
assert 3 + F(4, t - 1) <= L and H / t < delta
lo, hi = F(".145"), F(".1883")
assert lo < F(1, 6) < hi
assert max(F(1, 16), lo - 3 * lo**2, hi - 3 * hi**2) < 1 / (L * (L + 1))
assert (4 * lo**2 + 1 / (4 * L)) / (1 - lo**2) > F(".17")
assert ((L + 1) * hi**2 + F(1, 12)) / (1 - hi**2) < H
assert (1 + H) / 2 < U and 2 * U * (1 - U) < F(1, 2)
assert 3 * (1 / (1 - U) + 1 / (1 - H)) <= 14
margin = F(".5") - F(".405") - 14 * delta
assert 0 < margin < 1 and L * delta < margin**2
ma = F(".2")
for lower in (F(".374"), F(".395")):
    assert 2 * ma > H and F(".405") - 3 * delta / (2 * ma - H) > lower
    ma = lower
assert 1 - ma + H / 2 < lam and (2 * ma - H) / 2 >= F(".2775")

# §2–3. Obie barwy wyróżnionego punktu oraz para tej samej barwy.
assert 2 * r <= min(F(".2775"), 1 - H, 1 - U, F(1, 2))
assert L / (r * (3 - r)) <= 8
assert 6 * (3 - r) / ((lam + r) * (1 + r)) >= 17
assert F(9, 68) + 8 * delta < F(".17")

# §4. Dwie różne barwy.
k = 3 * (1 - H) / (1 + r)
assert k - 1 >= F("1.02") and k / r <= 15
assert F(".61") * F("1.02") >= U and F(".61") * 15 <= 10
assert 3 / F("1.1") - 1 >= F("1.72") and 3 / F(".11") <= 28
for z, gain, cost in ((r, F("1.25"), 34), (F(".08"), F("1.45"), 63)):
    b = (1 + H) * (1 + 2 * z / (1 - H))
    assert 3 - lam - z / (1 - H) >= gain * b
    assert 2 * (1 + H) * L / z <= cost * b
for x, y in product((0, 1), repeat=2):
    p = F(".9") * F("1.02") * max(x, y) + F(".1") * F("1.25") * (x + y)
    assert p >= U * x + F(y, 2)
    q = F(".7") * (F("1.72") * x - U * y) + F(".3") * F("1.45") * (x + y)
    assert q >= (1 + U) * x
assert F(".9") * 15 + F(".1") * 34 <= 17
assert F(".7") * 28 + F(".3") * 63 <= 39

# §5. Jeden lub dwa przypisane punkty.
for n in (1, 2):
    assert max(16 + 2 * 17, 8 + n * 39 + (2 - n) * 10) <= 57 * n
assert 2 * 10 + 2 * 57 <= t - 3
print(f"OK. Stałe z 021b dla t >= {t}.")
