"""Sprawdzian oszacowań dla ścieżki długości 1 w H47."""
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise SystemExit("Uruchom bez opcji -O.")


def sprawdz(L):
    # L jest lewym końcem przedziału. Na ostatnim przedziale L >= 10.
    q = F(6, 25) + F(3, 50) * (L - 7)
    if L < 10:
        U = L + F(1, 100)
        rad = 1 - 56 / (U * (U + 1))
        m = 100000
        s = (1 + F(1 + isqrt(int(rad * m**2)), m)) / 14
        assert (14*s - 1)**2 >= rad and 14*s >= 1
        if L >= 9:
            assert s >= F(1, 9)
    else:
        s = F(1, 7)
    H = s/(1-s)
    u, v = (1+H)/2, (1+H)**2/2
    assert H < q < u and H <= F(1, 6)
    if L < 10:
        M = ((U+1)*s*s + 1/(4*L))/(1-s*s)
        W = min(u, (M+(1+u)*H)/(1-H))
    else:
        W = u

    r, R, a, b = F(9, 5), F(23, 10), F(8, 5), F(6, 5)
    assert 2 + 2*r <= L + 1 and max(2*r+b, r+R, a) <= L
    assert max(r*(r+b), R*r) <= L
    assert L*(1-H) >= max(a*(a+2*r*W), b*(b+2*r+q), 1+2*r+u)
    E = 4*s*s
    for z, eta in [(0,H),(F(1,2),H),(0,E),(1,E)]:
        def V(m):
            return L*(1-eta-min(eta,E/(1-H))+(m-2)*z)-m*(1+m)

        assert V(r) >= r*H
        assert V(r) + r*(z-max(v, 2*q)) >= 0
        assert V(R) + R*(1-H) >= (L-R)*u*z
        assert V(R) + R*(1-q) >= L*q*z

    assert (L-1-2*r)*(u-H) >= L*H
    assert a*(L-1-(a+2*r*W)/(1-H)) >= L*u
    assert b*(L-(b+2*r+q)/(1-H)) >= L*q
    assert L-(1+2*r+u)/(1-H) >= (L-1-2*r)*u
    assert (L-1-2*r*W)*(q-H) >= L*H
    assert (L-1-r*W)*q >= R*W and (L-1)*q >= 2*r*W


if __name__ == "__main__":
    for j in range(700, 1001):
        try:
            sprawdz(F(j,100))
        except AssertionError:
            print("Błąd na przedziale od", F(j,100))
            raise
    print("H47: sprawdzono 301 przedziałów dla L od 7 do nieskończoności.")
