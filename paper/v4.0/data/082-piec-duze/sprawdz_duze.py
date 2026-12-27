"""Sprawdza dowód dla większych wartości s. Wymaga Pythona 3.10+."""
import gzip
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from math import ceil, floor
from runpy import run_path


if not __debug__:
    raise SystemExit("Uruchom bez opcji -O.")

ROOT = Path(__file__).resolve().parent

CYCLES = ROOT.parent
P = run_path(str(CYCLES/'070-piec-ulamki'/'sprawdz.py'))
C3 = tuple(P["TRIPLES"]["CASES"])
C4 = tuple(P["CASES4"])
C5 = tuple(k for k in P["FOUR"]["cases"](5) if k.startswith("outer"))
P39 = run_path(str(CYCLES/'039-podzial'/'sprawdz.py'))
P41 = run_path(str(CYCLES/'041-piec-krawedzi'/'sprawdz.py'))
EXT = tuple(key for key in P41['cases'](7) if 'E' in key)
COST = ('j0','j1','jj0','y0')
K, DELTA = (-1,-1), (-2,-2)
SCALE = 10**17
V = Q(4,49)
CAP = Q(115,1444)
SMALL, MID, LARGE = Q(1,48), Q(1,35), Q(115,1061)
RANGES = {
    "": (SMALL, LARGE, Q(455,1000)),
    "lg": (MID, LARGE, Q(455,1000)),
    "sm": (SMALL, MID, Q(1,5)),
    "ext": (SMALL, Q(3,37), Q(378,1000)),
    "cost": (SMALL, Q(3,37), Q(378,1000)),
    "g5": (Q(16,425), Q(33,400), Q(382,1000)),
    "g7": (Q(16,425), Q(143,2000), Q(35,100)),
    "g8": (SMALL, Q(341,5000), Q(339,1000)),
}


