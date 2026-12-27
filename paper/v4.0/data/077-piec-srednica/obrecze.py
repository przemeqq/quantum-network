from fractions import Fraction as Q
from itertools import product

def coefficients(values):
    # Newton interpolation at 0,1,...,n, returning monomial coefficients
    n=len(values)-1
    v=values[:]
    out=[]
    for j in range(n+1):
        out.append(v[0])
        v=[(v[i+1]-v[i])/Q(j+1) for i in range(len(v)-1)]
    a=[out[n]]
    for j in reversed(range(n)):
        a=[b-j*c for b,c in zip([out[j]]+a,a+[0])]
    return a
def certify(f,a,b,n=3):
    return min(coefficients([f((a+b*i)/(1+i))*(1+i)**n for i in range(n+1)]))
L=Q(7,2)
E=Q(1,9)
for k,vs,ss in [(1,Q(2,5),Q(131,100)),(2,Q(3,10),Q(19,20)),(3,Q(1,4),Q(5,6)),(0,Q(1,4),Q(3,5))]:
    r=Q(1,k) if k else Q(0)
    mu=Q(3,4) if k in (3,0) else Q(0)
    for v,s in product([0,vs],[0,ss]):
        for a,b,lo in [(Q(0),Q(1,4),True),(Q(1,4),Q(1,2),True),(Q(1,2),Q(3,5),False)]:
            def data(x):
                w=1-x if lo else x
                t=L-s+(x if k==1 else 0)
                c=L-s-t+2*x*r*(1-mu*w)+mu*((2-s+v)*x-s*(1-w))
                d=L-s+1+v
                return (2*x*(c-d*E)+t*w*E, (1+w)*(c+t/2)-d*(x+E))
            for j in range(2):
                score=certify(lambda x:data(x)[j],a,b)
                assert score>=0, (k,v,s,a,b,j,score)
for l in (Q(7,2),Q(5)):
    assert l*l+l+9<=Q(35,2)*(l-2)
    assert 4*l*Q(3,5)*Q(3,4)*Q(9,25)<=(l+L)/2-Q(5,6)
for s in (Q(3,5),Q(131,100)):
    assert (s-Q(31,10)**2/14-Q(3,5)*Q(31,105)+s*Q(31,105))*Q(1,8)<=Q(3,14)*Q(12,17)*(s-Q(3,5))
assert (1+Q(29,70))*Q(1,8)*Q(11,8)<Q(2,7)
print('OK')
