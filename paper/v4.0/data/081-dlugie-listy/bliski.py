"""Test (10) na siatkach oraz (11), (12) i usuwania par na trzech punktach."""
from fractions import Fraction as Q
from itertools import product
from random import Random


def C(k):
    return Q(11*k*k,2*(k-1)**2)


def rho(k,l):
    a=Q(5,4) if k==2 else Q(1,k-1)
    return 4*k*a*a*(2*k-1+Q(2*k-1,4*(k-1)*(l-1)-1))


def stale():
    assert rho(2,19)<39 and rho(3,8)<17 and rho(4,6)<13
    assert rho(10,6)<Q(19,2)
    assert C(5)<9
    assert sum(1-Q(19,2*(2*j+1)) for j in range(6,51))>34>5*C(10)
    for m in range(5,65,2):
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
    print("OK, stałe i współczynniki od m=5.")


def cykle(D,m,tau):
    k=m//2
    P=[(i,j) for i in range(D+1) for j in range(D+1) if abs(i-j)<=D-tau<=i+j]
    r=[[min(D,x+u,y+v,(x*v+y*u)//(D-tau) if tau<D else D) for u,v in P] for x,y in P]
    count=0
    # Dla każdej wartości h szukamy najtańszego zamkniętego spaceru długości m
    # przy ograniczeniu pierwszej współrzędnej od dołu przez h.
    for o,(h,y) in enumerate(P):
        ids=[i for i,(u,v) in enumerate(P) if u>=h]
        cost={o:0}
        for _ in range(m):
            cost={j:min(c+sum(P[i])-r[i][j] for i,c in cost.items()) for j in ids}
        assert cost[o]-D+2*k*tau>=(k-1)*h+(k-2)*tau
        count+=1
    return count


def losowe():
    rng=Random(550)
    D=1000
    count=0
    for _ in range(1000):
        k,l=rng.randrange(2,15),rng.randrange(2,15)
        m,n=2*k+1,2*l+1
        z=rng.randrange(D+1)
        w=rng.randrange(D-z,D+1)
        d=[[0,D,z],[D,0,w],[z,w,0]]
        A=rng.choices(range(3),k=m)
        B=rng.choices(range(3),k=n)
        X=sum(d[A[i-1]][u] for i,u in enumerate(A))
        r=[d[B[i]][B[(i+1)%n]] for i in range(n)]
        Y=sum(r)
        g=[sum(d[v][B[i]]+d[v][B[(i+1)%n]] for v in A)-X-D+2*k*(D-r[i]) for i in range(n)]
        L=[d[B[i-1]][B[(i+1)%n]] for i in range(n)]
        M2=[2*L[i]+2*D-r[i-1]-r[i] for i in range(n)]
        p=[g[i]+g[i-1] for i in range(n)]
        e=[r[i-1]+r[(i+1)%n]-r[i]-d[B[i-1]][B[(i+2)%n]] for i in range(n)]
        a=Q(5,4) if k==2 else Q(1,k-1)
        for i in range(n):
            assert (k-1)*L[i]+(k-2)*(2*D-r[i-1]-r[i])<=p[i]
            assert 4*D*e[i]<=M2[i]*M2[(i+1)%n]
            assert M2[i]<=2*a*p[i]
            count+=1
        assert any(n*D*e[i]<=4*a*a*sum(g)*g[i] for i in range(n))
        F=sum(d[u][v] for u in A for v in B)-l*X-k*Y+(2*k*l-k-l)*D
        assert sum(g)==2*F+(2*k-2+m)*D-X
        for i in range(n):
            B1=[v for j,v in enumerate(B) if j not in (i,(i+1)%n)]
            Y1=sum(d[B1[j-1]][v] for j,v in enumerate(B1))
            F1=sum(d[u][v] for u in A for v in B1)-(l-1)*X-k*Y1+(2*k*(l-1)-k-(l-1))*D
            assert F-F1==g[i]-k*e[i]
    print("OK, (11), (12), usuwanie par i sumy dla",count,"pozycji.")


if __name__=="__main__":
    stale()
    count=sum(cykle(D,m,t) for D in (2,4,6) for t in range(D+1) for m in (3,5,7,9))
    print("OK, (10) na siatkach dla",count,"zestawów długości, defektu i profilu początkowego.")
    losowe()
