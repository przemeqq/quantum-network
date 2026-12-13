"""The two-conflict estimate and all simple cubic graphs through order ten."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from margins import verify

if not __debug__:
    raise RuntimeError("Run without -O so assertions are active.")


def branches(tree, prefix=()):
    """The left child tests <= and the right child >=, so ties are covered."""
    if tree is None:
        yield prefix
        return
    comparison, left, right = tree
    yield from branches(left, prefix + ('-' + comparison,))
    yield from branches(right, prefix + (comparison,))


def inequalities():
    first = ("01:0.70", None, None)
    last = ("13:0.45", None, None)
    tree = (
        "25:0.30",
        ("14:0.30", None, first),
        ("14:0.30", None, ("03:0.4", None, last)),
    )
    leaves = list(branches(tree))
    assert len(leaves) == 7
    for i, splits in enumerate(leaves, 1):
        verify(
            "ten" + str(i),
            Q(1, 8),
            splits,
            ref_weight=Q(3, 2),
            distance_weight=Q(21, 100),
        )
    # Two conflicts consume four distinct triangles. Combine with the
    # five certificates in margins.py by taking a convex combination.
    for t, expected in [
        (10, Q(1, 2)),
        (11, Q(21, 40)),
        (12, Q(11, 20)),
        (13, Q(23, 40)),
        (14, Q(3, 5)),
    ]:
        alpha = Q(t - 10, 4)
        weight = (1 - alpha) * Q(3, 2) + alpha * Q(5, 2)
        assert 4 + 4 * weight == t
        assert 4 * ((1 - alpha) * Q(1, 8) + alpha * Q(3, 20)) == expected
    print("PASS: seven two-conflict certificates and the interpolated bounds.")


def graphs(n):
    # Fix the neighbours of 0 to be 1,2,3 by relabelling. Process the
    # other vertices in order, filling only edges to higher labels.
    def visit(i, remaining, edges):
        if i == n:
            assert not any(remaining)
            yield edges
            return
        available = [j for j in range(i + 1, n) if remaining[j]]
        for neighbours in combinations(available, remaining[i]):
            left = remaining.copy()
            left[i] = 0
            for j in neighbours:
                left[j] -= 1
            yield from visit(i + 1, left, edges + [(i, j) for j in neighbours])

    yield from visit(1, [0, 2, 2, 2] + [3] * (n - 4), [(0, j) for j in (1, 2, 3)])


def witness(n, edges):
    used = [set() for _ in range(n)]

    def visit(i):
        if i == len(edges):
            return []
        a, b = edges[i]
        for c in range(3):
            if c in used[a] or c in used[b]:
                continue
            used[a].add(c)
            used[b].add(c)
            tail = visit(i + 1)
            if tail is not None:
                return [c] + tail
            used[a].remove(c)
            used[b].remove(c)
        return None

    return visit(0)


def small_orders():
    for n, expected in [(4, 1), (6, 7), (8, 553)]:
        count = 0
        for edges in graphs(n):
            assert len(set(edges)) == len(edges) == 3 * n // 2
            result = witness(n, edges)
            assert result is not None and len(result) == len(edges)
            for v in range(n):
                assert sorted(c for e, c in zip(edges, result) if v in e) == [0, 1, 2]
            count += 1
        assert count == expected, (n, count)
        print(
            f"PASS: all {count} cubic graphs of order {n} with fixed neighbours of 0 are three-edge-colourable."
        )


def petersen_edges():
    edges = [(i, (i + 1) % 5) for i in range(5)]
    edges += [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    edges += [(i, 5 + i) for i in range(5)]
    return edges


def neighbours(edges):
    return [
        frozenset(j if v == i else i for i, j in edges if v in (i, j))
        for v in range(10)
    ]


def isomorphic(src, tgt):
    """Match the vertex having the most already assigned neighbours next."""
    p = [None] * 10

    def visit(rest, used):
        if not rest:
            return sorted(p) == list(range(10)) and all(
                {p[j] for j in src[i]} == tgt[p[i]] for i in range(10)
            )
        i = max(rest, key=lambda i: len(src[i] - rest))
        ns = {p[v] for v in src[i] - rest}
        for j in range(10):
            if j in used or ns != tgt[j] & used:
                continue
            p[i] = j
            if visit(rest - {i}, used | {j}):
                return True
            p[i] = None
        return False

    return visit(set(range(10)), set())


def order_ten():
    # Subdivide edge 01 of each K4 and join the two new vertices.
    half = [(0, 4), (1, 4), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    bridge = half + [(i + 5, j + 5) for i, j in half] + [(4, 9)]
    assert sum(i < 5 <= j for i, j in bridge) == 1
    assert witness(10, petersen_edges()) is None
    assert witness(10, bridge) is None
    models = {'Petersen': neighbours(petersen_edges()), 'bridge': neighbours(bridge)}
    counts = Counter()
    for edges in graphs(10):
        assert len(set(edges)) == len(edges) == 15
        colours = witness(10, edges)
        if colours is not None:
            assert len(colours) == len(edges)
            assert all(
                sorted(c for e, c in zip(edges, colours) if v in e) == [0, 1, 2]
                for v in range(10)
            )
            counts['colourable'] += 1
            continue
        src = neighbours(edges)
        for name, model in models.items():
            if isomorphic(src, model):
                counts[name] += 1
                break
        else:
            raise AssertionError(edges)
    assert counts == {'colourable': 131395, 'Petersen': 360, 'bridge': 1350}
    print('PASS: order ten with fixed neighbours of 0:', dict(counts))


if __name__ == "__main__":
    inequalities()
    small_orders()
    order_ten()
