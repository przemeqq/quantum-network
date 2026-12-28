"""Exact affine certificates for the larger-s ranges in Appendix D (082)."""

from fractions import Fraction as Q
from itertools import combinations, product

from paths_core import Coordinates, make_case, ordered_pair, path_case, short_catalogue, tree_check
from trees import read_certificate
from triples import Affine, Case, branch_interval, catalogue, need


V = Q(4,49)
CAP = Q(115,1444)
SMALL, MID, LARGE = Q(1,48), Q(1,35), Q(115,1061)
RANGES = {
    "": (3, SMALL, LARGE, Q("0.455")),
    "sm": (3, SMALL, MID, Q("0.200")),
    "lg": (3, MID, LARGE, Q("0.455")),
    "cost": (6, SMALL, Q(3,37), Q("0.378")),
    "ext": (6, SMALL, Q(3,37), Q("0.378")),
    "g5": (5, Q(16,425), Q(33,400), Q("0.382")),
    "g7": (7, Q(16,425), Q(143,2000), Q("0.350")),
    "g8": (8, SMALL, Q(341,5000), Q("0.339")),
}
G8_FEES = {"j": -1, "y": -1, "jj": -5, "plain": 5, "A": 3, "B": 3,
           "l": 0, "lr": 0, "lA": -4, "lB": -4, "lC": -2}
ENDS = ("l", "lA", "lB", "lC", "lAB", "lAC", "lBC")
MIDDLE = ("plain", "A", "B", "AB", "BC")


def internal_adjustment(r, kind, witness_weight):
    corrections = {"l": Q(1,2), "lAB": -Q(1,2)} if r == 5 else {"l": Q(1,4)}
    correction = corrections.get(kind, 0) if kind.startswith("l") else -Q(1,2)
    return (9-r)*witness_weight/2 + correction


def group_shape(kind, bit):
    order = (ordered_pair(0,1,bit),)
    if kind in ("j", "jj", "y"):
        return make_case(((0,2,3,4,1),), (0,), order)
    if kind.startswith("l"):
        cycles = ((0,4,3,5,1),(0,7,6,8,2))
        bits = (0,0,0,0,1,1,0,1,1,0,1)
    else:
        cycles = ((0,3,2,4,1),)
        bits = (0,0,0,1,1,0,1,0,1)
    return Case(cycles,bits,order,())


def make_modes():
    cases = short_catalogue()
    small_cases = {key: case for key,case in cases.items()
                   if not key.startswith(("joint","middle","outer","far")) and key != "three"}
    full = {key: case for key,case in cases.items() if key not in small_cases}
    full["triangle"] = catalogue()["triangle"]
    # The small ranges store an order row for the optional symmetry of 01.
    small_cases = {key: Case(case.cycles,case.colors,
                             case.order + (((0,1),) if case.symmetric else ()),case.special)
                   for key,case in small_cases.items()}
    cost = {kind+bit: group_shape(kind,bit) for kind,bit in
            (("j","0"),("j","1"),("jj","0"),("y","0"))}
    ext = {}
    for pair,a,b in product(("1E","2E","3E","4E","EE"), "01", "01"):
        if pair == "EE" and a == b == "1":
            continue
        internal = {} if pair == "EE" else {int(pair[0]): 0}
        ext[pair+a+b] = path_case(5,internal,orders=((1,2,a),(3,4,b)))
    g5 = {kind+"_"+bit: group_shape(kind,bit) for kind,bit in product(ENDS,"01")}
    g7 = dict(g5)
    for kind in MIDDLE:
        for bit in ("01" if kind in ("B","AB") else "0"):
            g7[kind+"_"+bit] = group_shape(kind,bit)
    g8 = {kind+"_"+bit:group_shape(kind,bit) for kind in G8_FEES
          for bit in ("0" if kind in ("y","jj","plain","A") else "01")}
    return {"": full, "sm": small_cases, "lg": small_cases, "cost":cost, "ext":ext,
            "g5":g5, "g7":g7, "g8":g8}


