"""Kontrola znanego wyniku dla cykli. Tylko arytmetyka dokładna."""

from fractions import Fraction as Q
from itertools import product


def cut(n):
    """Największe cięcie. Pierwszą barwę ustalamy, pamiętamy dwie ostatnie wartości."""
    best = {0: 0}
    for _ in range(n - 1):
        best = {c: max(val + (old != c) for old, val in best.items()) for c in (0, 1)}
    return max(val + (c != 0) for c, val in best.items())


def check(n):
    x = n - 2
    odd = n % 2
    s = Q(odd, 2 * x)
    points = [i % 2 for i in range(n - odd)] + [2] * odd
    p, q = 1 - s * s, (1 + s) / 2
    table = ((0, p, q), (p, 0, q), (q, q, 0))
    for i, j, k, l in product(range(3), repeat=4):
        assert table[i][j] <= table[i][k] + table[k][j]
        assert table[i][j] * table[k][l] <= (
            table[i][k] * table[j][l] + table[i][l] * table[j][k]
        )
    score = sum(table[points[i - 1]][points[i]] for i in range(n))
    baseline = cut(n)
    assert baseline == n - odd
    assert score - baseline == Q(odd, 4 * x)
    if odd:
        # Masy z wniosku 17 po zsumowaniu na trzech klasach.
        energy = x * x * p + 2 * x * q
        assert x * score == energy == Q((2 * n - 3) ** 2, 4)
    else:
        assert score == n
    return score, baseline, score - baseline


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O.")
    for length in range(4, 32):
        value, base, gain = check(length)
        print(f"C{length}  |  {value}  |  {base}  |  {gain}")
