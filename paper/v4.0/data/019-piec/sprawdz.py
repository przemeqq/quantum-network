"""Sprawdza granice dla pojedynczego C5 i konstrukcję z rodzina.md."""
from fractions import Fraction as F
from itertools import pairwise

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

for s, bound in [(F(0), -F(23, 72)), (F(1, 6), -F(19, 648)),
                 (F(1, 4), -F(7, 81))]:
    E = F(8, 3) * max(0, s-F(1, 6))
    assert F(94, 9)*s*s-F(23, 72)-F(17, 9)*E == bound < 0
assert -F(7, 81)+F(5, 112) < 0


def verify(m, t):
    k = (m-1)//2
    L = F(3*t+1, t-1)
    a = k*L
    c = 1-(F(3*m+1, 2)-a)/m
    assert 0 < c <= 1 and m+m*c == a+k and F(m+1, 4)+m*c/2 == a/2
    T = 4*t+(t-1)/(4*L)
    for D in (0, 1):
        bound = 4*D+(L+1)*(1-D)+1/(4*L)
        assert (2*a+k)**2/(2*a)+2*m*(1-c)*D+(t-m)*bound == T
    edges = set()
    colors = ["AS"[i % 2] for i in range(m)] + ["A"]*m + ["B", "B"]
    for i in range(m):
        for u, v in pairwise([i, (i+1) % m, 2*m, i+m, 2*m+1, i]):
            edges.add(tuple(sorted((u, v))))
    assert len(edges) == 5*m
    profile = ["".join(sorted((colors[i], colors[j]))) for i, j in edges]
    assert [profile.count(p) for p in ["AA", "AB", "AS", "BS"]] == [1, 3*m+1, m-1, m-1]
    v = 1/(2*L)
    assert (3*t+1)*(1-v*v)+(t-1)*(1+v) == T


cases = [(m, t) for t in range(3, 80) for m in range(3, t+1, 2)]
for case in cases:
    verify(*case)
print("019: granice dla pięciokąta i", len(cases), "par (m,t) potwierdzone.")
