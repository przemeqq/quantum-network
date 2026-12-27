"""Dowód nierówności liczbowych w 018 na ułamkach. Python 3.10+."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

ZERO, ONE = F(0), F(1)
tau, b = F(79, 50), F(11, 10)
minima = {}


def positive(name, value):
    assert value > 0, (name, value)
    minima[name] = min(minima.get(name, value), value)


def ceiling_h(L):
    """Górna granica h dla każdego L' <= L w sprawdzanym przedziale."""
    square = (F(1, 12) - F(3, 2)/L/(L+1))/2

    def enough(H):
        s = H/(1+H)
        if square <= F(1, 36):
            return 10*s >= 1 and (10*s-1)**2 >= 1-30/L/(L+1)
        return s*s >= square

    a, c = 0, 25000
    while a+1 < c:
        m = (a+c)//2
        if enough(F(m, 100000)):
            c = m
        else:
            a = m
    H = F(c, 100000)
    assert enough(H)
    return H


def check(L, upper, y, z, r, f, exterior):
    """y = 1/k. L i upper są krańcami, r górną granicą przenosiny."""
    H = ceiling_h(upper)
    a, u = (1+z)/2, (1+H)/2
    assert 5 <= L <= upper <= 8 and 0 <= y <= 1 and 0 <= z <= 1
    assert L-1-2*a*y >= 0 and 2*tau*u <= 2
    assert 2*a*y <= 1 or y == 1

    def corner(x, v, lam):
        x1, v1 = min(x, H/2), min(v, H/2)
        return max(ZERO, x+v+x1+v1-2*lam*(x*v-x1*v1)/H)

    def edge(x, v):
        return corner(x, v, 1-2/L)

    grid = (ZERO, H/2, F(1, 2))
    P = max(edge(x, v) for x, v in product(grid, repeat=2))
    T = max(edge(x, v)+edge(v, w)+edge(w, x) for x, v, w in product(grid, repeat=3))
    assert T >= 6*H and T >= 2*P+edge(F(1, 2), F(1, 2))
    assert P == edge(0, F(1, 2)) or P == edge(H/2, F(1, 2))
    if L < F(28, 5):
        eta = F(9, 2)*(H/(1+H))**2
        rho = min(1-eta, 1-H/(1-F(5, 2)*H))
        theta = eta/(1-eta)
    else:
        rho, theta = 1-H, H/(1-H)
    for p in (ZERO, u):
        total = tau*(2*(1-y)*P+y*T)
        local = tau*y*(p+u)
        d = 1-y+(total+local)/2
        A = L-2-z*y-(total+local)/2-theta*d
        B = y+(total-local)/2
        assert total <= L and A >= 0 and B >= 0
        positive("wewnętrzne, strata", L*rho-2*tau*u*d)
        positive("wewnętrzne, pomoc", tau*(A+p*B)-L/2)

    cap = max(0, (1-z)*(r+b)-2*(2*a-a*a)*y)
    S = L*(1-2*H)-2*a*(1+a*y)-(1-z)*(2+r)-cap
    positive("końce", S)
    if not exterior:
        return
    assert 0 <= r <= F(1, 2) and 0 < f <= b and L >= 2+2*r+b
    lam = 1-(1+2*r)/L
    threshold = min(F(1, 2), H/2+H/lam)
    U = max(corner(x, v, lam) for x, v in product((ZERO, H/2, threshold), repeat=2))
    assert max(U, u) <= f <= b and b*(2*r+b) <= L*(1-H)
    # Cały zakres przenosiny: lewa strona maleje z r, w dwóch
    # miejscach odzyskujemy +r. Dla przedziałów zbiorczych z r>0
    # używamy zera jako dolnej granicy r.
    r_min = r if L == upper else ZERO
    A0 = b*(L-1-2*r-b)-b*(2*r+b)*H/(1-H)
    A1 = f*(L-1-2*r-f)+S+r_min
    positive("bez kolizji, małe", A0-L*U)
    positive("bez kolizji, duże", A0-(L-b)*u)
    positive("kolizja, małe", A1-L*U)
    positive("kolizja, duże", A1-(L-f-r_min)*u)
    positive("kolizja, koszt", S+1-z+r_min-f*(2*r+f))


def parameters(k, j):
    if j == 0 or k >= 4:
        z = ONE
    elif k == 1:
        z = (F(1, 2), F(1, 3), F(1, 5), ZERO)[min(j, 4)-1]
    else:
        z = F(3, 4) if j == 1 else F(7, 20)
    return z, F(7, 10) if j <= 2 else F(4, 5)


def verify():
    # Dla k=1,2,3 przedział j>=300 sprawdzamy jednocześnie.
    count = 0
    for k in (1, 2, 3):
        for j in range(301):
            z, f = parameters(k, j)
            r = (1-z)/j if j else ZERO
            upper = 5+F(6, 2*k+j)
            check(upper if j < 300 else F(5), upper, F(1, k), z, r, f, j > 0)
            count += 1
    # Przy k>=4 parametry nie zależą od j, wystarcza f=0,8
    # również gdy j=1,2. y=1/k, a wszystkie testy są afiniczne w y.
    for q in range(500, 575):
        for y in (ZERO, F(1, 4)):
            check(F(q, 100), F(q+1, 100), y, ONE, ZERO, F(4, 5), True)
            count += 1
    print("018:", count, "zestawów granic, najmniejszy zapas", min(minima.values()))
    for name, value in minima.items():
        print(f"  {name}: {float(value):.7f}")


if __name__ == "__main__":
    verify()
