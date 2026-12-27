"""Kontrola stałych i wyboru wag z 024."""
from fractions import Fraction as F

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

L, s = F(37, 11), F(".238")
H, U, G = F(".313"), F(".657"), F(".073")
assert max(s-3*s*s, F(1, 16)) < 1 / (L*(L+1))
assert s/(1-s) < H and (1+H)/2 < U
M = F(".351")
assert ((L+1)*s*s+F(1, 12))/(1-s*s) < M
assert F(37, 180)*M < G
assert 2*U*(1-U) < F(1, 2)
assert G/(1-H) < F(".107") and G/(1-U) < F(".213")
assert (G+H*H/2)/2 < F(1, 16) and F(1, 4)+H/2 < F(".407")
assert M+2*G < F(1, 2) and (1-U)/2 > G
assert 2-3*U-H*G/(1-G) > 0 and 2-H/(1-G) > 0
assert 2-2*F(".407")-U-2*F(".107") > 0 and 1-H > 0

# Test pomocniczy. Dowód w (8) obejmuje także wartości między punktami.
liczba = 0
for a in [F(2), F(21, 10), F(3), F(10)]:
    for i in range(65):
        for j in range(65-i):
            X, Y = F(i, 64), F(j, 64)
            S = X+Y
            b = 1/max(S, 1/a)
            for w in X, Y:
                f = 2-a+(a-b)*w-b*w*w
                assert f <= (0 if S <= F(1, 2) else (a-b)*min(X, Y))
                liczba += 1
print("024 OK · stałe i", liczba, "sprawdzeń funkcji F")
