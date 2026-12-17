"""An extra arithmetic audit for the proof bundle. Python >= 3.10.
Re-evaluate certificate polynomials by interpolation on 0, e_i, 2e_i, e_i+e_j.
The enumeration and local convexity checks are performed in verify.py.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations, permutations
from collections import defaultdict, Counter
import gzip
import json
from verify import extensions

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

def basis(n):
    yield [0]*n
    for i in range(n):
        a = [0]*n
        a[i] = 1
        yield a
        for j in range(i,n):
            b = a.copy()
            b[j] += 1
            yield b

def values(n, edges, point, strong):
    x = point[:len(edges)]
    y = point[len(edges):]
    assert len(y)==n+1
    L = [1]+x+[1-a for a in x]+y
    Q = []
    for v in range(n):
        ids = [j for j,(a,b,c) in enumerate(edges) if a==v or b==v]
        a,b,c = (x[j] for j in ids)
        Y = y[v]
        L.extend([Y-a,Y-b,Y-c])
        for i,j in permutations(ids,2):
            A,B = x[i],x[j]
            L.append(Y-2*A+B)
            Q.append(Y-A*(2-B))
            if i<j and edges[i][2]==edges[j][2]:
                L.append(Y+2*A+2*B-3)
                Q.append(Y-1-2*(1-A)*(1-B))
        colours = len({edges[i][2] for i in ids})
        if colours==1:
            L.append(Y+4*(a+b+c)-9)
        if colours<3:
            L.extend([Y-1,2*Y+a-3,2*Y+b-3,2*Y+c-3])
        else:
            Q.append(3*Y-6*(a+b+c)+8*(a*b+b*c+a*c))
    groups = defaultdict(list)
    for i,(a,b,c) in enumerate(edges):
        if b<0:
            groups[a].append(x[i])
            groups[-1-c].append(x[i])
    for g in groups.values():
        L.extend(y[-1]-sum(h) for h in combinations(g,min(len(g),9-n)))
    L.append(13-2*sum(y) if strong else 6-sum(y))
    return L,Q

counts = Counter()

def visit(n,E,node,flag):
    if node=='repair':
        return
    if isinstance(node,dict):
        choices = dict(extensions(n,E,node['stub']))
        for ids,child in node['branches']:
            visit(n+1,choices[tuple(ids)],child,flag)
        return
    den,rows = node
    counts['identities'] += 1
    for point in basis(len(E)+n+1):
        L,Q = values(n,E,point,flag)
        total = den*L[-1]
        for i,j,w in rows:
            total += w*(L[i]*L[j] if i>=0 else Q[j])
        assert total==0
        counts['evaluations'] += 1

def petersen():
    edges = {}
    for i in range(5):
        edges[i,5+i] = 2
        edges[i,(i+1)%5] = i%2
        edges[5+(2*i)%5,5+(2*i+2)%5] = i%2
    return edges

def expand(edges):
    stars = defaultdict(list)
    for (a,b),c in edges.items():
        stars[a].append((b,c))
        stars[b].append((a,c))
    v = next(i for i,s in stars.items() if len(set(c for j,c in s))==3)
    base = max(stars)+1
    p = [v,base,base+1]
    result = {e:c for e,c in edges.items() if v not in e}
    for j,c in stars[v]:
        result[p[c],j] = c
        result[p[(c+1)%3],p[(c+2)%3]] = c
    return result

def examples():
    E = petersen()
    for t in range(10,202,2):
        inc = defaultdict(list)
        for (u,v),c in E.items():
            inc[u].append(c)
            inc[v].append(c)
        assert len(inc)==t and all(len(s)==3 for s in inc.values())
        assert len(set(frozenset(e) for e in E))==3*t//2
        assert [sorted(s) for s in inc.values() if len(set(s))<3]==[[0,0,2]]*2
        for h in [F(0),F(2,t+2)]:
            v = F(1,2)-h
            def d(a,b):
                return 0 if a==b else (1-v*v if {a,b}=={0,2} else (1+v)/2)
            deficit = F(9*t,4)-sum(d(a,b) for s in inc.values() for a,b in combinations(s,2))
            assert deficit==F(3,2)-2*h
        E = expand(E)
    assert 4*F(13,8)*28**2 < 5400
    assert 8*F(149,6)**2 < 5391*F(27,28)**2
    print('Witness scores: exact for each even order from 10 to 200 at both parameter values.')
    print('Cutoff at 5400: both rational inequalities passed.')

if __name__=='__main__':
    with gzip.open(Path(__file__).with_name('patches.json.gz'),'rt') as file:
        for flag,k,edges,node in json.load(file):
            visit(k,tuple(map(tuple,edges)),node,flag)
    print('Interpolation:',dict(counts))
    examples()

