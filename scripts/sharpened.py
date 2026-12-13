"""Exact arithmetic for the research note, independent of the Lean proof."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil

if not __debug__:
    raise RuntimeError("Run without -O so assertions are active.")

# Threshold and matching coefficient, from smallest to largest.
bounds = [(F(1, 8), F(12, 5)), (F(18, 125), F(5, 2)), (F(2, 11), F(14, 5)),
          (F(19, 100), F(29, 10)), (F(41, 200), F(16, 5))]


def local(d, k):
    r = F(2)
    for i in range(10):
        assert 0 <= r < k
        f = F(ceil(100*(k + (r*r + F(9, 4))/(2*(k-r)))), 100)
        if f <= 2*k-r:
            return i
        u = F(round(100*(F(3, 2)-(f+1)*d)), 100)
        assert 0 < u < 3
        next_r = F(ceil(100*(2 + 2*u*(f+1) + (u*u-3*u)/d)), 100)
        if next_r <= 0:
            return i+1
        assert next_r < r
        r = next_r
    raise AssertionError((d, k))


assert [local(d, k) for d, k in bounds] == [3, 3, 4, 5, 7]


def loop(n, intercept, slope, levels):
    total = bounds[levels-1][0]
    minimum = F(0)
    for d, k in reversed(bounds[:levels]):
        assert total - (n-2)*minimum <= d
        minimum = (intercept - 2*k*total)/slope
    assert n*minimum > total


loop(3, F(5, 4), 6, 3)
loop(5, F(19, 14), 9, 5)

# The K4 on 0,1,2,3 obstructs a three-colouring. Check the actual distances
# on all seven vertices and the rank-two Gram identity entry by entry.
triangles = [(0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 3, 6)]
edges = {pair for t in triangles for pair in combinations(t, 2)}
assert len(edges) == 12 and set(combinations(range(4), 2)) <= edges
bucket = [0, 0, 2, 1, 2, 2, 0]
x, y = [-3, 10, -3], [1, 0, -1]
distance = [[0, 65, 91], [65, 0, 65], [91, 65, 0]]


def d(i, j):
    return F(distance[bucket[i]][bucket[j]], 100)


for i, j in product(range(7), repeat=2):
    a, b = bucket[i], bucket[j]
    assert 0 <= d(i, j) == d(j, i) and d(i, i) == 0
    assert 100*(1-2*d(i, j)) == x[a]*x[b] + 91*y[a]*y[b]
for i, j, k, l in product(range(7), repeat=4):
    assert d(i, j) <= d(i, k) + d(k, j)
    assert d(i, j)*d(k, l) <= d(i, k)*d(j, l) + d(i, l)*d(j, k)
score = sum(d(i, j) for i, j in edges)
assert score == F(169, 20) and 9-score == F(11, 20)
print("Exact checks passed for all five local bounds, both loops and the seven-vertex witness.")

# Independent check of the sharp three-point result on this graph. For a
# repeated class, the perimeter is twice one distance. The four triangles
# contribute at most 2d + 3P, where d is the largest side and P the sum
# of the three class distances. Weights (5,5,3) on the classes give 169/20.
assert F((5+5+3)**2, 4*5) == score
for labels in product(range(3), repeat=7):
    lengths = [F(distance[labels[i]][labels[j]], 100) for i, j in edges]
    assert sum(lengths) <= score
    assert any(len({labels[i] for i in t}) < 3 for t in triangles)
print("All 2,187 maps into the witness metric checked.")
