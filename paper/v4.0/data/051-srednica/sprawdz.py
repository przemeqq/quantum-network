"""Dowód nierówności (9) na całym trójkącie. Tylko biblioteka standardowa."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb

if not __debug__:
    raise SystemExit("Uruchom bez -O.")


def vertices():
    # Każdy wiersz (a,b,c,d) oznacza a*h + b*t + c*beta <= d w (5).
    cuts = [
        (-1, 0, 0, 0), (0, -1, 0, 0), (0, 0, -1, 0), (3, 0, 0, 1),
        (30, 45, -75, 8), (-1, 3, -4, 0), (0, 495, -1125, 11), (-2, 0, 3, 0),
    ]

    def det(p, q, r):
        return sum(p[i]*(q[i-2]*r[i-1] - q[i-1]*r[i-2]) for i in range(3))

    out = set()
    for rows in combinations(cuts, 3):
        cols = list(zip(*rows))
        den = det(*cols[:3])
        if den:
            v = tuple(F(det(*[cols[j] if j != i else cols[3] for j in range(3)]), den)
                      for i in range(3))
            if all(a*v[0] + b*v[1] + c*v[2] <= d for a, b, c, d in cuts):
                out.add(v)
    return sorted(out)


V = vertices()
assert len(V) == 9


def cut(poly, line):
    """Przecięcie wielokąta wypukłego z półpłaszczyzną line >= 0."""
    out = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        p, q = line(*a), line(*b)
        if p >= 0:
            out.append(a)
        if p*q < 0:
            out.append(tuple((p*v - q*u)/(p - q) for u, v in zip(a, b)))
    return out


def triangles():
    start = [(F(0), F(0)), (F(2, 3), F(0)), (F(2, 3), F(2, 3))]
    for lo, hi in [(0, F(1, 3)), (F(1, 3), F(3, 4)), (F(3, 4), 2)]:
        for i, j in [(1, 1), (-1, 1), (-1, -1)]:
            p = cut(start, lambda x, y: x+y-lo)
            p = cut(p, lambda x, y: hi-x-y)
            p = cut(p, lambda x, y: i*(1-2*x))
            p = cut(p, lambda x, y: j*(1-2*y))
            for k in range(2, len(p)):
                yield p[0], p[k-1], p[k]


def values(x, y, tau):
    n = 1+y/2

    def side(x, y, m):
        r, q = tau*x, tau*y
        T = n*(2-r*(1+q/2))-m
        A = T*x-n*r*(2-r-q-(1-q/2)*y)
        B = n*r*(r+q/2+(1-q/2)*y)-T*max(0, 1-2*x)
        return [A*h+B*t-2*n*b for h, t, b in V]

    return [y*max(0, x+y-F(1, 3))] + side(x, y, 0) + side(y, x, x-y)


def verify(tri):
    tau = F(3, 2) if all(x+y <= F(3, 4) for x, y in tri) else F(13, 10)
    # Wartości jednorodnych wielomianów stopnia 4 ze znakiem z polaryzacji.
    val = {}
    for m in range(1, 5):
        for i in range(m+1):
            for j in range(m+1-i):
                k = m-i-j
                x, y = ((i*a+j*b+k*c)/m for a, b, c in zip(*tri))
                val[i, j, k] = [m**4*(-1)**m*t for t in values(x, y, tau)]
    for i in range(5):
        for j in range(5-i):
            k = 4-i-j
            w = [0]*(1+2*len(V))
            for a, b, c in product(range(i+1), range(j+1), range(k+1)):
                if a+b+c:
                    mult = comb(i, a)*comb(j, b)*comb(k, c)
                    w = [u+mult*v for u, v in zip(w, val[a, b, c])]
            # Współczynniki Bernsteina pomnożone przez 4!.
            assert w[0] >= max(w[1:1+len(V)]) + max(w[1+len(V):])


cells = list(triangles())
assert len(cells) == 10
for cell in cells:
    verify(cell)
print("OK: 10 trójkątów, 81 par wierzchołków, 15 współczynników na każdą parę.")
