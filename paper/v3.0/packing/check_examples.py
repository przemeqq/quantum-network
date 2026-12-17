"""Exact checks for the two connected families in the packing paper.

These tests exercise finite instances. The proof for all orders is in the text.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations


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
    for m in range(1, 17):
        for extra in (0, 1, 7, 100):
            cliques(m, extra)
    for n in range(4, 21, 2):
        for m in range(2, 2*n, 2):
            prism(n, m)
    print("Packing: exact witness scores for 64 glued examples and 99 cubic graphs.")
