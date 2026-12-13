"""Check the local certificates in the polynomial ring Q[d_ij].

Every atom is a valid inequality on a normalized admissible pseudometric.
No numerical optimizer, external data, or tolerance is used at verification.
"""

from collections import defaultdict, Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O so assertions are active.")

ROOT = Path(__file__).resolve().parents[1] / "certificates"
ONE = ()  # Unit monomial. Edge (i,j) represents d_ij.
GAP = Q(11, 20)


def edge(i, j):
    assert i != j
    return tuple(sorted((i, j)))


def linear(atom, perm):
    """Return a list of coefficient, variable pairs for a nonnegative form."""
    if atom == '1':
        return [(1, ONE)]
    digits = tuple(map(int, atom[1:]))
    if atom[0] == 'm':
        assert len(digits) == len(perm)
        return [(Q(sum(digits) ** 2, 4), ONE)] + [
            (-a * b, edge(i, j))
            for (i, a), (j, b) in combinations(zip(perm, digits), 2)
            if a * b
        ]
    pts = tuple(perm[t] for t in digits)
    if atom[0] == 't':
        i, j, k = pts
        return [(1, edge(i, j)), (1, edge(j, k)), (-1, edge(i, k))]
    i, j = pts
    if atom[0] == 'd':
        return [(1, edge(i, j))]
    assert atom[0] == 'u'
    return [(1, ONE), (-1, edge(i, j))]


def check_file(name):
    lines = (ROOT / (name + '.cert')).read_text().splitlines()
    n, denom = map(int, lines[0].split())
    assert 4 <= n <= 10 and denom > 0
    triples = tuple(tuple(map(int, s)) for s in lines[1].split())
    assert all(len(t) == 3 and max(t) < n for t in triples)
    if name != "fold":
        assert all(len(set(t)) == 3 for t in triples)
    perms = [tuple(map(int, s)) for s in lines[2].split()]
    assert perms and all(sorted(p) == list(range(n)) for p in perms)
    poly = defaultdict(int)

    def add(c, x, y):
        poly[tuple(sorted((x, y)))] += c

    for p in perms:
        for line in lines[3:]:
            weight, *atoms = line.split()
            w = int(weight)
            assert w > 0
            if len(atoms) == 1:
                (atom,) = atoms
                assert atom[0] == 'p'
                a, b, c, d = (p[int(t)] for t in atom[1:])
                add(w, edge(a, c), edge(b, d))
                add(w, edge(a, d), edge(b, c))
                add(-w, edge(a, b), edge(c, d))
            else:
                x, y = atoms
                for (u, a), (v, b) in product(linear(x, p), linear(y, p)):
                    add(w * u * v, a, b)

    # Subtract the asserted identity. The coefficient of every monomial
    # (including the constant and the linear terms) must vanish exactly.
    scale = denom * len(perms)
    add(-scale * (len(triples) * Q(9, 4) - GAP), ONE, ONE)
    for t in triples:
        for a, b in combinations(t, 2):
            if a != b:  # A repeated position contributes zero on the diagonal.
                add(scale, ONE, edge(a, b))
    residual = {k: v for k, v in poly.items() if v}
    assert not residual, (name, list(residual.items())[:3])
    return triples


def edges(triples):
    return {edge(a, b) for t in triples for a, b in combinations(t, 2)}


def five_points():
    """Reduce lists of triples with distinct entries to certified sublists."""
    points = range(5)
    types = list(combinations(points, 3))
    known = set()
    for i in range(8):
        ts = check_file('five' + str(i))
        assert len(ts) == 4
        for p in permutations(points):
            known.add(tuple(sorted(tuple(sorted(p[k] for k in t)) for t in ts)))

    # Pad a minimal bad support to length four by actual remaining entries.
    # Check every possible padding, including repeated triples.
    def colourable(ts):
        pairs = edges(ts)
        return any(
            all(c[i] != c[j] for i, j in pairs) for c in product(range(3), repeat=5)
        )

    minimal = []
    for size in range(1, len(types) + 1):
        for ts in combinations(types, size):
            if any(set(m) <= set(ts) for m in minimal):
                continue
            if not colourable(ts):
                minimal.append(ts)
                assert len(ts) <= 4
                for extra in combinations_with_replacement(types, 4 - size):
                    assert tuple(sorted(ts + extra)) in known
    assert Counter(map(len, minimal)) == {3: 50}
    print(
        "Five positions, minimal non-colourable supports by size:",
        dict(Counter(map(len, minimal))),
    )


