"""Przegląd narożników i stałych z README.md, wyłącznie na ułamkach."""
from fractions import Fraction as F
from itertools import product

q=F(1,7)
a=q/2
H=F(1,10)
U=F(11,20)
E=2*q*q
G=F('1.52')*q
D=1-2*a*a
assert (a+5*a*a)/D <= H
assert 2*(a+a*a)/((1-2*q)*D) <= G
assert G+H*U< F(1,3)
assert G < F('0.315')
assert G < 2*(1-H)/3-H

r=F(3,4)
v=F(1,2)-F(21,8)*q-4*q*q
B=F(1,2)-3*q/2
assert v>0
assert F('.775')/(1-E)-F('.775') < F('.05')
assert v+q*r>=F('.15')
assert v+q*r+B-F('.4')>=F('.035')
assert F('.035')>F('.55')/28
assert (F('.2')+3*q/4)**2<4*F('.1')*F('.3')
assert min(F('.47')/2,q*r+F('.47')*B)>= F('.2')

def pos(x):
    return max(0,x)
def pair(a,b):
    return a*pos(b-H)+b*pos(a-H)

grid=[0,H,3*H,U]
for c,d in product(grid,repeat=2):
    T=5*pair(c,d)
    if c<=3*H and d<=3*H:
        assert F('.8')*c+F('1.5')*d-F('.45') <= T
    if c>=3*H:
        assert d+pos(F('.8')*c+F('.5')*d-F('.45'))<=T

assert F(21,8)*q+6*q*q<=F(1,2)
assert 1/(1-H)+F(1,4) < F('1.37')
assert 1/(1-H)+F(1,2) < F('1.62')
for n in (2,3):
    for x in product((0,H,1),repeat=n):
        assert sum(x)-sum((x[i]*x[j]-min(H,x[i])*min(H,x[j]))/(1-H)
                          for i in range(n) for j in range(i)) <= 1

assert 2*q*F('.775')<=F('.3')
assert F('1.5')-F('.625')*U-F('.375')*F('1.52')>=F('.586')
assert F('.096')>=F('.57')*q
assert F('.335')*q<=F('.05')
assert 1-2*G>=F('.565')
assert 1-F('.57')-(F('.57')/F('.565')-B)*U>0
assert F('.8125')*F('.55')<=F('.45')
assert F('.8125')*F('1.62')<=F('2.5')
for a,b,c in product((0,H,F('.5')),repeat=3):
    R=pair(a,b)+pair(b,c)+pair(a,c)
    assert a+b+c-F('2.5')*R<=F('.5')
assert F('.575')+F('1.37')*G<F('.88')
print('OK')
