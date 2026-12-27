"""Sprawdzenie (8) dla trzech zakresów średnicy. Tylko biblioteka standardowa."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, lcm

if not __debug__:
    raise SystemExit("Uruchom bez -O.")


def vertices(cuts):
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


def cut(poly, line):
    out = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        p, q = line(*a), line(*b)
        if p >= 0:
            out.append(a)
        if p*q < 0:
            out.append(tuple((p*v-q*u)/(p-q) for u, v in zip(a, b)))
    return out


def triangles():
    start = [(F(0), F(0)), (U, F(0)), (U, U)]
    for sign in (-1, 1):
        for i, j in [(1, 1), (-1, 1), (-1, -1)]:
            p = cut(start, lambda x, y: sign*(x+y-M))
            p = cut(p, lambda x, y: i*(1-2*x))
            p = cut(p, lambda x, y: j*(1-2*y))
            for k in range(2, len(p)):
                yield p[0], p[k-1], p[k]


def integer(v):
    """Liczniki i wspólny mianownik."""
    den = lcm(*(x.denominator for x in v))
    return tuple(int(x*den) for x in v) + (den,)


def layers():
    # Wiersz (a,b,c,d) oznacza a*h + b*t + c*beta <= d w (4).
    cuts = [F(i, 20) for i in range(7)] + [F(1, 3), F('.4'), F('.5'), F('.6'), U]
    for lo, hi in zip(cuts, cuts[1:]):
        E = 4*s*s if hi <= F(1, 3) else H
        V = vertices([
            (-1, 0, 0, 0), (0, -1, 0, 0), (0, 0, -1, 0), (1, 0, 0, H),
            (1, 1, 0, hi), (-1, -1, 0, -lo), (1, 2, 0, 1), (hi, 1, -1-hi, hi*C),
            (-U, 0, 1, 0), (-E, 1-E, -1, 0), (1, -1, 0, 4*s*s),
        ])
        if V:
            yield hi, [integer(v) for v in V]


def values(x, y, params):
    p, o, L = params
    n = 1+y/z
    r, q = p*x, o*y

    def side(x, y, r, q, L, m):
        T = n*(z-r*(1+q*L))-m
        A = T*x-n*r*(z-r-q-(1-q*(1-L))*y)
        B = n*r*(r+q*L+(1-q*(1-L))*y)-T*max(0, 1-2*x)
        return T, A, B

    return ((z-1)*y*max(0, x+y-M), *side(x, y, r, q, L, 0),
            *side(y, x, q, r, 1-L, (x-y)*(z-1)), n, n*y, n*r, n*q)


def coeffs(tri, params):
    # Jak w 051, różnice skończone dają 4! razy współczynniki Bernsteina.
    val = {}
    for m in range(1, 5):
        for i in range(m+1):
            for j in range(m+1-i):
                k = m-i-j
                x, y = ((i*a+j*b+k*c)/m for a, b, c in zip(*tri))
                val[i, j, k] = [(-1)**m*m**4*t for t in values(x, y, params)]
    for i in range(5):
        for j in range(5-i):
            k = 4-i-j
            w = [0]*11
            for a, b, c in product(range(i+1), range(j+1), range(k+1)):
                if a+b+c:
                    mult = comb(i, a)*comb(j, b)*comb(k, c)
                    w = [u+mult*v for u, v in zip(w, val[a, b, c])]
            yield w


def verify(tri, params):
    p, o, _ = params
    if max(p*x for x, y in tri) > 1 or max(o*y for x, y in tri) > 1:
        return False
    diff = min(p*x-o*y for x, y in tri)
    W = []
    for f, T, A, B, T2, A2, B2, n, ny, nr, nq in coeffs(tri, params):
        if min(T, T2) < 0:
            return False
        # Od prawej strony odejmij największy wkład ze strony b.
        c, d, e, den = integer([A2, B2, -n*z])
        largest = max(F(c*h+d*t+e*b, v*den) for h, t, b, v in allv)
        if largest > f:
            return False
        W.append((A, B, -n*z, f-largest, n, ny, nr, nq))
    # Jedno alfa na cały przedział i trójkąt, wspólne dla 15 współczynników.
    for hi, V in bins:
        for a in map(F, ['0', '.05', '.1', '.2']):
            if a and (diff < 2*a or hi > F(1, 3)):
                break
            ok = True
            for A, B, D, F0, n, ny, nr, nq in W:
                change = a*((n*(1-a)-nq)/hi+nr)
                c, d, e, f, _ = integer([A, B-change, D+change, F0-2*a*ny])
                if any(c*h+d*t+e*b > f*v for h, t, b, v in V):
                    ok = False
                    break
            if ok:
                break
        if not ok:
            return False
    return True


# Trójki (100p, 100o, 2 lambda).
CHOICES = [(130, 140, 2), (120, 120, 1), (110, 140, 2), (110, 105, 1),
           (140, 140, 0), (110, 120, 1), (120, 140, 2), (110, 105, 2), (140, 160, 0)]


def solve(tri, depth=0):
    for p, q, w in CHOICES:
        if verify(tri, (F(p, 100), F(q, 100), F(w, 2))):
            return 1
    assert depth < 2, tri
    p, q, r = tri

    def mid(a, b):
        return tuple((u+v)/2 for u, v in zip(a, b))

    u, v, h = mid(p, q), mid(q, r), mid(r, p)
    return sum(solve(t, depth+1) for t in [(p, u, h), (q, v, u), (r, h, v), (u, v, h)])


for z, s in [(F(2), F('.277')), (F('2.05'), F('.2831')), (F('2.1'), F('.287'))]:
    H = s/(1-s)
    U = (1+H)/2
    C = 4*s*s/(1-s*s)
    M = ((z+1)*s*s+1/(4*z))/(1-s*s)
    bins = list(layers())
    allv = [v for hi, vs in bins for v in vs]
    assert (0, 0, 0, 1) in allv
    cells = list(triangles())
    assert len(cells) == 6
    count = sum(solve(tri) for tri in cells)
    print(f"OK: z={z}, s0={s}, liczba trójkątów {count}")