def incidence(triples):
    """Sets of triangle indices through each vertex, ignoring private vertices."""
    vertices = {v for t in triples for v in t}
    blocks = [tuple(i for i, t in enumerate(triples) if v in t) for v in vertices]
    return frozenset(b for b in blocks if len(b) >= 2)


def six_triangles():
    """Exhaust all labelled linear partitions on six triples, up to vertex names.

    Pad a smaller partition by disjoint triples. A shared vertex is a block
    of two or more indices. Two blocks meet in at most one index. Each index
    lies in at most three blocks, and empty slots are private vertices.
    """
    base = range(6)
    blocks = [frozenset(b) for k in range(2, 7) for b in combinations(base, k)]
    bank = {}
    for i in range(5):
        ts = check_file("small" + str(i))
        assert all(len(set(a) & set(b)) <= 1 for a, b in combinations(ts, 2))
        pattern = incidence(ts)
        # Isolated triangles used for padding cannot occur in a match.
        assert set().union(*pattern) == set(range(len(ts)))
        for loc in permutations(base, len(ts)):
            key = frozenset(loc)
            code = frozenset(frozenset(loc[j] for j in block) for block in pattern)
            bank.setdefault(key, set()).add(code)

    def can_colour(family, used=(frozenset(),) * 3):
        # Shared vertices in intersecting blocks must have different colours.
        # Private slots can always be filled independently.
        if not family:
            return True
        b, *rest = family
        for i, mask in enumerate(used):
            if not (b & mask):
                if can_colour(rest, used[:i] + (mask | b,) + used[i + 1 :]):
                    return True
                if not mask:
                    break  # unused colours are interchangeable
        return False

    def classify(family):
        if can_colour(sorted(family, key=len, reverse=True)):
            return 'colourable'
        # Any K4 is on shared vertices because private vertices have degree two.
        if any(
            all(a & b for a, b in combinations(four, 2))
            for four in combinations(family, 4)
        ):
            return 'clique'
        for loc, patterns in bank.items():
            code = frozenset(b & loc for b in family if len(b & loc) >= 2)
            if code in patterns:
                return 'other'
        raise AssertionError(family)

    counts = Counter()

    def visit(family, choices, degrees):
        counts[classify(family)] += 1
        for i, b in enumerate(choices):
            if any(degrees[j] == 3 for j in b):
                continue
            rest = [c for c in choices[i + 1 :] if len(b & c) <= 1]
            visit(family + [b], rest, [degrees[j] + (j in b) for j in base])

    visit([], blocks, [0] * 6)
    assert counts == {"colourable": 63425, "clique": 21240, "other": 4440}
    print("Six labelled triangles, including padded smaller cases:", dict(counts))


def main():
    assert check_file("core7") == ((0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 3, 6))
    assert check_file("core10") == tuple(
        (i, j, 4 + k) for k, (i, j) in enumerate(combinations(range(4), 2))
    )
    # In a minimal obstruction with at least seven triangles, each triangle
    # meets two others at distinct vertices. After collapsing one edge,
    # use the better of these two perimeters twice, and the best of four
    # further perimeters four times. The slots can coincide arbitrarily.
    assert check_file("fold") == ((0, 0, 1),) + ((0, 2, 3),) * 2 + ((4, 5, 6),) * 4
    five_points()
    six_triangles()
    print("PASS: clique, folded edge, five-point supports and up to six triangles.")


if __name__ == "__main__":
    main()
