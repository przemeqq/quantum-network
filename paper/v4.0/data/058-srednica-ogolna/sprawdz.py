"""Dłuższe cykle przy mniejszej średnicy. Tylko biblioteka standardowa."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt, lcm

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
    # Wiersz (a,b,c,d) oznacza a*h + b*t + c*beta <= d w 054, (4).
    cuts = [F(i, 20) for i in range(7)]
    cuts += [F(1, 3)] + [F(i, 50) for i in range(18, 25)] + [F(i, 20) for i in range(10, 15)] + [U]
    for lo, hi in zip(cuts, cuts[1:]):
        E = 4*s*s if hi <= F(1, 3) else H
        V = vertices([
            (-1, 0, 0, 0), (0, -1, 0, 0), (0, 0, -1, 0), (1, 0, 0, H),
            (1, 1, 0, hi), (-1, -1, 0, -lo), (1, 2, 0, 1), (hi, 1, -1-hi, hi*C),
            (-U, 0, 1, 0), (-E, 1-E, -1, 0), (1, -1, 0, 4*s*s),
        ])
        if V:
            yield hi, [integer(v) for v in V]


def upper(k, p):
    """Ograniczenie na p_ab przy hipotetycznej dolnej granicy p."""
    return (1 + (F(25, 4)*k + 1-p)/3)**2 / 2


def local_minimum(tri, side):
    x = min(v[side] for v in tri)
    y = max(v[1-side] for v in tri)
    return max(0, W-y, (x*(1-C)-(1+x)*(P-M0))/(1-x))


def coeffs(tri, model):
    # Jak w 051, różnice skończone dają 5! razy współczynniki Bernsteina.
    val = {}
    for m in range(1, 6):
        for i in range(m+1):
            for j in range(m+1-i):
                k = m-i-j
                x, y = ((i*a+j*b+k*c)/m for a, b, c in zip(*tri))
                val[i, j, k] = [(-1)**(5-m)*m**5*t for t in model(x, y)]
    for i in range(6):
        for j in range(6-i):
            k = 5-i-j
            w = [0]*17
            for a, b, c in product(range(i+1), range(j+1), range(k+1)):
                if a+b+c:
                    mult = comb(i, a)*comb(j, b)*comb(k, c)
                    w = [u+mult*v for u, v in zip(w, val[a, b, c])]
            yield w


def verify(tri, params):
    alt, sharp, p, o, lam, gamma, mode = params
    p, o, lam, gamma = F(p, 100), F(o, 100), F(lam, 2), F(gamma, 10)
    assert alt in (0, 1) and sharp in (0, 1, 2) and mode in (0, 1)
    assert 0 <= gamma <= z-1-F('.4') and 0 <= lam <= 1 and min(p, o) >= 0
    for x, y in tri:
        assert p*x+o*y <= z and lam*p*x <= 1 and (1-lam)*o*y <= 1

    def model(X, Y):
        n = 1 if alt else 1+Y/z
        r, q = p*X, o*Y

        def side(i, x, y, r, q, L, m):
            T = n*(z-r*(1+q*L))-m
            A = T*x-n*r*(z-r-q-(1-q*(1-L))*y)
            coeff = 0
            if sharp == 0:
                slope = max(0, 1-2*x)
            elif sharp == 1:
                slope = 1-2*x+M0-y-x*H+y*(x+y+x*H-M0)/(1+U)
                coeff = T*x*(1-y/(1+U))
            else:
                slope = 1-2*x+local[i]
            B = n*r*(r+q*L+(1-q*(1-L))*y)-T*slope
            return T, A, B, coeff

        rhs = (z-1)*Y*((X-H) if alt else max(0, X+Y-M))
        a = side(0, X, Y, r, q, lam, 0)
        b = side(1, Y, X, q, r, 1-lam, (X if alt else X-Y)*(z-1))
        d1 = n*(z*(M0-Y+Y*(X+Y-M0)/(1+U))-2*X-Y+M0)
        d2 = n*z*X*(1-Y/(1+U))
        d3 = n*(z*(2*X-1)-2*X-Y+M0)
        return rhs, *a, *b, n, n*Y, n*r, n*q, n*X, d1, d2, d3

    local = [local_minimum(tri, i) for i in range(2)]
    rows = []
    for f, T, A, B, tx, T2, A2, B2, ty, n, ny, nr, nq, nx, d1, d2, d3 in coeffs(tri, model):
        assert min(T, T2) >= 0
        # Maksimum wkładu strony b po wszystkich przedziałach.
        largest = 0
        for hi, V in bins:
            c, d, e, den = integer([A2+gamma*nq, B2-ty*max(0, H-hi), -n*z])
            largest = max(largest, max(F(c*h+d*t+e*b, v*den) for h, t, b, v in V))
        budget = f-largest+gamma*((d1 if mode else d3)-gamma*nx)
        rows.append((A+(gamma*d2 if mode else 0), B-gamma*nr, -n*z, budget, n, ny, nr, nq, tx, nx))

    for hi, V in bins:
        for a in map(F, ['0', '.05', '.1', '.2', '.3', '.4']):
            if a and any((z-1-a-o*y)*max(0, 1/hi-2) < 1+a-p*x or z-1-a-o*y < 0
                         for x, y in tri):
                break
            ok = True
            for A, B, D, budget, n, ny, nr, nq, tx, nx in rows:
                B -= tx*max(0, H-hi)
                change = a*((n*(z-1-a)-nq)/hi+nr)
                c, d, e, f, _ = integer([A, B-change, D+change, budget-2*a*(ny+gamma*nx)])
                if any(c*h+d*t+e*b > f*v for h, t, b, v in V):
                    ok = False
                    break
            if ok:
                break
        assert ok, (tri, params, hi)


def check(tri, tree):
    tag = next(tree)
    if tag == '.':
        assert all(x+y <= M0 for x, y in tri)
        return 1
    if tag != '-':
        verify(tri, PARAMS[tag])
        return 1

    def mid(a, b):
        return tuple((u+v)/2 for u, v in zip(a, b))

    p, q, r = tri
    u, v, h = mid(p, q), mid(q, r), mid(r, p)
    return sum(check(t, tree) for t in [(p, u, h), (q, v, u), (r, h, v), (u, v, h)])


# (z, górne s, dolne s, kod drzewa), a potem
# (wariant R, wariant nachylenia, 100p, 100o, 2 lambda, 10 gamma, wariant h_a).
ROWS = [
    ('2.5', '.31', '.287', 'abb--abcbccc--acaacccd'),
    ('2.82', '.325', '.31', 'aaaa--becefcc--bcbbcgcac'),
    ('2.93', '.335', '.325', 'aaaa--gecedcd--gcggcccac'),
    ('3.25', '.345', '.335', 'aaba-ffdf--eccccccbc'),
    ('3.48', '.35', '.345', 'aa-.eaaa-ffdf--ehcecgc--ecbebabc'),
    ('3.48', '.36', '.35', 'aaiaj--kklk-dcjd-bmcc-jcnn-i-bbmboi-dc--bbcbcccc'),
    ('3.85', '.365', '.36', 'aaiia-kp-bm-cbccqpi-cc-b-ccbcc-bcccc'),
    ('3.85', '.366', '.365', 'aaiia-kp-br-cbccqpi-cc-b-ccbcc-bcggc'),
    ('3.85', '.367', '.366', 'aaiia-sp-bi-tbutqpi-dc-b-tcgtc-gcvvc'),
    ('3.85', '.368', '.367', 'aaiia-sw-bi--ttutbuti-sdxpi-dc--bbvb-tc-bvvvtc--bvbbc-vvcvtd'),
    ('3.85', '.369', '.368', 'aaiia-s-dysd-bi--ttttzABi-syxpi-Cc--bb-vbbbb-tt-bvvvt-ctcc--bvbbt-vvvv-vvvv-cc-Dcccc'),
    ('3.85', '.37', '.369', 'aaiia-s-dysd-bi--tEtt-bFEvAEi-syxpi-Cc--bb-vbvvb--tt-vvvvtt-bvvv-tv-vvvvv-c-Fvtvuu--bvvvt-vvvv-vvvv-dd-DdDDd'),
    ('3.96', '.371', '.37', 'aaiia-sG-brBiGi-Gc-vtttH'),
    ('3.96', '.372', '.371', 'aaiia-sG-biBiGi-Gc-Ittt-ddtd'),
    ('3.96', '.373', '.372', 'aaiia-sG-JiBiGi-Kd--bvvv-vvvvt-vvvv-dttt'),
    ('3.96', '.374', '.373', 'aaiia-sG-JiBiGi-Kd--bvvv-vvvvt-vvvv-dttt'),
    ('4', '.376', '.374', 'aaiia-sG-iiBiGi-Kd--iL-vvvvL-vvvvt-vvvv-dtDt'),
    ('4', '.378', '.376', 'aaiia-sG-iiMiGi-KN--iL-vLvvL-vvBv-vtvv-Bv-vvvv-vvvv-ttDt'),
    ('4', '.38', '.378', 'aaAAa-sG-iiEiGA-KN--iL-OLLLL-yPBM-t-tvvvtt-BP-QBvQ-vvBv-ttGt'),
    ('4', '.381', '.38', 'aaAAa-RG-iiBiGA-GN--iL-vvvvL-tvLt-vtvv-Lv-vvvvE-ttGt'),
]
PARAMS = {
    'a': (0, 1, 160, 160, 1, 0, 0),
    'b': (0, 1, 130, 140, 1, 0, 0),
    'c': (0, 0, 130, 140, 1, 0, 0),
    'd': (0, 0, 120, 120, 1, 0, 0),
    'e': (1, 0, 130, 140, 1, 0, 0),
    'f': (1, 0, 120, 120, 1, 0, 0),
    'g': (0, 1, 120, 120, 1, 0, 0),
    'h': (1, 0, 130, 140, 0, 0, 0),
    'i': (0, 1, 160, 160, 1, 3, 1),
    'j': (1, 0, 120, 120, 1, 3, 0),
    'k': (1, 0, 160, 160, 1, 3, 0),
    'l': (1, 0, 150, 150, 1, 3, 1),
    'm': (0, 0, 140, 140, 0, 0, 0),
    'n': (0, 0, 130, 140, 0, 0, 0),
    'o': (0, 1, 130, 120, 1, 0, 0),
    'p': (0, 0, 130, 140, 1, 3, 0),
    'q': (0, 1, 130, 140, 0, 0, 0),
    'r': (0, 1, 140, 140, 0, 3, 0),
    's': (1, 0, 130, 140, 1, 3, 0),
    't': (0, 2, 120, 120, 1, 0, 0),
    'u': (0, 0, 130, 120, 1, 0, 0),
    'v': (0, 2, 130, 140, 1, 0, 0),
    'w': (0, 0, 120, 140, 2, 3, 0),
    'x': (0, 1, 130, 140, 0, 3, 0),
    'y': (0, 2, 120, 140, 2, 3, 0),
    'z': (0, 1, 150, 150, 1, 3, 1),
    'A': (0, 1, 130, 140, 1, 3, 1),
    'B': (0, 2, 150, 150, 1, 3, 1),
    'C': (0, 2, 110, 140, 2, 3, 0),
    'D': (0, 2, 110, 120, 1, 0, 0),
    'E': (0, 2, 130, 140, 2, 3, 1),
    'F': (0, 2, 130, 120, 1, 0, 0),
    'G': (0, 2, 130, 140, 1, 3, 0),
    'H': (0, 2, 130, 120, 1, 3, 0),
    'I': (0, 2, 140, 140, 1, 0, 0),
    'J': (0, 1, 140, 140, 1, 0, 0),
    'K': (0, 2, 120, 120, 1, 3, 0),
    'L': (0, 2, 160, 160, 1, 3, 1),
    'M': (0, 2, 150, 120, 1, 3, 1),
    'N': (0, 2, 110, 105, 1, 0, 0),
    'O': (0, 2, 170, 140, 1, 3, 1),
    'P': (0, 2, 110, 140, 2, 0, 0),
    'Q': (0, 2, 120, 140, 2, 0, 0),
    'R': (1, 0, 130, 140, 0, 3, 0),
}


if __name__ == "__main__":
    previous_s, previous_z = F('.287'), F('2.1')
    for Z, S, S0, code in ROWS:
        z, s, s0 = map(F, (Z, S, S0))
        assert z >= previous_z and s0 == previous_s and s0 < s < 1
        previous_z, previous_s = z, s
        H = s/(1-s)
        U = (1+H)/2
        assert U > F('.7')
        C = 4*s*s/(1-s*s)
        M = ((z+1)*s*s+1/(4*z))/(1-s*s)
        M0 = ((z+1)*s0*s0+1/(4*z))/(1-s0*s0)
        for kappa in [s0*s0/(1-s0*s0), C/4]:
            threshold = (2+(z+1)*kappa+(1+kappa)/(4*z))/3
            assert threshold < 1 and upper(kappa, threshold) < threshold
        W = 2*F(isqrt(int(2*M0*10**14)), 10**7)-2
        P, low = F(1), F(0)
        for _ in range(32):
            p = (P+low)/2
            if upper(C/4, p) <= p:
                P = p
            else:
                low = p
        assert upper(C/4, P) <= P and P >= M0
        bins = list(layers())
        tree = iter(code)
        count = sum(check(tri, tree) for tri in triangles())
        assert next(tree, None) is None
        print(f"OK: z={Z}, s={S0}..{S}, liczba trójkątów {count}")
