"""Cross-check each degree-two identity on an interpolation grid of 136 points.

Distances in this test are formal variables. The grid contains the origin,
each unit vector and every sum of two unit vectors, allowing repetition.
All values are multiplied by 400 for linear forms and by 160000 for quadratics.
"""

from pathlib import Path
from itertools import combinations, combinations_with_replacement, permutations
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run without -O so assertions are active.")

folder = Path(__file__).resolve().parents[1] / "certificates"
edges = list(combinations(range(6), 2))


def check(path):
    header, ts, perm, *rows = path.read_text().splitlines()
    n, den = map(int, header.split())
    assert n == 6 and den > 0
    triples = [tuple(map(int, t)) for t in ts.split()]
    maps = [list(map(int, p)) for p in perm.split()]
    rows = [(int(w), a) for w, *a in (row.split() for row in rows)]
    family = path.stem.rstrip('0123456789')
    # Twice the reference coefficient, then the distance coefficient
    # and target constant in units of 1/400.
    parameters = {'margin': (5, 100, 60), 'ten': (3, 84, 55)}
    for x, y in combinations_with_replacement(range(16), 2):
        matrix = [[0] * 6 for _ in range(6)]
        for idx in (x, y):
            if idx:
                i, j = edges[idx - 1]
                matrix[i][j] += 1
                matrix[j][i] += 1
        value = 0
        for pi in maps:

            def d(i, j):
                return matrix[pi[i]][pi[j]]

            def deficit(t):
                i, j, k = t
                return 900 - 400 * (d(i, j) + d(i, k) + d(j, k))

            if family in parameters:
                k, b, threshold = parameters[family]
                target = (
                    deficit((3, 4, 5))
                    + k * deficit((0, 1, 2)) // 2
                    + b * (d(1, 3) - d(0, 3))
                    + 25 * (d(0, 2) - d(1, 2))
                    - threshold
                )
            else:
                assert family == 'six'
                target = sum(deficit(t) for t in triples) - 220

            def factor(s):
                if s == 'bad':
                    return -target
                if s == '1':
                    return 400
                if ':' in s:
                    ij, r = s.split(':')
                    i, j = map(int, ij.lstrip('-'))
                    threshold = 400 * Fraction(r)
                    assert threshold.denominator == 1
                    return (1 if ij[0] != '-' else -1) * (
                        400 * d(i, j) - threshold.numerator
                    )
                digits = list(map(int, s[1:]))
                if s[0] == 'e':
                    if digits == [0]:
                        return deficit((3, 4, 5)) - deficit((0, 1, 2))
                    alt = list(permutations((3, 4, 5)))[digits[0]]
                    return 400 * sum(d(i, alt[i]) - d(i, i + 3) for i in range(3))
                if s[0] == 'm':
                    return 100 * sum(digits) ** 2 - 200 * sum(
                        digits[i] * digits[j] * d(i, j)
                        for i in range(6)
                        for j in range(6)
                    )
                if s[0] == 't':
                    i, j, k = digits
                    return 400 * (d(i, j) + d(j, k) - d(i, k))
                i, j = digits
                assert s[0] in 'ud'
                return 400 * (d(i, j) if s[0] == 'd' else 1 - d(i, j))

            value -= den * 400 * target
            for w, args in rows:
                if len(args) == 2:
                    value += w * factor(args[0]) * factor(args[1])
                    continue
                (a,) = args
                if a[0] == 's':
                    c, *weights = map(int, a[1:].split(','))
                    q = (c + sum(b * d(*e) for b, e in zip(weights, edges))) ** 2
                elif a[0] == 'p':
                    i, j, k, l = map(int, a[1:])
                    q = d(i, k) * d(j, l) + d(i, l) * d(j, k) - d(i, j) * d(k, l)
                else:
                    i, j, k = map(int, a[1:])
                    if a[0] == 'b':
                        q = 1 - d(j, k) - (d(i, j) + d(i, k) - 1) ** 2
                    else:
                        assert a[0] == 'a'
                        q = (
                            d(j, k) * deficit((i, j, k)) // 100
                            - (d(i, j) - d(i, k)) ** 2
                        )
                value += 160000 * w * q
        assert value == 0, (path, x, y, value)


if __name__ == '__main__':
    for name, count in [('six', 8), ('margin', 5), ('ten', 12)]:
        for i in range(count):
            check(folder / (name + str(i + (name != 'six')) + '.cert'))
    print('PASS: 25 quadratic identities at 136 interpolation nodes each.')