class LargeModel(Coordinates):
    def __init__(self, mode, key, case):
        N, low, high, height = RANGES[mode]
        super().__init__(case,height)
        self.group = mode.startswith("g")
        self.N = N
        self.low,self.high = low,high
        K = self.K = Affine.variable("k")
        delta = self.delta = Affine.variable("loss")
        self.limits = {"k": (low,high), "loss":(0,2)}
        self.alpha = (48*K-1)*Q(1,98)
        self.W = 4*K+V*(1+K)
        self.M = self.W+self.alpha
        self.loss = delta-self.alpha if self.group else delta
        self.target = self.goal(mode,key)

    def charge(self, i, variant="main"):
        t,h = self.ts[i],self.hs[i]
        t_weight,h_weight = {"main":(Q(7,10), Q(1,4)), "secondary":(1,Q(1,10)),
                             "path":(Q(1,2),Q(6,25)), "single":(Q(1,2),Q(1,4))}[variant]
        return t_weight*t+h_weight*h

    def goal(self, mode, key):
        e = sum(self.excesses)
        if mode == "cost":
            if key == "jj0":
                return e+self.charge(2,"path")+self.charge(4,"path")-self.M
            return e+self.charge(3 if key=="y0" else 2,"single")-self.M
        if not self.group:
            r = len(self.case.cycles)
            goal = e-r*self.W+2*V*(1+self.K)
            if mode != "ext":
                return goal
            return goal+sum(self.alpha-self.charge(i,"path") for i,tag in
                            zip((0,5),key[:2],strict=True) if tag=="E")

        def part(v,j,y):
            return self.distance(v,j)+self.distance(j,y)+self.ells[v]-2

        kind,_ = key.split("_")
        if kind in ("j","y","jj"):
            goal = e-self.M+self.charge(3 if kind=="y" else 2)
            if kind=="jj":
                goal += self.charge(4,"secondary")
        else:
            goal = e-2*self.M
            if kind.startswith("l"):
                goal += part(1,10,9)-self.charge(2,"secondary" if kind=="lr" else "main")
                slots = ((3,Q(1)),(6,Q(1)),(9,Q(1,2)))
            else:
                goal += part(0,6,5)+part(1,8,7)
                slots = ((2,Q(1)),(5,Q(1,2)),(7,Q(1,2)))
            witness_weight = Q(0)
            for letter,(site,weight) in zip("ABC",slots,strict=True):
                if letter in kind:
                    goal += weight*self.charge(site)
                    witness_weight += weight
            if self.N < 8:
                goal -= internal_adjustment(self.N,kind,witness_weight)*self.alpha
        if self.N == 8:
            goal += Q(G8_FEES[kind],10)*self.delta
        return goal

    def row(self, box, code, args):
        K,loss = self.K,self.loss
        if code == "m":
            need(len(args)==len(self.colors),"wrong mass vector size")
            active = [(i,w) for i,w in enumerate(args) if w]
            row = -(sum(args)**2)*(1+K)
            for (i,u),(j,v) in combinations(active,2):
                row.add_scaled(self.distance(i,j),4*u*v)
            return row
        if code in ("k","lo","dn","du","dl","tm"):
            need(not args, "unexpected scalar row arguments")
            return {"k":K-self.high,"lo":self.low-K,"dn":-self.delta,"du":self.delta-2,
                    "dl":(V-CAP)*(1+K)-loss,"tm":self.N*loss-2*V*(1+K)}[code]
        if code in ("w","g","dd","e","cmin"):
            i,*rest = args or ([0] if code=="cmin" else [])
            e,J = self.excesses[i],self.heights[i]
            if code == "g":
                twice_z, = rest
                z = Q(twice_z,2)
                need(z>=2,"invalid cycle mass")
                return (z-2)*J+2*e-(z+Q(1,2))**2*K-Q(1,4)
            need(not rest, "unexpected cycle row arguments")
            if code == "w":
                return 2*e+6-self.cycle_pairs(i)
            if code == "e":
                return e-J
            if code == "dd":
                return e-self.W+loss
            return 4*K-V*(1+K)+(self.N-1)*loss-e
        if code in ("gamma","sup"):
            need(self.N>=5,"invalid mode for mass transfer")
            if code == "gamma":
                number, = args
            else:
                i,number,j = args
            z = Q(number,20)
            need(z>=2,"invalid reference mass")
            Mz = (z+1)*K+(1+K)*Q(1,4*z)
            row = self.W-loss-Mz
            if code == "gamma":
                return row
            b = Q(j,200) if self.group else (z-2)*Q(j,10)
            need(0<b<=(z-2)*(Q(2,5) if self.N==5 else Q(1,2)), "invalid transfer mass")
            return row+b*self.hs[i]-b*(1+b)/z*self.ells[i]
        if code == "H3":
            i, = args
            return self.hs[i]-self.height
        if code in ("d","n"):
            p = self.distance(*args)
            return p-1 if code=="d" else -p
        if code == "sp":
            i,j,s,low_i,high_i,low_j,high_j,low_s,high_s = args
            return self.geometry(box,"sp",[s,i,j,low_s,high_s,low_i,high_i,low_j,high_j])
        if code == "cross":
            i,c,b,lo_i,hi_i,lo_c,hi_c,lo_b,hi_b = args
            _,hi = branch_interval(box,i,lo_i,hi_i)
            bit = self.colors[i]
            endpoint = self.P+bit

            def lower(site,lo,hi):
                a,bound = branch_interval(box,site,lo,hi)
                return a/2 if self.colors[site]==bit else 1-bound/2

            floor = max(lower(c,lo_c,hi_c),lower(b,lo_b,hi_b))
            cap = min(hi,(hi+self.height)/2)
            p = self.distance
            return floor*(p(i,c)+p(endpoint,b)-p(i,b)-p(endpoint,c))-2*cap*p(c,b)
        need(code in ("t","c","r","b","o3","p3","a3","l3","rv1","rv2"),
             f"unknown 082 row {code!r}")
        return self.geometry(box,code,args)

    def project(self, residual):
        raise ValueError("positive box residual")


