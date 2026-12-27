"""Dokładne sprawdzenie ograniczenia U na całkowitych profilach małych rodzin."""

from fractions import Fraction as F
from itertools import product


def u(p, q, r):
    assert p >= q >= r >= 0
    if not r:
        return F(p + q)
    return p + q + F(max(0, r*r - (p-r)*(q-r))**2, 4*p*q*r)


def test():
    ile = 0
    for n, t in product((5, 7, 9, 11), range(1, 9)):
        w, x = n*t, (n-2)*t
        for b in range(t + 1):
            R = t - b
            for c in range(R + 1):
                h2 = min(2*c, R)
                P, Q = x + b - h2, R + h2
                granica = w - t + F((t-b-c)**2, 4*(x+b+c))
                assert u(P, Q, R) <= granica
                # Wystarczy suma W−b. Brakującą wagę można dodać do p.
                for r in range(R, (w-b)//3 + 1):
                    for q in range(max(r, 2*R + 2*c - r), (w-b-r)//2 + 1):
                        p = w - b - q - r
                        assert p <= P and u(p, q, r) <= u(P, Q, R)
                        ile += 1
        for beta in range(t//(3 if n == 5 else 2) + 1):
            assert u(x+beta, t-beta, t-beta) == w - t + F((t-beta)**2, 4*(x+beta))
    print(f"Sprawdzono {ile} profili liczbowych i wartości konstrukcji.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Sprawdzian wymaga uruchomienia bez opcji -O.")
    test()
