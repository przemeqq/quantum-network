"""Sprawdza osiągalność, podział zakresów i rachunek oszacowania."""

from collections import Counter
from fractions import Fraction as Q
from itertools import count

if not __debug__:
    raise SystemExit("Uruchom bez opcji -O.")


def example(n, t, nu):
    vertex = count(1)
    colors = {0: "A"}
    edges = set()
    cycles = []

    def path(length, end):
        vs = [0]+[next(vertex) for _ in range(length-1)]+[end]
        for i, v in enumerate(vs[1:-1], 1):
            colors[v] = ("S" if i == 1 and length % 2 == 0
                         else "BA"[(length-i) % 2])
        return vs

    for _ in range(nu):
        end = next(vertex)
        colors[end] = "B"
        p, q, r, h = [path(k, end) for k in (1, n-1, 2, n-2)]
        cycles.extend((p+q[-2:0:-1], r+h[-2:0:-1]))
        assert (len(p)+len(r)-2) % 2 == (len(q)+len(h)-2) % 2 == 1
    for _ in range(t-2*nu):
        extra = [0]+[next(vertex) for _ in range(n-1)]
        for i, v in enumerate(extra):
            colors[v] = "AB"[i % 2]
        cycles.append(extra)
    for c in cycles:
        assert len(c) == len(set(c)) == n
        edges.update(tuple(sorted(e)) for e in zip(c, c[1:]+c[:1]))
    W = n*t
    assert len(edges) == W and len(cycles) == t
    assert Counter("".join(sorted((colors[i], colors[j]))) for i, j in edges) == Counter({
        "AB": W-4*nu, "AS": 2*nu, "BS": 2*nu,
    })
    assert sum((colors[i] == "B") != (colors[j] == "B") for i, j in edges) == W-2*nu
    u = Q(nu, W-4*nu)
    optimum = W-2*nu+nu*u
    assert optimum == (W-4*nu)*(1-u*u)+2*nu*(1+u)
    assert 0 <= u <= Q(1, 4)
    if nu:
        z = Q(W, 2*nu)-2
        assert z >= n-2 and u == 1/(2*z)
        assert optimum == W-nu*(2-1/(n*Q(t, nu)-4))
        assert ((z == 2) == (n == 4 and 2*nu == t))


def cover():
    # 054 działa od lewego końca w prawo. 055 działa do prawego końca.
    # Ostatnia wartość z w 054 rozpoczyna nieograniczoną półprostą.
    high = [(Q(2), Q(".277")), (Q("2.05"), Q(".2831")), (Q("2.1"), Q(".287"))]
    middle = [(Q("2.05"), Q(".277")), (Q("2.1"), Q(".2831"))]
    top = Q(".287")
    low = Q(10**11, 348655096008)  # s_* jest mniejsze na mocy 053
    assert high[0][0] == 2 and high[-1][1] >= low
    for (left, height), (right, _) in zip(high, high[1:]):
        assert left < right
        assert any(z_max >= right and s_min <= height and top >= low
                   for z_max, s_min in middle)


cover()
total = 0
for n in range(4, 33, 2):
    for t in range(1, 25):
        for nu in range(t//2+1):
            example(n, t, nu)
            total += 1
print(f"OK. {total} konstrukcji i przejścia między zakresami 053, 054 i 055.")
