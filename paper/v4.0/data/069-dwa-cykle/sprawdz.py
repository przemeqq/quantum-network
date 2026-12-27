"""Sprawdzenie rachunku z 069 na liczbach całkowitych w skali D."""

from itertools import combinations, product
from random import Random


def kroki():
    liczba = 0
    for n in (3, 5, 7, 9):
        for w in product((-1, 0, 1), repeat=n):
            n1, n2 = (sum(w[i]*w[i-r] < 0 for i in range(n)) for r in (1, 2))
            assert n1-n2 <= n-3
            liczba += 1
    for n in (3, 5, 7):
        for q in product(range(5), repeat=n):
            p1, p2 = (sum(max(0, q[i]+q[i-r]-4) for i in range(n))
                      for r in (1, 2))
            assert p2-p1 <= 4*((n-3)//2)
    print(f"OK, {liczba} układów znaków oraz siatka co 1/4 w (2).")


def prostokat(a, b, d, D):
    m, n = len(a), len(b)
    k, l = m//2, n//2
    X = sum(d[a[i]][a[i-1]] for i in range(m))
    tau = [D-d[b[u]][b[u-1]] for u in range(n)]
    Y = n*D-sum(tau)
    eta = [D-d[a[i-1]][a[(i+1) % m]] for i in range(m)]
    B, x, y = m*D-sum(eta), m*D-X, sum(tau)
    c = [[D-d[i][u] for u in b] for i in a]
    C = sum(map(sum, c))
    F = m*n*D-C-l*X-k*Y+(2*k*l-k-l)*D
    assert F == (2*k*l+1)*D+l*x+k*y-C
    Q = sum(c[i][u]*c[i-1][u-1]+c[i][u-1]*c[i-1][u]
            for i in range(m) for u in range(n))
    P = 2*m*n*D**2-4*C*D+Q-X*Y
    assert P >= 0
    suma = 0
    for i, h in enumerate(eta):
        lam = [D+h-c[i-1][u]-c[(i+1) % m][u] for u in range(n)]
        assert min(lam) >= 0
        L2 = sum(c[i][u]*(2*h-lam[u-1]-lam[(u+1) % n]) for u in range(n))
        assert L2 <= 2*D*((l-1)*h+sum(min(h, t) for t in tau))
        suma += L2
    assert 2*Q == 2*C*D+suma
    assert 6*F*D == 2*(P+2*(k-1)*(l-1)*D**2+((l-1)*x+(k-1)*y)*D+x*y)-suma
    rhs = ((l-1)*(B+x-3*D)+(k-1)*y)*D+x*y
    assert 3*F*D >= rhs-D*sum(min(h, t) for h in eta for t in tau)
    if k <= 2 and y == 0:
        assert B+x >= 3*D and F >= 0


def pary():
    rng = Random(69)
    liczba = 0
    # Wszystkie trójki o średnicy 4, następnie odległości w drzewie.
    for p in range(5):
        for q in range(4-p, 5):
            d = [[0, 4, p], [4, 0, q], [p, q, 0]]
            for k, l in product(range(1, 6), repeat=2):
                a = [0, 1]*k+[2]
                b = [0, 1]*l+[2]
                prostokat(a, b, d, 4)
                liczba += 1
    for w in ([0, 2, 2, 2, 2], [0, 1, 3, 5, 7]):
        d = [[0 if i == j else s+t for i, s in enumerate(w)]
             for j, t in enumerate(w)]
        D = max(map(max, d))
        for k, l in product(range(1, 7), repeat=2):
            for _ in range(15):
                a = rng.choices(range(len(w)), k=2*k+1)
                b = rng.choices(range(len(w)), k=2*l+1)
                prostokat(a, b, d, D)
                liczba += 1
            if w[1] == w[-1]:
                b = [1, 2]*l+[3]
                prostokat(a, b, d, D)
                liczba += 1
    print(f"OK, {liczba} par cykli. Sprawdzono (1), (3) i sumę prostokątów.")


def dlugie_boki(D, rozszerzenie):
    # Wszystkie 5-punktowe tablice spełniające wybrane warunki.
    liczba = dodatnie = 0
    for eta in product(range(D+1), repeat=3):
        x = sum(eta)
        for tau in range(D+1):
            d = D-tau
            if rozszerzenie and 3*max(x, tau) > D:
                continue
            if not rozszerzenie and (x+3*tau > D or 2*(D-max(eta))*d < D**2+x**2):
                continue
            profile = [a for a in product(range(D+1), repeat=3)
                       if all(abs(a[j]-a[k]) <= D-eta[i] <= a[j]+a[k]
                              for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)))]
            for f, g in product(profile, repeat=2):
                if any(abs(a-b) > d or a+b < d for a, b in zip(f, g)):
                    continue
                if any(f[i]*g[j]+f[j]*g[i] < (D-eta[3-i-j])*d
                       for i, j in combinations(range(3), 2)):
                    continue
                # W dowodzie wystarczą te trzy kierunki Ptolemeusza.
                w = [D-sum(f)+a for a in f]
                v = [D-sum(g)+b for b in g]
                plus = [max(0, a+b) for a, b in zip(w, v)]
                if rozszerzenie and sum(r > 0 for r in plus) >= 2:
                    assert D*sum(plus) <= 2*x*tau
                elif not rozszerzenie:
                    assert sum(r > 0 for r in plus) <= 1
                strata = sum((D-g[i])*max(0, -w[i]-eta[i])
                             + (D-f[i])*max(0, -v[i]-eta[i]) for i in range(3))
                assert D*sum(plus)-strata <= 2*x*tau
                liczba += 1
                dodatnie += any(plus)
    assert dodatnie > 0
    zakres = "w (6)" if rozszerzenie else "w §4"
    print(f"OK, {liczba} prostokątów {zakres}, w tym {dodatnie} z dodatnim wyrazem.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O.")
    kroki()
    pary()
    dlugie_boki(4, False)
    dlugie_boki(6, True)
