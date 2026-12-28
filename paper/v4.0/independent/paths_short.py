"""Exact check of the short paths at large diameter (079)."""

from fractions import Fraction as Q

from triples import Affine, EPS, need
from trees import read_certificate
from paths_core import Coordinates, short_catalogue, tree_check


class ShortModel(Coordinates):
    def __init__(self, case, left, right):
        self.left, self.right = left, right
        self.alpha, self.beta = left-Q(7, 2), right-Q(7, 2)
        super().__init__(case, 1 / (2*left-1))
        self.M, self.V = (Affine.variable(key) for key in ("M", "V"))
        self.limits = {"M": (0, self.height)}
        self.target = sum(self.excesses) - (len(case.cycles)-1)*self.M

    def row(self, box, code, args):
        M, V, h, z = self.M, self.V, self.hs, self.zs
        if code in ("min", "max"):
            label, *indexes = args
            need(all(type(i) is int and 0 <= i <= self.Q for i in indexes),
                 "invalid box index")
            if label == "d":
                value, limit = self.distance(*indexes), 1
            elif label == "z":
                i, = indexes
                value, limit = z[i], 1
            else:
                need(label in ("M", "v") and not indexes, "invalid box coordinate")
                value, limit = (M, self.height) if label == "M" else (V, 1)
            return value-limit if code == "max" else -value
        if code in ("m", "aM"):
            energy, mass = self.energy(args, 8 if code == "m" else 1)
            if code == "m":
                return energy + sum(w*z[i] for i,w in mass) - Q(63,4) - Q(7,2)*M - V
            A,B = self.left,self.right
            if B < 5:
                c = 1/(2*(A+B))
                b = 1 + (4*A*B+1)*c
            else:
                c = Q(1,20)
                b = (2*A+1)*(1-(2*A-1)*c)
            return 4*energy - 1 - (1/b)*(M-c)
        if code in ("e","w","a","j","nE"):
            i, = args
            e,J = self.excesses[i],self.heights[i]
            if code == "e":
                return e-J
            if code == "w":
                return 2*e+6-self.cycle_pairs(i)
            if code == "nE":
                return -e
            basic = 2*e+Q(3,2)*J-Q(7,2)*M
            return basic if code == "a" else basic + sum(z[j] for j in self.case.cycles[i])-V
        if code in ("b1","b2","b3","zl","zh","vl","vh","h","y"):
            i, = args
            if code == "y":
                need(any(i == cycle[2] for cycle in self.case.cycles), "invalid middle site")
                return self.xs[i]-Q(7,3)*M
            return {"b1":z[i]-Q(3,2)*h[i], "b2":z[i]-V, "b3":V-z[i]-Q(3,2)*(M-h[i]),
                    "zl":self.alpha*h[i]-z[i], "zh":z[i]-self.beta*h[i],
                    "vl":self.alpha*(M-h[i])-V+z[i], "vh":V-z[i]-self.beta*(M-h[i]),
                    "h":h[i]-M}[code]
        if code in ("b4","b5","b6","Vl","Vh","G"):
            need(not args, "unexpected parameter row arguments")
            need(code != "b6" or self.right < 5, "b6 requires L < 5")
            return {"b4": V-Q(3,2)*M, "b5": V+3*M-Q(1,2), "b6": Q(1,2)-V-3*M,
                    "Vl": self.alpha*M-V, "Vh": V-self.beta*M,
                    "G": sum(self.heights)-sum(self.excesses)-Q(7,3)*M}[code]
        if code == "ll":
            i,j = args
            return z[i]-z[j]-2*self.beta*self.distance(i,j)
        if code == "C":
            i, param = args
            need(param > 0, "invalid three-point test parameter")
            rho = Q(param,14)
            return 7*h[i] - (1/rho)*self.ells[i] - rho*(1-self.ts[i])
        return self.geometry(box, code, args)

    def project(self, residual):
        special = self.case.special
        need(bool(special), "projected leaf has no special sites")
        budget = sum(self.M-self.hs[i]+self.distance(i,special[0])
                     if i in special else self.ells[i] for i in range(self.P))
        adjusted = residual + EPS*budget
        size = sum(abs(v) for key,v in adjusted.terms.items() if isinstance(key,tuple))
        need(5*size <= EPS, "projection error exceeds the available budget")
        colors = {self.colors[i] for i in special}
        sites = tuple(2 if i in special else bit for i,bit in enumerate(self.colors))
        vertices = [(1/(2*L-1),(L-Q(7,2))/(2*L-1)) for L in (self.left,self.right)]
        if self.right == 5:
            vertices.append((Q(1,20),Q(3,40)))
        for M,V in vertices:
            shifts = [Q(0)]
            if len(colors) == 1:
                shifts.append((2*self.colors[special[0]]-1)*(1-M))
            for shift in shifts:
                to_special = ((1+M+shift)/2,(1+M-shift)/2)

                def point(key):
                    if key == "M":
                        return M
                    if key == "V":
                        return V
                    i,j = key
                    if i == "z":
                        return V if j in special else 0
                    a,b = sorted((sites[i],sites[j]))
                    if a == b:
                        return 0
                    return 1 if b < 2 else to_special[a]

                need(adjusted.evaluate(point) <= 0, "positive projected residual")


def check_short():
    cases = short_catalogue()
    trees = read_certificate("079-piec-krotkie/certyfikat.json.gz")
    need(len(cases) == 34 and cases.keys() == trees.keys(), "079 configuration coverage")
    cuts = tuple(Q(7,2)+Q(x) for x in ("0","0.2","0.45","0.8","1.5"))
    counts = [0,0]
    for key, case in cases.items():
        need(len(trees[key]) == len(cuts)-1, f"079 {key}: parameter coverage")
        for (left,right),root in zip(zip(cuts,cuts[1:]), trees[key],strict=True):
            try:
                result = tree_check(root, ShortModel(case,left,right),10**14)
            except ValueError as error:
                raise ValueError(f"079 {key}, L in [{left}, {right}], {error}") from error
            counts = [a+b for a,b in zip(counts,result,strict=True)]
    need(counts == [1375,193], f"079 unexpected totals {counts}")
    print("079: 34 configurations, 136 trees, 1568 leaves (1375 box, 193 projection)")


if __name__ == "__main__":
    check_short()
