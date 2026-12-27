"""Sprawdza ostrość porównania dwóch rozkładów i stałe pakowania."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import chain, count

if not __debug__:
    raise SystemExit("Uruchom bez opcji -O.")


def graph(cycles):
    pairs = []
    for cycle in cycles:
        assert len(set(cycle)) == len(cycle) and len(cycle) >= 3
        pairs.extend(tuple(sorted(pair)) for pair in zip(cycle, cycle[1:] + cycle[:1]))
    assert len(set(pairs)) == len(pairs)
    return set(pairs)


def test(edges):
    adj = defaultdict(list)
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    bits = {}
    parts = 0
    bipartite = True
    for root in adj:
        if root in bits:
            continue
        parts += 1
        bits[root] = 0
        todo = [root]
        while todo:
            a = todo.pop()
            for b in adj[a]:
                if b not in bits:
                    bits[b] = 1-bits[a]
                    todo.append(b)
                elif bits[b] == bits[a]:
                    bipartite = False
    return parts, bipartite


def witness(n):
    h = n//2
    ids = count()
    u = [next(ids) for _ in range(h)]
    v = [[next(ids) for _ in u] for _ in u]
    color = {i: "A" for i in u} | {i: "B" for i in chain(*v)}
    original, shifted, extra = [], [], []
    for r in range(h):
        original.append([a for i in range(h) for a in (u[i], v[i][r])])
        shifted.append([a for i in range(h) for a in (u[i], v[i][(i+r) % h])])
        paths = []
        for size in (2, n-2):
            interior = [next(ids) for _ in range(size-1)]
            color[interior[0]] = "S"
            for j, a in enumerate(interior[1:]):
                color[a] = "BA"[j % 2]
            paths.append(interior)
        extra.append([u[r], *paths[0], v[r][r], *reversed(paths[1])])
        assert test(graph([original[-1], extra[-1]])) == (1, False)

    left = original + extra
    right = shifted + extra
    assert len(left) == len(right) == n
    assert all(len(c) == n for c in left + right)
    edges = graph(left)
    assert edges == graph(right) and len(edges) == n*n
    assert test(edges) == (1, False)
    assert test(graph(right[1:]))[1]
    assert Counter("".join(sorted((color[i], color[j]))) for i, j in edges) == {
        "AB": h*(2*n-4), "AS": n, "BS": n,
    }
    cut = sum((color[i] == "B") != (color[j] == "B") for i, j in edges)
    assert cut == n*n-n
    s = Q(1, 2*n-4)
    value = h*(2*n-4)*(1-s*s) + n*(1+s)
    assert value == n*n - h*(2-s) == cut+Q(n, 4*(n-2))
    if n == 4:
        vertices = sorted(color)
        assert value == Q(25, 2) and cut == max(
            sum(((bits >> i) ^ (bits >> j)) & 1 for i, j in edges)
            for bits in range(1 << len(vertices))
        )


for n in range(4, 101, 2):
    witness(n)
for n in range(5, 102, 2):
    x = n-2
    gap = [
        Q(1, 6) if (n, m) == (5, 2) else Q(m, 4*x)-Q((m-1)**2, 4*(m*x+1))
        for m in range(2, 102)
    ]
    assert min(gap) == (Q(3, 20) if n == 5 else Q(1, 2*x)-Q(1, 4*(2*n-3)))
print("OK. 49 grafów z dwoma rozkładami i 4900 wartości dla długości nieparzystych.")