def check(key, tree, mode):
    """Tryby g5, g7, g8 mają zmienną DELTA = M-e*, inne W-e*."""
    group = mode.startswith('g')
    if group:
        shape = key
        kind, bit = key.split('_')
        if kind in ('lAB','lAC','lBC'):
            shape = 'l_'+bit
        if kind in ('AB','BC'):
            shape = 'B_'+bit
        cycles, colors, order, special = P39['shape'](shape)
    elif mode == 'ext':
        cycles, colors, order, special = P41['pattern'](key)
    elif mode == 'cost':
        cycles, colors, order, special = P39['shape'](key[:-1]+'_'+key[-1])
    elif key in C5:
        cycles, colors, order, special = P["FOUR"]["pattern"](key)
    else:
        cycles, colors, order, special, heights = P["pattern"](key)
        assert not heights
    p = len(colors)
    q = p+1
    colors[p], colors[q] = 0, 1
    n = len(colors)
    assert all(len(set(c)) == 5 and all(colors[v] == colors[c[0]] ^ (i % 2)
               for i, v in enumerate(c)) for c in cycles)
    kmin, kmax, H = RANGES[mode]
    U = (1+H)/2
    assert kmin <= kmax and kmax*(1+2*H) <= H**2
    N = int(mode[1]) if group else 6 if mode in ('ext','cost') else 3
    if mode != 'sm':
        q0 = Q(1,8) - (N-2)*V/N
        assert kmax >= q0/(1-q0)

    def leaf(rows, bounds):
        r = Counter()

        def d(i, j, a):
            assert 0 <= i < n and 0 <= j < n
            if i != j:
                r[min(i, j), max(i, j)] += a

        def unit(a):
            d(p, q, a)

        def ell(i, a):
            d(i, p+colors[i], a)

        def t(i, a):
            unit(a)
            d(i, q-colors[i], -a)

        def h(i, a):
            ell(i, a)
            t(i, -a)

        def x(i, a):
            ell(i, a)
            t(i, a)

        def excess(c, a):
            for i, j in zip(c, c[1:]+c[:1]):
                d(i, j, a)
            unit(-4*a)

        def linear(b, c):
            unit(b)
            r[K] += c

        def bound(i, lo, hi):
            assert 0 <= i < p
            assert lo == 0 or (i, lo, 0) in bounds
            assert hi == 10000 or (i, hi, 1) in bounds
            x0, x1 = Q(lo,10000), Q(hi,10000)
            return x0/2, min(x1,(x1+H)/2), 1-x1/2, min(1,1+(H-x0)/2)

        def alpha(a):
            linear(-Q(a,98), Q(24*a,49))

        def M(a):
            linear(a*V, a*(V+4))
            alpha(a)

        def charge(i,a,second=False):
            t(i, a if second else a*Q(7,10))
            h(i, a*Q(1,10) if second else a*Q(1,4))

        def part(v,j,y):
            d(v,j,SCALE)
            d(j,y,SCALE)
            ell(v,SCALE)
            unit(-2*SCALE)

        for c in cycles:
            excess(c, SCALE)
        if group:
            if kind in ("j", "jj", "y"):
                M(-SCALE)
                charge(3 if kind=="y" else 2,SCALE)
                if kind=="jj":
                    charge(4,SCALE,True)
            else:
                M(-2*SCALE)
                if kind.startswith("l"):
                    part(1,10,9)
                    charge(2,-SCALE,kind=="lr")
                    positions = [(3,2),(6,2),(9,1)]
                else:
                    part(0,6,5)
                    part(1,8,7)
                    positions = [(2,2),(5,1),(7,1)]
                w = Q(0)
                for code, (v,amount) in zip("ABC",positions):
                    if code in kind:
                        charge(v,amount*SCALE//2)
                        w += Q(amount,2)
                if N < 8:
                    alpha(-SCALE*internal_fee(N,kind,w))
            if N==8:
                r[DELTA] += P39['FEES'][kind]*SCALE//10
        elif mode == "cost":
            M(-SCALE)
            for i in [2,4] if key=="jj0" else [3] if key=="y0" else [2]:
                t(i,SCALE//2)
                h(i,SCALE*(Q(6,25) if key=="jj0" else Q(1,4)))
        else:
            b = -(len(cycles)-2)*V*SCALE
            linear(b, b-4*len(cycles)*SCALE)
            if mode=="ext":
                for i, marker in zip((0,5),key):
                    if marker=="E":
                        t(i,-SCALE//2)
                        h(i,-SCALE*Q(6,25))
                        alpha(SCALE)
        for weight, tag, *args in rows:
            assert type(weight) is int and weight >= 0 and all(type(i) is int for i in args)
            a = -weight
            match tag:
                case "m":
                    assert len(args) == n and min(args) >= 0
                    for i, j in combinations(range(n), 2):
                        d(i, j, 4*a*args[i]*args[j])
                    unit(-a*sum(args)**2)
                    r[K] -= a*sum(args)**2
                case "t":
                    i, j, b = args
                    d(i, j, a)
                    d(i, b, -a)
                    d(j, b, -a)
                case "d" | "n":
                    i, j = args
                    d(i, j, a if tag == "d" else -a)
                    if tag == "d":
                        unit(-a)
                case "k":
                    linear(-a*kmax, a)
                case "lo":
                    linear(a*kmin,-a)
                case "H3":
                    i, = args
                    h(i,a)
                    unit(-a*H)
                case "dl":
                    linear(a*(V-CAP),a*(V-CAP))
                    r[DELTA] -= a
                    if group:
                        alpha(a)
                case "tm":
                    r[DELTA] += N*a
                    linear(-2*a*V,-2*a*V)
                    if group:
                        alpha(-N*a)
                case "cmin":
                    idx = args[0] if args else 0
                    excess(cycles[idx],-a)
                    r[DELTA] += (N-1)*a
                    linear(-a*V,a*(4-V))
                    if group:
                        alpha((1-N)*a)
                case "dn" | "du":
                    r[DELTA] += a if tag == "du" else -a
                    if tag == "du":
                        unit(-2*a)
                case "c":
                    i, = args
                    x(i, a)
                    unit(-a)
                case "r":
                    i, j = args
                    assert (i, j) in order
                    x(j, a)
                    x(i, -a)
                case "gamma" | "sup":
                    assert group or mode in ("cost","ext")
                    if tag == "gamma":
                        j, = args
                    else:
                        i, j, b = args
                    z = Q(j,20)
                    assert z >= 2
                    c = V - 1/(4*z)
                    linear(a*c, a*(c+3-z))
                    r[DELTA] -= a
                    if group:
                        alpha(a)
                    if tag == "sup":
                        y = Q(b,200) if group else (z-2)*Q(b,10)
                        assert 0 < y <= (z-2)*(Q(2,5) if N==5 else Q(1,2))
                        h(i,a*y)
                        ell(i,-a*y*(1+y)/z)
                case "sp":
                    i, j, c, *values = args
                    assert colors[i]==colors[j]
                    _, ui, _, _ = bound(i,*values[:2])
                    _, uj, _, _ = bound(j,*values[2:4])
                    lc, uc, wc, vc = bound(c,*values[4:])
                    if colors[c] != colors[i]:
                        lc, uc, wc, vc = wc, vc, lc, uc
                    d(c,i,a)
                    d(c,j,-a)
                    d(i,j,-a*vc)
                    t(j,-a*min(1,uc+ui))
                    t(i,a*max(0,lc-uj))
                case "cross":
                    i, c, b, *values = args
                    _, ui, _, _ = bound(i,*values[:2])
                    lc, _, wc, _ = bound(c,*values[2:4])
                    lb, _, wb, _ = bound(b,*values[4:])
                    v = max(lc if colors[c]==colors[i] else wc,
                            lb if colors[b]==colors[i] else wb)
                    pc = p+colors[i]
                    d(i,c,a*v)
                    d(pc,b,a*v)
                    d(i,b,-a*v)
                    d(pc,c,-a*v)
                    d(c,b,-2*a*ui)
                case "w" | "g" | "dd" | "e":
                    idx, *rest = args
                    c = cycles[idx]
                    if tag == "dd":
                        excess(c, a)
                        linear(-a*V,-a*(4+V))
                        if group:
                            alpha(-a)
                        r[DELTA] += a
                    elif tag == "e":
                        excess(c,a)
                        for i in c:
                            h(i,-a)
                    elif tag == "w":
                        excess(c, 2*a)
                        unit(6*a)
                        for i, j in combinations(c, 2):
                            d(i, j, -a)
                    else:
                        z = Q(rest[0], 2)
                        assert z >= 2
                        excess(c, 2*a)
                        for i in c:
                            h(i, (z-2)*a)
                        r[K] -= a*(z+Q(1, 2))**2
                        unit(Q(-a, 4))
                case "b":
                    i, z, up = args
                    assert (i, z, up) in bounds
                    v = a if up else -a
                    x(i, v)
                    unit(Q(-v*z, 10000))
                case "o3" | "p3" | "a3" | "l3" | "rv1" | "rv2":
                    i, j, *rest = args
                    assert 0 <= i < p and 0 <= j < p
                    same = colors[i] == colors[j]
                    if tag == "l3":
                        z, = rest
                        assert same and (i, z, 0) in bounds
                        u = Q(z, 10000)
                        d(i, j, a)
                        ell(i, -a)
                        ell(j, -a)
                        t(j, a*u)
                        h(j, a*max(0, (u-H)/2))
                    elif tag in ("rv1", "rv2"):
                        lo, hi = rest
                        assert lo == 0 or (i, lo, 0) in bounds
                        assert hi == 10000 or (i, hi, 1) in bounds
                        b, c = Q(lo, 10000), Q(hi, 10000)
                        near, far = min(c, (c+H)/2), min(1, 1+(H-b)/2)
                        d(i, p+colors[j], a)
                        d(i, j, -a)
                        if tag == "rv1":
                            t(j, -a*(near if same else far))
                            ell(j, -a*(far if same else near))
                        else:
                            assert not same
                            t(j, -a*(1+min(c, H)))
                            h(j, -a*near)
                    else:
                        assert not same
                        d(i, j, a)
                        unit(-a)
                        t(i, a)
                        if tag == "o3":
                            h(j, -a*U)
                        elif tag == "p3":
                            ell(i, -a*H)
                        else:
                            z, = rest
                            assert (i, z, 1) in bounds
                            b = Q(z, 10000)
                            t(j, a*(1-b))
                            h(j, -a*min(b, (b+H)/2))
                case _:
                    raise ValueError(tag)

        # Oszacowanie reszty po odjęciu wymiernej kombinacji wierszy.
        upper = r[p,q] + max(r[K]*kmin, r[K]*kmax) + max(0, r[DELTA])*2
        upper += sum(max(0,v) for ij,v in r.items() if ij not in (K,DELTA,(p,q)))
        assert upper <= 0, (key, mode, bounds, upper)
        return "przedziały"

    def walk(node, bounds):
        if isinstance(node[0], list):
            return Counter([leaf(node, bounds)])
        i, z, left, right = node
        assert type(i) is int and 0 <= i < p and type(z) is int and 0 <= z <= 10000
        return walk(left, bounds+[(i, z, 1)])+walk(right, bounds+[(i, z, 0)])

    return walk(tree, [])



# Testy lokalne i suma zgodnie z 035. Zmienione granice O i G.
SKALA = 10**15
ALFABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijk"


def lokalnie(k, L, H, u, v, v0, B, c, P, slowo):
    """§5. Każda litera daje jeden przedział odległości i współczynnik p."""
    N, D = len(slowo), SKALA
    L0, L1 = floor(L * D), ceil(L * D)
    H, u, v, v0 = ceil(H * D), ceil(u * D), ceil(v * D), floor(v0 * D)
    B, c, P = floor(B * D), ceil(c * D), floor(P * D)
    krok = (D + H + 2 * N - 1) // (2 * N)
    nachylenie = L1 + D - u + v
    assert 0 < H < D and 0 <= v0 <= v and v <= 2 * u < 4 * D
    for i, litera in enumerate(slowo):
        a, b = i * krok, (i + 1) * krok
        w = max(D // 2, a, D - b)
        wm = min(D, D + H - a)
        A = L0 - u + 2 * a // k
        g = u - (2 * b + k - 1) // k
        E = max(0, ((2 * D - u + v0) * a + min(w * g, wm * g)) // D - u)
        p = (23 + 3 * ALFABET.index(litera)) * (D // 100)
        mianownik = k * (2 * D - u + v) + D - w
        assert min(mianownik, wm, A, nachylenie) > 0
        beta = min(p * D // wm, (k * D**2 - p * b) * D // (b * mianownik))
        assert beta >= 0
        # F w skali D. Obie lewe strony T i V w skali D^2.
        F = B + (-c * b) // D
        for y in (0, H):
            f = F + P * y // b
            q = min(beta, (D - H) * D**3 // (2 * L1 * H * b))
            T = p * A + q * E - D**2 + y * w * D // b + (-y * p * nachylenie) // D
            z = ((b + y) * D + D + w - 1) // (D + w)
            assert z <= D
            q = min(beta, (D - z) * D**3 // (2 * L1 * H * b))
            V = p * A + q * E + (-z * p * nachylenie) // D
            assert f > 0 and min(T, V) * f >= p * p * D


def suma(B, c, k, v0, v, R, u):
    """§4. Mniejsza z górnych granic dwóch funkcji wklęsłych."""
    m = 2 + Q(1, k)
    x = min(u, v / 2 + B / (2 * c)) if c else u
    y = min(u, B * m / (2 * c)) if c else u
    return min(B * x - c * ((x - v / 2)**2 + v0**2 / (4 * m) - R),
               B * y - c * y**2 / m)



def obrecz(k, przedzialy):
    L = Q(7, 2)
    m = 2*k+1
    beta = Q(k+1, 2*k)
    lam = 1 - 2*beta/L
    licznik = 0

    def M(s, z=L):
        return ((z+1)*s*s + 1/(4*z))/(1-s*s)

    def T(s):
        return (4*m*s*s+Q(4*m-8,49))/(k*(1-s*s))

    a = Q(1,7)
    for koniec, iz, drzewo in przedzialy:
        b = Q(koniec, 1000)
        z = Q(iz, 100)
        assert a < b <= Q(28,100) and z>2
        U = 1/(2*(1-b))
        H = 2*U-1
        Ma, Mb = M(a), M(b)
        O = min(T(s)-2*M(s) for s in (a,b))
        G = z/(z-2)*max(Q(m,k)*M(s,z)-T(s) for s in (a,b))
        assert O >= 0 and H <= Q(2,5)
        a = b
        if G < 0:
            continue
        stos = [(drzewo, Q(0), G, Q(0), Mb+beta*G/L)]
        while stos:
            node, R0, R, v0, v = stos.pop()
            v = min(v, Mb + beta*R/L, M(b,max(Q(2),1/(2*b)))+beta*R/2)
            v0 = max(v0, Ma+(R0+O-(G-R0)*U/(1-U))/2)
            u = Q(1,2)+v/2+R/(1-H)
            Y = G-R0-(1-U)/U*(max(lam*R0,2*(Ma-v)+R0)+O)
            d = L*(Mb-v0)+R*beta
            if node == "x":
                assert v0 > v or Y<0 or d<0
                continue
            if len(node)==3:
                bit, l, r = node
                assert bit in (0,1)
                if bit==0:
                    mid = (R0+R)/2
                    stos.extend([(l,R0,mid,v0,v),(r,mid,R,v0,v)])
                else:
                    mid = (v+v0)/2
                    stos.extend([(l,R0,R,v0,mid),(r,R0,R,mid,v)])
                continue
            assert d > 0
            i,j,h,slowo = node
            B,c,P = (Q(z, 10**8) for z in (i,j,h))
            assert min(B,c,P) >= 0 and slowo
            assert suma(B,c,k,v0,v,R,u)+P*Y <= 1/L+(lam*R0+O)/(2*d)
            lokalnie(k,L,H,u,v,v0,B,c,P,slowo)
            licznik += 1
    assert a*a >= Q(1,8)-Q(4*m-8,49*m)
    return licznik


def internal_fee(N,kind,w):
    """Ile razy alfa doliczamy do prawej strony w grupie."""
    assert N in (5,7)
    a = w*(9-N)/2
    if kind == "l":
        a += Q(1,2 if N==5 else 4)
    if (N==5 and kind=="lAB") or (N==7 and not kind.startswith("l")):
        a -= Q(1,2)
    return a


def internal(N):
    """Wszystkie pozycje dwóch wybranych blokad środkowych na ścieżce."""
    keys = set()
    for i in range(1,N):
        for j in range(N-1):
            if i==j:
                continue
            marks = {i,j}
            budget = weight = Q(0)
            for loc in range(1,N,2):
                left = loc==1 or loc==N-2
                if left:
                    indices = (loc,0,2) if loc==1 else (loc,N-1,N-3)
                    amounts = (2,2,1)
                else:
                    indices = (loc,loc-1,loc+1)
                    amounts = (2,1,1)
                code = ''.join(label for label,idx in zip("ABC",indices) if idx in marks)
                if not left and "B" not in code:
                    code = code.replace("C","B")
                name = ("l"+code) if left else (code or "plain")
                w = Q(sum(a for a,idx in zip(amounts,indices) if idx in marks),2)
                weight += w
                budget += internal_fee(N,name,w)
                for bit in ("0",) if name in ("plain","A","BC") else ("0","1"):
                    keys.add(name+"_"+bit)
            assert weight==2 and budget<=9-N
    return keys


def main():
    with gzip.open(ROOT/"duze.json.gz","rt",encoding="ascii") as f:
        data = json.load(f)
    # Małe i duże k pokrywają cały odcinek. Dwa układy trójek
    # mają po jednym drzewie dla obu przedziałów łącznie.
    full = {"triangle","three",*C4,*C5}
    split = set(C3)-full
    modes = {"":full,"sm":split,"lg":split,"cost":set(COST),"ext":set(EXT),
             "g5":internal(5),"g7":internal(7),"g8":set(P39["cases"]())}
    assert P39["FEES"]["j"] == P39["FEES"]["y"]
    assert P39["check_groups"](8) == 7
    assert SMALL == Q(1,7)**2/(1-Q(1,7)**2)
    assert Q(16,425) == Q(4,21)**2/(1-Q(4,21)**2)
    assert Q(1,7)+Q(4,21)==Q(1,3) and 3*Q(1,7)*Q(4,21)==V
    assert V*Q(2,3)>Q(1,20)
    assert 3*(1+Q(33,400))*(Q(1,12)-Q(12,245))<Q(112,1000)
    assert set(data)==set(modes)|{"ring"}
    assert set(data["ring"])=={"2","3"}
    rings = sum(obrecz(k,data["ring"][str(k)]) for k in (2,3))
    total = trees = 0
    for mode,cases in modes.items():
        assert set(data[mode])==cases, (mode,set(data[mode])^cases)
        leaves = sum(check(key,data[mode][key],mode).total() for key in sorted(cases))
        print(f"{mode or 'pełny'} · {len(cases)} drzew, {leaves} liści")
        trees += len(cases)
        total += leaves
    print(f"OK. {trees} drzew, {total} liści, {rings} pól obręczy.")


if __name__=="__main__":
    main()
