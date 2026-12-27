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
E=Q(1,9)
checked=0
for short in (True,False):
    if short:
        mu=Q(13,20)
        a=Q(5,4)
        t0=Q(5,8)
        cases=((Q(1,2),Q(0),Q(0)),(Q(1,2),Q(1,4),Q(0)),(Q(1,2),Q(0),Q(1,4)))
    else:
        mu=Q(17,20)
        a=Q(3,2)
        t0=Q(1,2)
        cases=((Q(0),Q(0),Q(0)),(Q(1,3),Q(0),Q(0)),(Q(1,3),Q(1,6),Q(0)),(Q(1,3),Q(0),Q(1,6)))
    for L,(K,O,r) in product((Q(7,2),Q(5)),cases):
        for v in (Q(0),Q(1,5)+O/3):
            for u in (Q(0),Q(1,2)+v/2+5*O/4):
                def T(x):
                    if short:
                        return (L+Q(7,2))/2-u-a*r+mu*x
                    return (L+Q(7,2))/2-Q(3,5)-Q(57,100)*O-a*r
                D=L-u+1+v
                assert T(0)>0 and T(Q(3,5))<2*L
                assert 2*Q(3,5)*(K+mu*(2-u+v-K/2))<=T(0)
                assert 4*L*Q(3,5)*mu*Q(9,49)<=T(0)
                assert 4*L*Q(3,5)*t0*mu*Q(11,25)<=T(0)
                nodes=[Q(0),Q(1,5),Q(7,20),Q(1,2),Q(3,5)]
                for low,high in zip(nodes,nodes[1:]):
                    ws=[(lambda x:1-x) if high<=Q(1,2) else (lambda x:x),
                        (lambda x:Q(1)) if high<=Q(1,5) else (lambda x:Q(6,5)-x)]
                    for w in ws:
                        def c(x):
                            return L-u-a*r+2*x*K+mu*((2-u+v)*x-(1-w(x))*u-2*w(x)*x*K+O)-T(x)
                        for z,b,t in ((Q(0),Q(0),Q(1)),(E,Q(0),Q(1)),(2*E,E,Q(1)),(2*E,E,t0)):
                            score=certify(lambda x:2*t*x*(c(x)-D*z)+T(x)*(w(x)*z+b-(1-t)**2*x),low,high)
                            assert score>=0,(L,K,O,r,v,u,low,high,z,b,t,score)
                            checked+=1
                    w=ws[0]
                    score=certify(lambda x: (c(x)+(1-t0/2)*T(x))*(w(x)+Q(1,2))-D*x,low,high)
                    assert score>=0,(L,K,O,r,v,u,low,high,score)
                    checked+=1
assert Q(8,5)-E-Q(9,7)>=Q(1,5)
assert (Q(17,12)+Q(29,70)*Q(57,100))/8 <= Q(3,14)
assert Q(29,70)*Q(3,2)/8 <= Q(1,10)
a=Q(5,4)
for z in [0,Q(53,100),Q(73,100),Q(8,9),1]:
    theta=min(1,max(0,5*(z-Q(53,100))))
    H=Q(1,5)-Q(4,45)*theta
    b=2*a*(z-(1+a/2)*Q(2,7))-min(1,z+Q(1,9))+2*(1-H-z)
    assert b>=Q(3,50)
for O,r in [(0,0),(Q(1,4),0),(0,Q(1,4))]:
    u=Q(3,5)+Q(17,12)*O
    t=Q(7,2)-Q(27,40)*u-a*r
    p=Q(14,5)
    assert (u-(2*t*p-p*p)/14)/8<=Q(3,14)*O+Q(3,100)*r
L=Q(7,2)
for x,y in product((0,Q(1,5),Q(3,5)),repeat=2):
    R=x*max(0,y-Q(1,5))+y*max(0,x-Q(1,5))
    assert (x+y-2*(L-Q(1,4))**2/(9*L))/8<=(1-1/L)*R
print("OK", checked)
