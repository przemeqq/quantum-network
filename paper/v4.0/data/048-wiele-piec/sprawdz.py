"""Dokładne porównania dla H47 na pięciokątach. Tylko biblioteka standardowa."""

from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

T = 32
s, H, U, M, f = map(F, (".2205", ".284", ".642", ".293", ".166"))
N, C, q = F("8.44"), F("12.55"), F(6)
d = M / T

# §1. Wykluczenie s >= 1/4 oraz s >= 0.2205.
assert T * (F(1, 16) - F(1, 24)) > F(1, 3)
assert (6*s - 1)**2 * T > 48*s*s + 1 and 6*T*(6*s-1) > 48*s
assert s / (1-s) < H and (1+H)/2 == U
assert (4*s*s+F(1, 12))/(1-s*s) < M
assert F(3, 5) < 3*M and 3*d < f*f
assert M < F(1, 2)
a, b, c = F(94, 9), F(23, 72), F(17*(T-1), 108)
assert a/36 < b and a < 36*c and (12*c)**2 < 4*(a-36*c)*(-b-c)
assert H <= F(".313") and U <= F(".657") and M <= F(".351") and 3*d <= F(".073")

# §2. Poprawka przy sąsiedzie.
assert (1+H)/3 < F(1, 2)
slope = (1+U-H)*F(".4") - (1-3*H)
assert slope > 8*d
assert slope*U-H + max(0, 5*(1+U-H)-q*U)*d <= 0
for x, y in product((F(0), U), repeat=2):
    assert x+y-2*x*y <= U
    assert x+y-F(4, 3)*x*y <= 2*U-F(4, 3)*U*U

# §3. Wskazanie punktu a.
assert 1-H > 2*f and f*f+(M+2*d)**2/8 < F(".24")**2
for x in (F(".26"), F(".31")):
    k = 2*x-H
    assert 0 < k <= 1-2*x
    assert k*(F(".5")-x)-k*k/4 > f*f
assert 2*F(".31")-H >= 2*f
r = F(".14")
assert r <= min(3*(1-2*f-H)/8, (1-H)/4)
assert U+f+r <= 1-r/3 and (3/r+F(8, 3))/(3-r) <= N

# §4. Dwa zakresy h_d.
P = N+q/2
S = C-q*(2*U-F(4, 3)*U*U)
assert 0 < S < P and 3*P+q*U <= T+C
for a in (S, P):
    assert a+U*(q-2*(a-N)) <= C
theta, r = F(".29"), F(".27")
B = 1/r
assert r <= F(1, 2) and B <= P
alpha, beta = F(3, 5)*(2+theta)/(1+r), F(3, 5)*q/(1+r)
for v in (F(0), F(1, T)):
    edge = (1+theta)*P - alpha*((1-B*v)*(P-N)+(P-B)*(1-N*v)) + beta*(1+(P-2*B)*v)
    peak = (1+2*theta)*B*v-theta+(1+2*theta+2*(alpha*(N-B)+beta)*v)**2/(8*alpha)
    assert edge <= C and peak <= C*v

# §5. Wagi przy 1/L = 1/3, w jednostkach 1/10000.
weights = {
    'x0U': (0, 12240, 388, 0, 0, 13965, 0, 0, 0, 0, 0, 0, 2057, 2372, 3691, 9116, 254, 0, 0, 630),
    'xU0': (0, 19026, 789, 0, 0, 0, 425, 0, 0, 0, 8104, 0, 34, 0, 8086, 1462, 7908, 0, 0, 630),
    'xpp': (0, 17319, 0, 0, 0, 3530, 4605, 0, 0, 974, 0, 0, 3774, 0, 4346, 6191, 3179, 0, 0, 630),
    'xUp': (0, 17732, 0, 0, 0, 2447, 4784, 0, 0, 1852, 0, 0, 3184, 0, 4936, 5693, 3677, 0, 0, 630),
    'xpU': (0, 16914, 0, 0, 0, 7881, 1565, 0, 0, 111, 0, 0, 4355, 0, 3765, 6681, 2689, 0, 0, 630),
    'xUU': (0, 11327, 5116, 0, 0, 0, 7642, 0, 0, 0, 888, 0, 3948, 0, 4172, 6166, 3204, 0, 0, 630),
    'y0U': (0, 0, 0, 0, 0, 3616, 3733, 0, 0, 18153, 0, 0, 2349, 6813, 0, 4494, 4668, 0, 838, 0),
    'ypp': (0, 0, 88, 0, 0, 47, 6754, 0, 0, 18153, 0, 0, 65, 9097, 0, 6778, 2384, 0, 0, 838),
    'ypU': (0, 0, 0, 0, 0, 0, 6455, 0, 0, 16992, 1440, 0, 463, 8699, 0, 6100, 3062, 0, 163, 675),
    'yUU': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 21755, 885, 1191, 7970, 0, 1164, 7997, 0, 424, 414),
    'b0U': (0, 0, 0, 13770, 0, 18867, 948, 0, 2485, 0, 0, 3777, 0, 0, 0, 0, 0, 0, 6890, 8120, 0, 0),
    'bpp': (0, 0, 16340, 980, 0, 0, 16340, 980, 2485, 0, 0, 4597, 0, 0, 0, 0, 0, 0, 8120, 8120, 0, 0),
    'bpU': (0, 0, 10257, 6656, 0, 2663, 15069, 0, 2485, 0, 0, 4597, 0, 0, 0, 0, 0, 0, 8120, 8120, 0, 0),
    'bUU': (0, 0, 3195, 13248, 0, 0, 3195, 13248, 2485, 0, 0, 4597, 0, 0, 0, 0, 0, 0, 8120, 8120, 0, 0),
}


