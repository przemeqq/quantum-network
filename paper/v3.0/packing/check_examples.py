"""Exact checks for the decomposition example and two connected families.

These tests exercise finite instances. The proof for all orders is in the text.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product


def decomposition_example():
    """Equal edge sets, with matching primal and dual weights for each LP."""
    P = [(0, 2, 4), (0, 3, 5), (1, 2, 5), (1, 3, 4)]
    Q = [(0, 2, 5), (0, 3, 4), (1, 2, 4), (1, 3, 5)]
    extra = [(6+i, v, 8+3*i+j) for i in range(2) for j, v in enumerate(P[i])]

    def edges(rows):
        result = {frozenset(pair) for row in rows for pair in combinations(row, 2)}
        assert len(result) == 3*len(rows)
        return result

    assert edges(P+extra) == edges(Q+extra)
    strings = ["001212", "120112", "122110", "121201", "121021", "101122"]
    for colour, pair in zip(strings, combinations(Q, 2), strict=True):
        assert all(len({colour[v] for v in tri}) == 3 for tri in pair)
        assert all(len({colour[v] for v in tri}) < 3 for tri in P[:2])

    def verify(base, packing, cover, optimum):
        # The six private vertices can each take a remaining colour.
        possible = set()
        for c in product(range(3), repeat=8):
            mask = sum(1 << i for i, tri in enumerate(base)
                       if len({c[v] for v in tri}) == 3)
            mask += sum(1 << i for i, (z, v, _) in enumerate(extra, 4) if c[z] != c[v])
            possible.add(mask)
        for i in range(10):
            possible.update({m & ~(1 << i) for m in possible})
        assert all(w >= 0 for w in cover)
        for m in range(1 << 10):
            if m not in possible:
                assert sum(cover[i] for i in range(10) if m & (1 << i)) >= 1
        load = [F(0)]*10
        for support, weight in packing:
            assert weight > 0 and support not in possible
            for i in range(10):
                if support & (1 << i):
                    assert support ^ (1 << i) in possible  # minimality
                    load[i] += weight
        assert max(load) <= 1
        assert sum(w for _, w in packing) == sum(cover) == optimum

    left, right = 7 << 4, 7 << 7
    verify(P, [(left | 1, 1), (right | 2, 1)], [int(i in (4, 7)) for i in range(10)], 2)
    verify(Q, [((15 ^ (1 << i)) | (left if i < 2 else right), F(1, 3)) for i in range(4)],
           [F(1, 3)]*4 + [0]*6, F(4, 3))
    print("One graph, two decompositions: verified packing numbers 2 and 4/3.")


def check_score(triples, colours, m):
    t = len(triples)
    h = F(m, t + m)
    v = F(1, 2) - h
    lengths = {"AC": 1 - v*v, "AB": (1 + v)/2, "BC": (1 + v)/2}
    edges = set()
    bad = 0
    loss = F(9*t, 4)
    for tri in triples:
        assert len(set(tri)) == 3
        labels = {colours[i] for i in tri}
        if len(labels) != 3:
            assert labels == {"A", "C"}
            bad += 1
        for i, j in combinations(tri, 2):
            edge = frozenset((i, j))
            assert edge not in edges
            edges.add(edge)
            if colours[i] != colours[j]:
                loss -= lengths["".join(sorted((colours[i], colours[j])))]
    assert bad == m and loss == F(3*m, 4) - F(m*m, t+m)
    return edges


def cliques(m, extra):
    colours = {0: "A"}
    triples = []
    cliques = []
    for k in range(m):
        copy = [0] + list(range(6*k+1, 6*k+7))
        colours.update(zip(copy, "AACBCCA"))
        cliques.append(copy[:4])
        triples.extend(tuple(copy[i] for i in row)
                       for row in ((0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 3, 6)))
    for k in range(extra):
        i = 6*m+2*k+1
        triples.append((0, i, i+1))
        colours.update({i: "B", i+1: "C"})
    edges = check_score(triples, colours, m)
    for clique in cliques:
        assert all(frozenset(pair) in edges for pair in combinations(clique, 2))


def prism(n, m):
    assert n >= 4 and n % 2 == m % 2 == 0 and 0 < m < 2*n
    colours, stars = {}, defaultdict(list)

    def edge(i, j, colour):
        key = tuple(sorted((i, j)))
        assert i != j and key not in colours
        colours[key] = colour
        stars[i].append(key)
        stars[j].append(key)

    for i in range(n):
        for start in (0, n):
            edge(start+i, start+(i+1) % n, "AB"[i % 2])
        if i >= m//2:
            edge(i, i+n, "C")
    for k in range(m):
        a, b, c, d, x = range(2*n+5*k, 2*n+5*k+5)
        for i, j in ((a, x), (b, x), (c, d)):
            edge(i, j, "A")
        for i, j in ((a, c), (b, d)):
            edge(i, j, "B")
        for i, j in ((a, d), (b, c), (x, k//2+(k % 2)*n)):
            edge(i, j, "C")
        patch = {a, b, c, d, x}
        assert sum(len(set(e) & patch) == 1 for e in colours) == 1
    assert len(stars) == 2*n+5*m
    seen, todo = set(), [0]
    while todo:
        i = todo.pop()
        if i not in seen:
            seen.add(i)
            todo.extend(j for pair in stars[i] for j in pair)
    assert seen == set(stars)
    check_score(list(stars.values()), colours, m)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    decomposition_example()
    for m in range(1, 17):
        for extra in (0, 1, 7, 100):
            cliques(m, extra)
    for n in range(4, 21, 2):
        for m in range(2, 2*n, 2):
            prism(n, m)
    print("Packing: exact witness scores for 64 glued examples and 99 cubic graphs.")
