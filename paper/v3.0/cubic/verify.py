#!/usr/bin/env python3
"""Replay the nine-star and stability certificates. Python >= 3.10, standard library.
No LP solver, external data, or tolerance. See the accompanying manuscript.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path
import gzip
import json

HERE = Path(__file__).resolve().parent
COL = range(3)
PERM = list(permutations(COL))
PAIRS = list(combinations(COL, 2))

if not __debug__:
    raise RuntimeError("Run without -O so assertions are active.")


def local_check():
    """Each u-coordinate is multiplied by 6. The scaled heights x are in quarters."""
    tab = json.loads((HERE / "local.json").read_text())
    corners = ((0,6,6), (3,3,6), (4,4,4))
    used = set()
    count = 0
    for p,q in product(PERM, repeat=2):
        tags = ['g'] + (['f','first','last'] if p[0]==0 else [])
        for tag in tags:
            key = tag + ''.join(map(str, p+q))
            used.add(key)
            w = tab[key]
            assert len(w)==9 and all(type(v) is int and v>=0 for v in w)
            den = sum(w[:3])
            assert den>0 and den==sum(w[3:6])==sum(w[6:])
            for r,s,t in product(corners, repeat=3):
                a,b,c = r[0],s[0],t[0]  # 4*x
                vec = (r, tuple(s[p.index(i)] for i in COL),
                          tuple(t[q.index(i)] for i in COL))
                # Z/(36*den) bounds the normalized perimeter from above.
                z = sum(w[3*l+m]*(vec[i][u]*vec[j][v]+vec[i][v]*vec[j][u])
                        for l,(i,j) in enumerate(PAIRS)
                        for m,(u,v) in enumerate(PAIRS))
                rhs16 = {'g':8*a-a*b, 'f':48-8*(a+b)+2*a*b,
                         'first':24-2*a, 'last':24-2*c}[tag]
                assert 16*(9*36*den-3*z) >= rhs16*36*den, (key,r,s,t)
                count += 1
    assert used==set(tab)
    print(f"Local inequalities: {len(used)} rows, {count} integer corner checks.")


# Initial patches. Label the bad vertices by their sorted incident multisets.
# Only equal types can be permuted after these multisets have been fixed.
def signature(types, inner):
    k = len(types)
    return (types, min(tuple(sorted((min(p[a],p[b]),max(p[a],p[b]),c)
                                    for a,b,c in inner))
                       for p in permutations(range(k))
                       if all(types[p[i]]==types[i] for i in range(k))))


def seeds(k):
    """Enumerate all slot pairings (leaving unmatched stubs is allowed)."""
    opts = [s for s in combinations_with_replacement(COL,3) if len(set(s))<3]
    for types in combinations_with_replacement(opts,k):
        if any((sum(s.count(c) for s in types)-k)%2 for c in COL):
            continue
        def renamed(p):
            return tuple(sorted(tuple(sorted(p[c] for c in s)) for s in types))
        if types!=min(map(renamed,PERM)):
            continue
        @lru_cache(None)
        def pair(slots,inner):
            if not slots:
                return {signature(types,inner)}
            (a,c),tail = slots[0],slots[1:]
            ans = set(pair(tail,inner))
            # The first unused slot either remains external or pairs with
            # one later slot of its colour at a different vertex.
            for b,d in set(tail):
                if a==b or c!=d or any((a,b)==e[:2] for e in inner):
                    continue
                rem = list(tail)
                rem.remove((b,d))
                ans.update(pair(tuple(rem),inner+((a,b,c),)))
            return ans
        yield from pair(tuple((i,c) for i,s in enumerate(types) for c in s),())
        pair.cache_clear()


def root_key(k,E):
    assert all(0<=a<k and (b==-1 or a<b<k) and c in COL for a,b,c in E)
    inner = tuple(e for e in E if e[1]!=-1)
    assert len({(a,b) for a,b,_ in inner})==len(inner)
    types = tuple(tuple(sorted(c for a,b,c in E if i in (a,b))) for i in range(k))
    assert all(len(s)==3 and len(set(s))<3 for s in types)
    return signature(types,inner)


def repairs(n,E,limit):
    """Recolour only internal edges. Exterior edge colours are fixed."""
    internal = [(a,b) for a,b,_ in E if b!=-1]
    masks = [0]*n
    bad = 0
    for a,b,c in E:
        if b==-1:
            if masks[a] & (1<<c):
                bad |= 1<<a
            masks[a] |= 1<<c

    def go(t,seen,bits):
        if bits.bit_count()>limit:
            return False
        if t==len(internal):
            return True
        a,b = internal[t]
        for bit in (1,2,4):
            new,fail = seen.copy(),bits
            for i in (a,b):
                if new[i]&bit:
                    fail |= 1<<i
                new[i] |= bit
            if go(t+1,new,fail):
                return True
        return False

    return go(0,masks,bad)


def extensions(n,E,j):
    """The new vertex is good. Enumerate subsets of up to two extra stubs.
    Identical open stubs at one vertex are interchangeable."""
    assert 0<=j<len(E) and E[j][1]==-1
    choices = {e:E.index(e) for e in E if e[1]==-1 and e[0]!=E[j][0]}
    for size in range(3):
        for other in combinations(choices.values(),size):
            ids = tuple(sorted((j,)+other))
            used = {E[i][2] for i in ids}
            if len(used)!=len(ids) or len({E[i][0] for i in ids})!=len(ids):
                continue
            new = [(a,n if i in ids else b,c) for i,(a,b,c) in enumerate(E)]
            new.extend((n,-1,c) for c in COL if c not in used)
            yield ids, tuple(new)


# Sparse formal arithmetic. A linear form maps indices to integer coefficients.
# Index 0 denotes the constant. A quadratic is indexed by ordered monomials i<=j.
def total(*args):
    out = Counter()
    for arg in args:
        out.update(arg)
    return {i:c for i,c in out.items() if c}


def scale(k,p):
    return {i:k*c for i,c in p.items() if k*c}


def mul(a,b):
    out = Counter()
    for i,c in a.items():
        for j,d in b.items():
            out[min(i,j),max(i,j)] += c*d
    return dict(out)


def polynomials(n,E,strong):
    unit = {0:1}
    x = [{i+1:1} for i in range(len(E))]
    y = [{len(E)+1+i:1} for i in range(n+1)]  # final entry is exterior budget
    L = [unit,*x,*(total(unit,scale(-1,z)) for z in x),*y]
    Q = []
    for v in range(n):
        inc = [i for i,(a,b,c) in enumerate(E) if v in (a,b)]
        assert len(inc)==3
        Y = y[v]
        for i in inc:
            L.append(total(Y,scale(-1,x[i])))
        for i,j in permutations(inc,2):
            A = total(Y,scale(-2,x[i]))
            L.append(total(A,x[j]))
            Q.append(total(mul(unit,A),mul(x[i],x[j])))
            if i<j and E[i][2]==E[j][2]:
                B = total(Y,scale(2,x[i]),scale(2,x[j]),scale(-3,unit))
                L.append(B)
                Q.append(total(mul(unit,B),scale(-2,mul(x[i],x[j]))))
        nc = len({E[i][2] for i in inc})
        H = total(*(x[i] for i in inc))
        if nc==1:
            L.append(total(Y,scale(4,H),scale(-9,unit)))
        if nc<3:
            L.append(total(Y,scale(-1,unit)))
            for i in inc:
                L.append(total(scale(2,Y),x[i],scale(-3,unit)))
        else:
            Q.append(total(mul(unit,total(scale(3,Y),scale(-6,H))),
                           *(scale(8,mul(x[i],x[j])) for i,j in combinations(inc,2))))
    groups = defaultdict(list)
    for i,(a,b,c) in enumerate(E):
        if b==-1:
            groups['vertex',a].append(i)
            groups['colour',c].append(i)
    for ids in groups.values():
        for sub in combinations(ids,min(len(ids),9-n)):
            L.append(total(y[-1],*(scale(-1,x[i]) for i in sub)))
    # On a putative counterexample the last form is positive.
    L.append(total(scale(13 if strong else 6,unit),scale(-2 if strong else -1,total(*y))))
    return L,Q


def replay(n,E,node,strong,counts):
    assert n<=9
    if node=='repair':
        assert repairs(n,E,2*strong), (n,E)
        counts['repair']+=1
        return
    if isinstance(node,dict):
        assert n<9 and type(node['stub']) is int
        children = {tuple(ids):t for ids,t in node['branches']}
        ext = dict(extensions(n,E,node['stub']))
        assert len(children)==len(node['branches']) and children.keys()==ext.keys() and ext
        counts['grow']+=1
        for ids,H in ext.items():
            replay(n+1,H,children[ids],strong,counts)
        return
    den,rows = node
    assert type(den) is int and den>0 and rows
    L,Q = polynomials(n,E,strong)
    parts = [scale(den,mul(L[0],L[-1]))]
    for i,j,w in rows:
        assert all(type(v) is int for v in (i,j,w)) and w>0
        if i==-1:
            assert 0<=j<len(Q)
            p = Q[j]
        else:
            assert 0<=i<=j<len(L)
            p = mul(L[i],L[j])
        parts.append(scale(w,p))
    assert total(*parts)=={}, (n,E)
    counts['linear' if all(i==0 for i,j,w in rows) else 'quadratic']+=1


def main():
    local_check()
    with gzip.open(HERE/'patches.json.gz','rt') as f:
        data = json.load(f)
    expected = {k:set(seeds(k)) for k in (2,3,4)}
    for strong,k in ((0,2),(0,3),(0,4),(1,3),(1,4)):
        seen,counts = set(),Counter()
        for kind,b,edges,node in data:
            if (kind,b)!=(strong,k):
                continue
            E = tuple(map(tuple,edges))
            key = root_key(k,E)
            assert key not in seen
            seen.add(key)
            replay(k,E,node,strong,counts)
        assert seen==expected[k], (k,len(seen),len(expected[k]))
        print('target', '13/2' if strong else '6', 'bad',k,'roots',len(seen),
              *(f'{s}={counts[s]}' for s in ('grow','repair','linear','quadratic')))
    print('PASS: all seed sets, branches, recolourings and polynomial identities.')


if __name__=='__main__':
    main()