class Form(tuple):
    """Forma liniowa w dziewięciu zmiennych nieujemnych."""

    def __add__(self, other):
        return Form(a+b for a, b in zip(self, other, strict=True))

    def __sub__(self, other):
        return self + (-1)*other

    def __rmul__(self, factor):
        return Form(factor*a for a in self)


j, hj, k, hk, y, hy, bj, bk, rho = [Form(F(i == n) for i in range(9)) for n in range(9)]
cases = {
    "x": (F(".75"), F(".25"), F(".75"), hj),
    "y": (F(".5"), F(".5"), F(".5"), hy),
    "b": (F(".75"), F(".75"), F(".75"), hj+hk-rho),
}
nodes = {"0": F(0), "p": H/(1-H), "U": U}
assert 0 < nodes["p"] < U
assert set(weights) == {m+xy for m in cases for xy in ("0U", "pp", "pU", "UU")} | {"xU0", "xUp"}
for label, raw in weights.items():
    mode, cx, cy = label
    u, v, w, fee = cases[mode]
    assert u+v <= 3 and w <= 2
    forms = []
    for length, h in ((j, hj), (k, hk), (y, hy)):
        forms.append((h-length, 0))
        for r in (F(".22"), F(".4"), F(".5")):
            forms.append((h-((1+r)/3)*length, 1/r))
    for length, h, b in ((j, hj, bj), (k, hk, bk)):
        forms.extend([((1-H)*length-h-b, 0), ((1-H)*y-hy-b, 0), (length-h-U*hy-b, 0)])
    if mode == "b":
        for length, h, b in ((j, hj, bj), (k, hk, bk)):
            forms.append((length-h+F(1, 3)*y-F(2, 3)*hy-b, 0))
    forms.extend([(rho-2*j, 0), (rho-2*k, 0)])
    certificate = 0*j
    cost = F(0)
    for weight, (term, price) in zip(raw, forms, strict=True):
        assert weight >= 0
        certificate += F(weight, 10000)*term
        cost += F(weight, 10000)*price
    assert cost <= C
    X, Y = nodes[cx], nodes[cy]
    bound = (w-w*(u+v)/3)*hy + (w*(u+v-1-w)/3)*y - (u*v/3)*rho
    for r, x, other, length, h, b in ((u, X, Y, j, hj, bj), (v, Y, X, k, hk, bk)):
        gain = max(x, (x-H)/H)
        assert 3-r >= (2-w)*other >= 0
        penalty = (1-r/3)*x - (2-w)*other*gain/3
        bound += (r-r*(1+w)/3-penalty)*h
        bound += (r*(w-r)/3)*length + (1-r*w/3)*b
    assert min(certificate-fee+bound) >= 0, label

# 1/L = 0. Dodatnie części współczynników wystarczy ograniczyć na rogach.
for x, y in product((F(0), U), repeat=2):
    a, b = x*(1-y), y*(1-x)
    assert F(".25")+a+max(0, b-F(".25")) <= F(".9")
    assert max(0, a-F(".5"))+max(0, b-F(".5")) <= F(".15")
assert F(".9")*U <= F(".75") and F(".9")*4 <= C
assert (2-F(".15"))*(1-2*H) >= F(".5")+F(".15")*U
assert 8+F(".15")*4 <= C and F(32, 3) <= C

# §6. Jeden albo dwa cykle blokujące.
assert 2*C+q*U <= T-3
assert C+N+2*q*U <= T-2
assert C+F(20, 3)+2*q*U <= T-2
print(f"OK. H47 dla m >= {T}. Sprawdzono stałe i {len(weights)} sum ważonych.")
