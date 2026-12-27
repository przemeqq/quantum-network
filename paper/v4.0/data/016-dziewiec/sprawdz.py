"""Kontrola stałych z 016 na dokładnych ułamkach."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

H = F(1, 6)
u = F(7, 12)
tau = F(79, 50)
for lam, mix in [(F(2, 3), F(17, 36)), (F(5, 7), F(19, 42))]:
    corners = [F(0), H/2, F(1, 2)]
    matrix = [[0, H, u], [H, 2*H, mix], [u, mix, 0]]
    for i, j in product(range(3), repeat=2):
        x, y = corners[i], corners[j]
        a, b = min(x, H/2), min(y, H/2)
        assert max(0, x+y+a+b-2*lam*(x*y-a*b)/H) == matrix[i][j]
assert max(sum((matrix[i][j], matrix[j][k], matrix[k][i]))
           for i, j, k in product(range(3), repeat=3)) == F(26, 21)

table = [["3.69", "2.33", "2.29"], ["3.69", "3.18", "2.29"],
         ["2.27", ".09", "3.18"], ["1.72", ".19", "2.33"]]
for row, (z, p) in zip(table, product((0, 1), (F(0), u))):
    a = tau*(2*(1-z)*u+z*F(26, 21))
    b = tau*z*(p+u)
    d = 1-z+(a+b)/2
    A = 5-z-(a+b)/2-d/5
    B = z+(a-b)/2
    values = [A, tau*(A+p*B)-F(7, 2), F(35, 6)-2*tau*u*d]
    assert all(v > F(x) for v, x in zip(values, row))
    assert a <= 7 and b <= 2

b = F("1.12")
for r in (F(0), F(2)):
    L = 7+4*r
    assert 2*(r+b) <= L and (L-1-2*r)/L >= F(2, 3)
    assert b*(2*r+b) <= 5*L/6
    assert b*(L-1-F(6, 5)*(2*r+b))-L*u >= F(609, 12500)
    assert (8+5*r)/3 > max(2, b*(2*r+b))
print("016: sprawdzono 18 narożników, 4 wiersze i oba końce przedziału r.")
