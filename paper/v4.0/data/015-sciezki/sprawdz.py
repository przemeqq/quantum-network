"""Kontrola stałych i przypadków brzegowych z dowodu 015."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

H = F(1, 8)


def bound(u, v, lam):
    a, b = min(u, H/2), min(v, H/2)
    return u+v+a+b-2*lam*(u*v-a*b)/H


for upper, lam, goal in [(F(1, 2), F(4, 9), F(9, 16)),
                         (F(".204"), F(8, 9), F(533, 2000))]:
    corners = [F(0), H/2, upper]
    assert max(bound(u, v, lam) for u, v in product(corners, repeat=2)) == goal

# Po podzieleniu przez k wyrażenia są afiniczne względem 1/k.
for k_inv in (0, 1):
    r = F(".8")
    a = r*(2+k_inv)
    assert 2*r*(1-k_inv+a)/9 <= 1-H
    assert 2*r*(9-2-k_inv-a-(1-k_inv+a)/7)/9 >= F(9, 16)

assert 9*(1-F(8, 81))-6 > 2
assert (9*(1-2*H)-6)*F(8, 3) >= 2
assert F("1.5")*(9-F("2.5"))-2-F("2.25")/7 >= F(81, 16)
assert F("3.51")-F("6.89")*4/77-F("3.15") == F(4, 1925)
assert F("3.51")+(F(63, 8)-F("6.89"))*5/3-F(9, 8) >= F("3.15")
assert F("2.75")*(1+F(5, 3))-F(".25")-F("2.25")*5/3 == F(10, 3)
assert 8*(2*F(".204")-H)-9*2*H == F(7, 500)
for u, gain in [(F(".33"), 0), (F(".38"), 1), (F(".5"), F("1.3"))]:
    for r, bonus, base in [(F("1.3"), 0, F("3.15")), (F(".5"), 2, F(10, 3))]:
        # W (12) oprócz r mamy zwrot 2 razy poprawka z wcześniejszego B_J.
        assert (9-r-bonus)*(u+H/2) < base+min(gain, r)
print("015: sprawdzono (4), oba końce 1/k i stałe (9)–(12).")
