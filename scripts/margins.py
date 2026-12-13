"""Verify the quadratic identities and the reduction to six-point supports.

All polynomial coefficients are rational. Each square has 16 coefficients:
constant first, then the 15 distances in lexicographic order. A factor 'bad'
is the negative of the target. It is nonnegative under the contradiction
hypothesis, so certificates containing it are valid by contradiction.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from pathlib import Path
import certificates

if not __debug__:
    raise RuntimeError("Run without -O so assertions are active.")

ROOT = Path(__file__).resolve().parents[1] / "certificates"
POINTS = tuple(range(6))
PAIRS = list(combinations(POINTS, 2))
TYPES = list(combinations(POINTS, 3))
ONE = ()
REF = (0, 1, 2)
MATCH = (3, 4, 5)


def d(i, j):
    assert i in POINTS and j in POINTS and i != j
    return tuple(sorted((i, j)))


def perimeter(t):
    return [(1, d(i, j)) for i, j in combinations(t, 2)]


def loss(t):
    return [(Q(9, 4), ONE)] + [(-1, e) for _, e in perimeter(t)]


def scale(a, form):
    return [(a * b, e) for b, e in form]


def cost(t):
    return [(1, d(i, j)) for i, j in zip(REF, t)]


def verify(
    name, margin=None, splits=(), *, ref_weight=Q(5, 2), distance_weight=Q(1, 4)
):
    lines = (ROOT / (name + '.cert')).read_text().splitlines()
    n, den = map(int, lines[0].split())
    assert n == 6 and den > 0
    triples = tuple(tuple(map(int, t)) for t in lines[1].split())
    assert all(t in TYPES for t in triples)
    maps = [tuple(map(int, t)) for t in lines[2].split()]
    assert maps and all(tuple(sorted(t)) == POINTS for t in maps)
    constraints = {}
    if margin is None:
        target = [(-Q(11, 20), ONE)] + [p for t in triples for p in loss(t)]
        # Every relabelling must preserve the target if 'bad' occurs.
        count = Counter(e for t in triples for _, e in perimeter(t))
        for p in maps:
            assert count == Counter(
                d(p[i], p[j]) for t in triples for i, j in combinations(t, 2)
            )
    else:
        assert triples == (MATCH,) and maps == [POINTS]
        target = (
            loss(MATCH)
            + scale(ref_weight, loss(REF))
            + [
                (distance_weight, d(1, 3)),
                (-distance_weight, d(0, 3)),
                (Q(1, 16), d(0, 2)),
                (-Q(1, 16), d(1, 2)),
                (-margin, ONE),
            ]
        )
        constraints['e0'] = loss(MATCH) + scale(-1, loss(REF))
        for i, t in enumerate(list(permutations(MATCH))[1:], 1):
            constraints['e' + str(i)] = cost(t) + scale(-1, cost(MATCH))
        for code in splits:
            pair, threshold = code.split(':')
            i, j = map(int, pair.lstrip('-'))
            constraints[code] = scale(
                -1 if pair.startswith('-') else 1, [(1, d(i, j)), (-Q(threshold), ONE)]
            )
    constraints['bad'] = scale(-1, target)
    one = [(1, ONE)]
    residual = defaultdict(int)

    def form(code, p):
        if code in constraints:
            return constraints[code]
        return certificates.linear(code, p)

    for p in maps:

        def add(f, g, c):
            for (a, e), (b, h) in product(f, g):
                residual[tuple(sorted((e, h)))] += c * a * b

        add(one, target, -den)
        for row in lines[3:]:
            weight, *args = row.split()
            w = int(weight)
            assert w > 0
            if len(args) == 2:
                add(form(args[0], p), form(args[1], p), w)
                continue
            (code,) = args
            if code[0] == 's':
                values = list(map(int, code[1:].split(',')))
                assert len(values) == 16
                u = list(zip(values, [ONE] + [d(p[i], p[j]) for i, j in PAIRS]))
                add(u, u, w)
                continue
            vertices = [p[int(i)] for i in code[1:]]
            assert len(set(vertices)) == len(vertices)
            if code[0] == 'p':
                a, b, c, h = vertices
                for i, j, k, l, z in [
                    (a, c, b, h, 1),
                    (a, h, b, c, 1),
                    (a, b, c, h, -1),
                ]:
                    add([(1, d(i, j))], [(1, d(k, l))], z * w)
                continue
            i, j, k = vertices
            if code[0] == 'a':
                # 4*d_jk*loss(ijk) - (d_ij-d_ik)^2
                f = [(1, d(i, j)), (-1, d(i, k))]
                add(loss(vertices), [(1, d(j, k))], 4 * w)
                add(f, f, -w)
            else:
                assert code[0] == 'b'
                # 1 - d_jk - (d_ij+d_ik-1)^2
                f = [(1, d(i, j)), (1, d(i, k)), (-1, ONE)]
                add(one, one + [(-1, d(j, k))], w)
                add(f, f, -w)
    wrong = [(key, v) for key, v in residual.items() if v]
    assert not wrong, (name, wrong[:1])
    return triples


def margins():
    # All four weak sign combinations of the first two comparisons are
    # covered. The last of the four is bisected once more at 2/5.
    k = 0
    for s, t in product(('-', ''), repeat=2):
        prefix = (s + '25:0.30', t + '14:0.30')
        for suffix in ([('-03:0.4',), ('03:0.4',)] if s == t == '' else [()]):
            k += 1
            verify('margin' + str(k), Q(3, 20), prefix + suffix)
    assert k == 5
    print("PASS: five margin certificates, giving the uniform bound 3/10 for t >= 7.")


def supports():
    # A colouring of the six labels covers every subset of its rainbow triples.
    full = 1 << len(TYPES)
    good = bytearray(full)
    for c in product(range(3), repeat=6):
        mask = sum(1 << j for j, t in enumerate(TYPES) if len({c[i] for i in t}) == 3)
        sub = mask
        while sub:
            good[sub] = 1
            sub = (sub - 1) & mask
    good[0] = 1
    minimal = []
    for mask in range(1, full):
        if good[mask]:
            continue
        rest = mask
        while rest:
            bit = rest & -rest
            if not good[mask ^ bit]:
                break
            rest -= bit
        if not rest:
            minimal.append(tuple(i for i in range(len(TYPES)) if mask >> i & 1))
    # Restrict to one occurrence of each member of a minimal obstruction.
    # Pad to seven by repeating the best remaining perimeter. A sublist of
    # four of these seven occurrences is enough in some cases.
    bank = set()
    perms = list(permutations(POINTS))
    for k in range(8):
        for ts in (verify('six' + str(k)), certificates.check_file('five' + str(k))):
            assert len(ts) in (4, 7)
            for p in perms:
                bank.add(
                    tuple(
                        sorted(TYPES.index(tuple(sorted(p[i] for i in t))) for t in ts)
                    )
                )
    for support in minimal:
        assert len(support) <= 7
        for pad in range(len(TYPES)):
            ts = tuple(sorted(support + (pad,) * (7 - len(support))))
            assert ts in bank or any(s in bank for s in combinations(ts, 4)), (
                support,
                pad,
            )
    counts = Counter(map(len, minimal))
    assert counts == {3: 240, 5: 72}
    print(
        "PASS:",
        full,
        "supports on six labels. Minimal obstructions by size:",
        dict(counts),
    )


def limitation():
    """Two equilateral triples where the local inequality limits the method."""
    a, b, h = Q(7432, 10000), Q(7046, 10000), Q(5117, 10000)
    assert 0 < b <= a <= Q(3, 4) and h >= Q(1, 2)
    # After distributing each group's total mass equally, the remaining
    # two-variable quadratic form is positive semidefinite.
    assert (2 * h - 1) ** 2 <= (1 - 4 * a / 3) * (1 - 4 * b / 3)

    def dist(i, j):
        if i == j:
            return 0
        if (i in REF) != (j in REF):
            return h
        return a if i in REF else b

    for i, j, k in product(POINTS, repeat=3):
        assert dist(i, k) <= dist(i, j) + dist(j, k)
        for l in POINTS:
            assert dist(i, j) * dist(k, l) <= dist(i, k) * dist(j, l) + dist(
                i, l
            ) * dist(j, k)
    assert all(
        sum(dist(i, j) for i, j in zip(REF, p)) == 3 * h for p in permutations(MATCH)
    )
    assert 5 * (Q(9, 4) - 3 * a) + 2 * (Q(9, 4) - 3 * b) == Q(234, 625)
    print("PASS: the local method alone cannot exceed 234/625.")


if __name__ == "__main__":
    margins()
    supports()
    limitation()
