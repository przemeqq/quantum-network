"""Kontrola warunków wystarczających dla siedmiokątów. Tylko arytmetyka dokładna."""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

D = 10**6
def down(x):
    return int(x * D // 1)

def up(x):
    return -down(-x)

def root(x):
    return F(isqrt(down(x*D))+1,D)

def pos(x):
    return max(0,x)

def param(L,U):
    s2 = F(1,24)-3/(4*U*(U+1))
    s = root(s2)
    if s2<=F(1,36):
        s=(1+root(1-30/(U*(U+1))))/10
    H=F(up(s/(1-s)),D)
    E=F(up(4*s*s),D)
    u=(1+H)/2
    v=2*u*u
    rho=F(25 if L<6 else 30 if L<F(69,10) else 26 if L<F(72,10) else 22 if L<8 else 0,100)
    alpha=F(35,100)
    t=1+6/(U-5)
    assert H<=F(24,100) and E<H
    assert (9*s*s/(1-s*s)-F(1,150))/(2+F(1,3)) <= E
    # Przy z >= .34 w (9 S + (1-3 z) l)/(2+l) mamy 1-3z <= -.02.
    loss=L*min(1-E,(1-H-F(34,100))/(1-F(34,100)/(1-E)))
    return H,E,u,v,rho,alpha,t,loss


def short(L,U,params):
    H,E,u,v,rho,alpha,t,loss=params
    assert 5<=L and 2+F(14,10)<=L+1
    # Baza: warunek dla punktu i po podzieleniu przez l_i, bez przesunięcia.
    # Dla nieujemnego z i parametru m używamy q = L*h/l - 1 + poprawka.
    # Współczynniki w warunku p + m*q - m^2 >= 0 zaokrąglamy w dół.
    ends=sorted({F(0),F(34,100),alpha,1-E,1-H,1-E/(1-H),F(1)}
                | {F(i,20) for i in range(1,20)})
    def rows(n,layers,benefit):
        for lo,hi in zip(ends,ends[1:]):
            eta=E if lo>=F(34,100) else H
            W=min(u,1/(2-hi))
            if lo>0: W=min(W,H/lo,E/lo**2)
            beta=min(1,benefit/W)
            row=[]
            for z in [lo,hi]:
                e=min(1-z,eta)
                e0=e if benefit else min(e,E/(1-H))
                slack=1-e-(1-beta)*e0-2*z+(layers-1)*(1-z-e)
                p=min(L*slack,U*slack)+L*rho*pos(t-n)*pos(z-alpha)/2
                row.extend([down(p),down(L*z),down(z),up(z),up(U*z)])
            yield tuple(row)+(up(W),)

    # j, k - końce z przedziału. Skala D. Parametr m jest wielokrotnością 1/D.
    def mass(p,q):
        if p>=0: return 0
        dis=q*q+4*p*D
        if dis<0 or q<=0:return 100*D
        return (q-isqrt(dis)+1)//2

    def minimum(a,b,c,d):
        h=max(mass(a,b),mass(c,d))
        if a*D+h*(b-h)<0 or c*D+h*(d-h)<0:return 100*D
        return h

    def table_p(n):
        rm=gm=0
        for p,q,_,_,_,f,g,_,_,_,W in rows(n,F(14,10),0):
            r=minimum(p,q-D,f,g-D)
            rm=max(rm,r)
            gm=max(gm,W*r)
        return F(rm,D),F(gm,D*D)
    for n in (2,3):
        m=4-n
        r,g=table_p(n)
        b=F(14,10)
        lam=1-(1+m*r)/L
        Z=max(u,u+H-lam*(u-H),2*u-2*lam*u*(u-H)/H,2*H)
        if not (2+m*r<=L+1 and (m==1 or r*r<=L)
                and lam>0 and b*(b+m*g)<=F(6,10)*loss
                and b*(L-1-(b+m*g)/(1-E))>=U*Z):
            return ("P", n,r,g,lam,Z)

    # Źródło dodatkowej poprawki z B. Przenosimy do N masę 1.
    def credit(cap,m):
        assert 2+cap<=loss
        return (1-(2+cap)/(L*(1-E)))/m

    both=list(rows(2,1,credit(F(78,100),2)))
    middle=list(rows(3,2,credit(u,1)))
    single={n:list(rows(n,1,credit(F(115,100),1))) for n in (2,3)}
    second=list(rows(2,2,0))

    # Ocena dla końca albo środka w Q. X,Y to górne granice współczynników.
    @lru_cache(None)
    def trial(kind,n,X,Y,b):
        data={'B':both,'J':single[n],'M':middle,'K':second}[kind]
        end=kind in ('B','J')
        rmax=gmax=0
        x=up(X)
        y=up((1-b)*Y)
        h=up(b)
        for p,q,z,w,u1,p2,q2,z2,w2,u2,W in data:
            if end:
                # V(m)+m(1-bz-(1-b)Y)-(L-m)Xz
                c=(u1*x+D-1)//D
                f=(u2*x+D-1)//D
                j=(z*x-w*h)//D
                k=(z2*x-w2*h)//D
                r=minimum(p-c,q+j-y-2,p2-f,q2+k-y-2)
            else:
                # V(m)+m((1-b)(z-Y)-X)
                a=D+y+x
                r=minimum(p,q-a+z*(D-h)//D,p2,q2-a+z2*(D-h)//D)
            rmax=max(rmax,r)
            gmax=max(gmax,r*W)
        return F(rmax,D),F(gmax,D*D)

    # Obie blokady skrajne, X >= Y, Y <= v-X+R.
    def test_both(s,t):
        r,g=trial('B',2,t,min(u,v-s),0)
        a,d=trial('B',2,min(t,v-s),t,0)
        return (g<=F(78,100) and d<=F(78,100) and r*a<=L and r+a<=L
                and L-2>=g+U*H)

    def test_single(s,t):
        for n in (2,3):
            for i in [100,90,80,70,60,50,40,30,20,10,0,95,85,75,65,55,45,35,25,15,5]:
                b=F(i,100)
                Y=min(u,v-s)
                r,g=trial('J',n,t,Y,b)
                a,d=trial('K',n,t,Y,b) if n==2 else (0,0)
                c=L-2-(1-b)*(g+d)
                if r+a+b>L or r*a>L or d+b*u>F(115,100) or c<0: continue
                A=b*(L-(b+t+r+a)/(1-E))
                if b*(b+t+r+a)>loss:continue
                if A>=0 and A+u*(b*(1+r+a)+c*(s+pos(s-H)/H)-U)>=0:break
            else:
                return False
        return True

    def cover(func,x,y):
        if func(x,y):return True
        if y-x<F(1,512):return (func.__name__,x,y)
        z=(x+y)/2
        a=cover(func,x,z)
        return cover(func,z,y) if a is True else a
    for func in (test_both,test_single):
        ok=cover(func,F(0),u)
        if ok is not True:return ok

    # Jedna blokada środkowa.
    q=H*(1+U/(L-F(5,2)))/(1+H)
    lam=1-2/L
    Z=max(q,q+H-lam*(q-H),2*q-2*lam*q*(q-H)/H,2*H)
    r,g=trial('M',3,v-q,0,1)
    if not(g<=F(1,2) and r+1<=L and 1+u+r<=loss
           and L-(1+u+r)/(1-E)>=(U-1-r)*u):
        return ("M1",r,g,q)
    for i in range(100,69,-2):
        b=F(i,100)
        r,g=trial('M',3,q,q,b)
        if (r+1<=L and 1+q+(2-b)*r<=loss
            and L-(1+q+(2-b)*r)/(1-E)>=(U-(1+b*r)/2)*Z):
            return True
    return ("M2",r,g,q,Z)

def long(L,U,params):
    H,E,u,v,rho,alpha,t,loss=params
    # osobny cykl, e <= M - Pi
    if not (L*alpha>=1+rho and (L+1)*alpha>=1+v+rho
            and (L-1-rho)*(u-H)>=U*H
            and 1+u+2*rho<=loss
            and L-(1+u+2*rho)/(1-E)>=max((U-1)*u,U*H*(1+L/(L-1-rho)))):
        return "single"
    # pomoc zewnętrzna w przypadku długiej ścieżki
    if not ((L-1)*(u-H)>=U*H and 1<=loss and L-1-1/(1-E)>=U*u):
        return "external"
    W=min((1+u)*H/(1-E), E*((1+u)/(1-E))**2,u)
    def endcost(y,C):
        # z = h_i / l_i. Dla tej samej masy m i przesunięcia b obie
        # nierówności są afiniczne w z na całym przedziale.
        for iz in range(0,100,2):
            lo,hi=F(iz,100),F(iz+2,100)
            eta=E if lo>=F(34,100) else min(H,max(E,*[(9*E/(4-E)+(1-3*lo)*x)/(2+x) for x in (F(1,3),u)]))
            e0=min(eta,E/(1-H))
            zm=(lo+hi)/2
            m=min(F(1),pos((L*zm-1-C)/(2*y))) if y else F(1)
            b=min(F(1),(L-1+u)*zm/2)
            q=H*(1+L/(L-1))
            for z in [lo,hi]:
                value=1-eta-e0+(2*m-2)*z
                V=min(L*value,U*value)-2*m*(1+C+m*y)
                A=b*(L-1)*z-b*b-max((U-b)*u,U*q)*z
                if V+min(0,A)<0:
                    return ("end",iz,V,A)
        return True

    def work(rim,y0,y1,side):
        c=rho*pos(1-y0*(t-(1 if rim else 3))/2)
        v1=v*(1+y1/2) if rim else v
        if c and (L*alpha<1+(y1 if rim else 0)+c or (L+1)*alpha<1+v1+c):
            return "slope"
        reason="gain"
        for ai in range(80,161,2):
            a=F(ai,100)
            g=a*W
            lam=1-((1+y1+c+g) if rim else (2+2*c+2*g))/L
            if lam*(u-H)<H:break
            P=2*u+2*y1*pos(2*H-lam*(u-H))
            B=a/2
            T=1+v1+a/2+(u if side=='P' else 2)*c
            A=L+1-B-T/(1-E)
            if A<=0:break
            if U*P>2*a*(A+B*P/(4+2*y1)):continue
            R=U*u/(2*(A+B*u))
            if R>1 or 2*R*T>loss:continue
            assert a+c<=L and 2+2*y1+c<=L+1
            if not rim:
                reason=endcost(y1,g+(2 if side=='P' else u)*c)
                if reason is not True:break
            return True
        return reason

    for rim in [False, True]:
        for y0,y1 in [(F(1),F(1)),(F(1,2),F(1,2)),(F(1,3),F(1,3)),
                      (F(1,5),F(1,4)),(F(1,10),F(1,6)),(F(0),F(1,10))]:
            for side in ['P','Q']:
                res=work(rim,y0,y1,side)
                if res is not True:return ('rim' if rim else 'path',y0,y1,side,res)
    return True

if __name__=="__main__":
    for i in range(500,1100):
        L=F(i,100)
        U=L+F(1,100)
        params=param(L,U)
        for check in [short,long]:
            verdict=check(L,U,params)
            assert verdict is True, (check.__name__,L,verdict)
    print("H47: siedmiokąty, 600 przedziałów L, dwa rodzaje przeszkód.")
