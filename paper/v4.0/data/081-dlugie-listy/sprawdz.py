"""Kontrola stałych i wybranych nierówności z README.md na liczbach całkowitych."""
from fractions import Fraction as Q
from itertools import product
from random import Random


def stale():
    assert 1/((1-Q(4,65))*(1-Q(1,12*31))) <= Q(108,100)
    assert 1+Q(108,100)+Q(1,62)<=Q(21,10)
    assert Q(11,2)*Q(21,10)<12
    assert Q(32,62)<=Q(52,100)
    q=Q(8,523)
    assert 2*(32+Q(52,100)**2)*q<=1-Q(52,100)*q
    assert (6500-260)//2==12*260
    for m in range(65,400,2):
        k=m//2
        assert m-16 >= Q(3*k,2)
        for p in range(1,m+1):
            z=[0]*m
            if p==1:z[m-2]=4
            else:
                z[p-2]+=3
                z[p-1]+=1
            for j in [p+1,*range(p+1,m+p-2)]:
                if j<m:z[j-1]+=2
                else:
                    z[j-m]+=1
                    z[j-m+1]+=2
            assert max(z)<=5
    print("OK, stałe i współczynniki w (5), m od 65 do 399.")


def trzy():
    count=0
    for D in (4,6,8):
        for r in range(D+1):
            opts=[(a,b) for a,b in product(range(D+1),repeat=2) if abs(a-b)<=r<=a+b]
            for (a,b),(c,d),(f,h) in product(opts,repeat=3):
                skala=max(1,r)
                uv=min(skala*min(D,a+c,b+d),a*d+b*c if r else D)
                vw=min(skala*min(D,c+f,d+h),c*h+d*f if r else D)
                uw=min(D,a+f,b+h)
                assert skala*uw<=skala*(a+b+2*c+2*d+f+h-4*r+2*D)-uv-vw
                count+=1
    print("OK, (7) na",count,"układach profili.")


def proba(a,d,D,P,Q0):
    m=len(a)
    k=m//2
    r=[d[a[i]][a[(i+1)%m]] for i in range(m)]
    tau=D-d[P][Q0]
    f=[d[z][P] for z in a]
    h=[d[z][Q0] for z in a]
    t=[f[i]+h[i] for i in range(m)]
    s=[t[i]+t[(i+1)%m]-2*r[i] for i in range(m)]
    S=sum(t)-sum(r)
    G=S-D+2*tau
    g=S-D+2*k*tau
    L=[s[i-1]+s[i] for i in range(m)]
    C=[D-abs(f[i]-h[i]) for i in range(m)]
    assert G>=0 and all(c*(S-l)<=D*G for c,l in zip(C,L))
    podwojone=s+s
    assert sum(s)-max(sum(podwojone[i:i+8]) for i in range(m))<=6*G
    if 12*g>=D:return 0
    j=L.index(min(L))
    if f[j]<h[j]:f,h=h,f
    u=[(f if i%2==0 else h)[(j+i)%m] for i in range(m+1)]
    v=[(h if i%2==0 else f)[(j+i)%m] for i in range(m+1)]
    w=[v[i]+u[i+1]-r[(j+i)%m]+tau for i in range(m)]
    assert sum(w)*10<=21*g
    p=next(i for i in range(m+1) if 2*u[i]<=D)
    assert all(2*x<=D for x in u[p:])
    t=(j+p)%m
    ell=d[a[t-2]][a[t]]
    E=sum(r)-r[t-2]-r[t-1]-ell-2*sum(r[(t+i)%m] for i in range(1,m-2,2))
    assert E<=5*sum(w)+k*tau<=12*g
    return 1


def testy():
    rng=Random(55)
    count=small=0
    D=10**6
    for _ in range(1500):
        k=rng.randrange(32,70)
        x=rng.randrange(D+1)
        y=rng.randrange(D-x,D+1)
        z=rng.randrange(101)
        # Trzy punkty z ewentualnie nieznacznie skróconą pierwszą odległością.
        x=max(x,z);y=max(y,z)
        d=[[0,D-z,x],[D-z,0,y],[x,y,0]]
        a=[0,1]*k+[2]
        if rng.randrange(3)==0:a=[rng.randrange(3) for _ in a]
        small+=proba(a,d,D,0,1)
        count+=1
        # Metryka gwiazdy z dwiema długimi gałęziami i krótkimi odcinkami na końcach.
        a=list(range(2*k+1))
        rng.shuffle(a)
        sign={j:i%2 for i,j in enumerate(a)}
        delta=[rng.randrange(101) for _ in a]
        d=[[0 if i==j else D-delta[i]-delta[j] if sign[i]!=sign[j] else abs(delta[i]-delta[j]) for i in a] for j in a]
        # d indeksowana według permutacji a, więc lista pozycji to 0,...,2k
        small+=proba(list(range(len(a))),d,D,0,1)
        count+=1
    print("OK, (1) i §4 dla",count,"list, (2) w gałęzi 12g<D dla",small,"list.")


if __name__=="__main__":
    stale()
    trzy()
    testy()
