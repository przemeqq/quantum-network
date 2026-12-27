"""Sprawdza stałe i tabelę wag z 023 na ułamkach bez solvera."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

T = 48
L, H, U, delta = map(F, ("3.086", ".264", ".632", ".0055"))
A, B, K, N = map(F, (".394", "5.56", "3.25", "8.85"))
M = F(".151")

# §1. L oznacza tu górną granicę, M dolną.
lo, hi = F(".13"), F(".2034")
assert 3 + F(4, T - 1) <= L and H / T <= delta
assert lo < F(1, 6) < hi
assert max(F(1, 16), lo - 3 * lo**2, hi - 3 * hi**2) < 1 / (L * (L + 1))
assert (4 * lo**2 + 1 / (4 * L)) / (1 - lo**2) > M
assert ((L + 1) * hi**2 + F(1, 12)) / (1 - hi**2) < H
assert (1 + H) / 2 <= U and 2 * U * (1 - U) <= F(1, 2)
r = F(".18")
assert hi / (1 - hi) < H
assert r <= (1 - H) / 4 and (1 + r) / 3 <= A and 1 / r <= B
assert (1 - H) / A - 1 >= F(".868") >= U
assert (1 - H) * B / A <= F("10.39") <= 12 * F(".868")
for x, y in product((0, U), repeat=2):
    assert 12 * (x + y - 2 * x * y) <= F("7.6")
    assert 12 * (x + y - F(4, 3) * x * y) <= F("8.8")

# §2. Lokalizacja najlepszego cyklu i stała w (7).
assert L * delta < F(".131")**2 and F(".262") <= 1 - H
assert F(".5") - F(".131") == F(".369")
assert F(".369") - F(".263") == F(".106")
assert 2 * F(".1845") * F(".106") - (H + 2 * delta)**2 / 8 > 3 * delta
assert 2 * F(".263") - H >= F(".262")
assert 1 - F(".369") + H / 2 <= F(".763")
assert (2 * F(".369") - H) / 2 >= F(".237")
r = F(".118")
assert 2 * r <= min(F(".237"), 1 - H, 1 - U, F(1, 2))
assert 3 / (r * (3 - r)) <= N and (3 - r) / (F(".763") + r) >= K

# §3. Przedziały i dwie parabole.
theta = F(".44")
assert F("9.5") + F("8.8") <= F("18.5")
assert 45 + 24 * U <= T + F("18.5")
assert F(2, 3) * K * (15 - N) >= 12
for v in (F("9.5"), F(15)):
    assert v + U * max(0, 12 - F(2, 3) * K * (v - N)) <= F("18.5")
for p, q, cost in ((9, 0, 14), (15, 12, F("18.5"))):
    assert (2 + theta) * K * (p - N) / 3 >= q
    alpha = M * (2 + theta) * K / (3 * A)
    beta = M * q / A
    for v in (F(0), F(1, T)):
        assert 1 + theta - alpha * (2 - (B + N) * v) + beta * v < 0
        edge = (1 + theta) * p - alpha * (
            (1 - B * v) * (p - N) + (p - B) * (1 - N * v)
        ) + beta * (1 + (p - 2 * B) * v)
        assert edge <= cost
        peak = (1 + 2 * theta) * B * v - theta + (
            1 + 2 * theta + 2 * (alpha * (N - B) + beta) * v
        )**2 / (8 * alpha)
        assert peak <= cost * v


# §4. Tabela w README.md jest jedynym źródłem wag.
class Form(tuple):
    """Forma liniowa w dziewięciu nieujemnych zmiennych."""

    def __add__(self, other):
        return Form(x + y for x, y in zip(self, other, strict=True))

    def __sub__(self, other):
        return self + (-1) * other

    def __rmul__(self, scalar):
        return Form(scalar * x for x in self)


j, hj, k, hk, y, hy, bj, bk, rho = [
    Form(F(i == n) for i in range(9)) for n in range(9)
]
forms = [
    hj - A * j, hk - A * k, hy - A * y,
    (1 - H) * j - hj - bj, (1 - H) * y - hy - bj,
    (1 - H) * k - hk - bk, (1 - H) * y - hy - bk,
    j - hj - U * hy - bj, k - hk - U * hy - bk,
    rho - 2 * j, rho - 2 * k,
    hy - y, j - hj + F(".36") * y - F(".68") * hy - bj,
    k - hk + F(".36") * y - F(".68") * hy - bk,
]
cases = {
    1: (F(".75"), F(".25"), F(".75"), hj, 18),
    2: (F(".5"), F(".5"), F(".5"), hy, 18),
    3: (F(".75"), F(".75"), F(".75"), hj + hk - rho, 20),
}
checked = set()
for line in Path(__file__).with_name("README.md").read_text(encoding="utf-8").splitlines():
    if not line.startswith(("| 1 |", "| 2 |", "| 3 |")):
        continue
    row, corner, *cols = (s.strip() for s in line.strip("|").split("|"))
    row = int(row)
    X, Y = ({"0": F(0), "U": U}[s] for s in corner.strip("$").split(","))
    u, v, w, fee, cost = cases[row]
    weights = [F(n) / 100 for col in cols for n in col.split(",")]
    assert len(weights) == len(forms) and min(weights) >= 0
    assert row == 3 or not any(weights[-2:])
    assert sum(weights[:3]) * B <= cost
    certificate = sum((a * f for a, f in zip(weights, forms)), start=0 * j)
    for ell in (F(3), L):
        assert u + v <= ell and w <= ell - 1
        bound = (w - w * (u + v) / ell) * hy
        bound += (w * (u + v - 1 - w) / ell) * y - (u * v / ell) * rho
        for r, x, other, length, h, b in (
            (u, X, Y, j, hj, bj), (v, Y, X, k, hk, bk)
        ):
            coeff = 1 - r / ell - (ell - 1 - w) / ell * other
            assert coeff >= 0
            bound += (r - r * (1 + w) / ell - x * coeff) * h
            bound += (r * (w - r) / ell) * length + (1 - r * w / ell) * b
        gap = certificate - (fee - bound)
        assert min(gap) >= 0, (row, X, Y, ell, gap)
    checked.add((row, X, Y))
assert checked == {(row, x, U) for row in cases for x in (0, U)} | {(1, U, 0)}

# §5. Jeden lub dwa cykle przypisane końcom niepokrytej krawędzi.
assert 37 + F("7.6") <= T - 3
assert F(".32") * K > 1
assert max(F("18.5") + N, 20) + 24 * U <= T - 2
assert F(".68") * A <= F(".36")
assert F(".32") * B / (1 - A) <= F("2.94")
assert 0 <= 1 - F(".868") + U <= F(".868")
assert 14 + F("2.94") + 12 * (U + 1) + F("7.6") <= T - 2
print(f"OK. Stałe z 023 dla t >= {T} i {2 * len(checked)} porównań z (9).")