def check_group_accounts():
    for r in (5,7):
        a = (r-1)//2
        for left,right in product(range(1,r),range(r-1)):
            if left==right:
                continue
            total = Q(0)
            for index in range(a):
                A = 2*index+1
                end = index in (0,a-1)
                if end:
                    full,half = (A-1,A+1) if index==0 else (A+1,A-1)
                    letters = "".join(letter for letter,cycle in zip("ABC",(A,full,half))
                                      if cycle in (left,right))
                    local = internal_adjustment(r,"l"+letters,
                                                Q("A" in letters)+Q("B" in letters)+Q("C" in letters)/2)
                else:
                    weight = sum(Q(1) if p==A else Q(1,2) if abs(p-A)==1 else Q(0)
                                 for p in (left,right))
                    local = internal_adjustment(r,"plain",weight)
                total += local
            need(total <= 9-r,"internal charges exceed the available bound")
    for witness in range(1,7):
        middle = G8_FEES["A"] if witness==3 else (
            G8_FEES["B"] if witness in (2,4) else G8_FEES["plain"]
        )
        end = G8_FEES["lC"] if witness in (2,4) else (
            G8_FEES["l"] if witness==3 else G8_FEES["lA"]
        )
        need(G8_FEES["j"]+middle+end>=0,"external charges do not cancel")
    need(G8_FEES["plain"]+G8_FEES["jj"]>=0,"two external charges do not cancel")


def check_large(trees=None):
    if trees is None:
        trees = read_certificate("082-piec-duze/duze.json.gz")
    modes = make_modes()
    need(trees.keys() == modes.keys() | {"ring"}, "082 mode coverage")
    check_group_accounts()
    counts = [0,0]
    for mode,cases in modes.items():
        N,low,high,H = RANGES[mode]
        need(0<low<=high and high*(1+2*H)<=H**2, f"082 invalid height bound in {mode}")
        if mode != "sm":
            q = Q(1,8)-(N-2)*V/N
            need(high>=q/(1-q), f"082 uncovered range in {mode}")
        need(cases.keys()==trees[mode].keys(),f"082 case coverage in {mode}")
        for key,case in cases.items():
            try:
                direct,projection = tree_check(trees[mode][key],LargeModel(mode,key,case),10**17)
            except ValueError as error:
                raise ValueError(f"082 {mode or 'full'} {key}: {error}") from error
            counts[0] += 1
            counts[1] += direct
            need(projection==0,"unexpected projection in 082")
    need(counts==[121,5156],f"082 unexpected totals {counts}")
    print("082: 121 linear trees, 5156 leaves")


if __name__ == "__main__":
    check_large()
