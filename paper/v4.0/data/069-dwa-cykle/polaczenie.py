"""Dokładne sprawdzenie (8) i rachunków w dowodzie dla trzech krawędzi."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def porownania():
    minima = [Q(10), Q(10)]
    liczba = 0
    for i, j in product(range(20), repeat=2):
        x0, x1 = Q(20+i, 60), Q(21+i, 60)
        l0, l1 = Q(j, 25), Q(j+1, 25)
        t = min(l1/(2*x0), (2*x1+l1/2)/3)
        pod = max(Q(0), Q(1, 5)+l0-l0*l0/4-6*t/5)
        pierwiastek = Q(isqrt((10**6*pod)//1), 1000)
        assert pierwiastek**2 <= pod < (pierwiastek+Q(1, 1000))**2
        a0, a1 = 1-x1, 1+l1/2-pierwiastek
        if a1 < a0:
            continue
        liczba += 1
        for a in (a0, a1):
            prawa = (1-l0/2)*(a+x1-1)
            for k, czynnik in enumerate((a/2-Q(1, 20)+l0/16, x0)):
                zapas = (2-a)*czynnik-prawa
                assert zapas > 0, (i, j, a, k, zapas)
                minima[k] = min(minima[k], zapas)
    print(f"OK, (8) w {liczba} niepustych przedziałach z 400 pól."
          f" Najmniejsze zapasy {minima[0]} i {minima[1]}.")


def rachunek():
    def B(t):
        return Q(-11, 9)+22*t/9+16*t*t/27

    def wielomian(t):
        return (85*t/27-Q(4, 3))**2-6*B(t)/25

    assert B(Q(4, 9)) < 0
    c = wielomian(Q(0))
    b = (wielomian(Q(1))-wielomian(Q(-1)))/2
    a = wielomian(Q(1))-b-c
    assert a > 0 and b*b-4*a*c == Q(-350056, 1366875)
    assert 3328**2-4*49232*61 == -937024
    for p in (Q(0), Q(1), Q(2)):
        t = (60-30*p)/121
        assert (1-t)*(1-2*t)-p*(t-2*(1-2*t+p)) == (49232*p*p-3328*p+61)/14641
    for a, b, p, q, delta, t in product((Q(0), Q(1, 3), Q(1)), repeat=6):
        A, M = a+b, p+q
        L = A-M
        h, e = 2*delta-L, 2*t-L
        assert ((2-A)**2+M**2)/2-2*(1-delta)*(1-t) == (
            (1-t)*h+(1-L/2)*e-(2-A)*M)
        assert -A*M+(a-b)**2+a*(p-a+delta)+b*(q-b+delta) == (
            delta*A-2*a*b-b*p-a*q)
    print("OK, oba wyróżniki i tożsamości w dowodzie.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O.")
    rachunek()
    porownania()
