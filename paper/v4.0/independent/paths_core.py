"""Coordinates, branch rows and binary coverage for the Appendix D paths."""

from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, count, product

from triples import Affine, Case, GRID, Model, branch_interval, catalogue, need


class Coordinates(Model):
    def __init__(self, case, height):
        self.case = case
        self.height = height
        self.P = len(case.colors)
        self.Q = self.P + 1
        self.colors = case.colors + (0, 1)
        self.ells = tuple(self.distance(i, self.P + bit) for i, bit in enumerate(self.colors))
        self.ts = tuple(1 - self.distance(i, self.Q - bit) for i, bit in enumerate(self.colors))
        self.hs = tuple(ell - t for ell, t in zip(self.ells, self.ts, strict=True))
        self.xs = tuple(ell + t for ell, t in zip(self.ells, self.ts, strict=True))
        self.zs = tuple(Affine.variable(("z", i)) for i in range(self.P)) + (Affine(), Affine())
        self.excesses = tuple(self.excess(cycle) for cycle in case.cycles)
        self.heights = tuple(sum(self.hs[i] for i in cycle) for cycle in case.cycles)

    def geometry(self, box, code, args):
        p = self.distance
        ell, t, h, x = self.ells, self.ts, self.hs, self.xs
        bit = self.colors
        H = self.height

        def near(b):
            return min(b, (b + H) / 2)

        def distances(site, color, lo, hi):
            a, b = branch_interval(box, site, lo, hi)
            if bit[site] == color:
                return a / 2, near(b)
            return 1 - b / 2, min(1, 1 - (a - H) / 2)

        if code == "t":
            i, j, s = args
            return p(i, j) - p(i, s) - p(j, s)
        if code == "c":
            i, = args
            return x[i] - 1
        if code == "r":
            i, j = args
            need((i, j) in self.case.order, "unjustified configuration order")
            return x[j] - x[i]
        if code == "s":
            need(not args and self.case.symmetric, "unjustified symmetry")
            return x[1] - x[0]
        if code == "b":
            i, cut, upper = args
            need(upper in (0, 1), "invalid branch direction")
            if upper:
                return x[i] - branch_interval(box, i, 0, cut)[1]
            return branch_interval(box, i, cut, GRID)[0] - x[i]
        if code == "l3":
            i, j, cut = args
            a, _ = branch_interval(box, i, cut, GRID)
            need(bit[i] == bit[j], "l3 requires equal colors")
            return p(i, j) - ell[i] - ell[j] + a * t[j] + max(0, (a-H)/2) * h[j]
        if code in ("a3", "o3", "p3", "px", "px1"):
            i, j, *rest = args
            need(bit[i] != bit[j], "Ptolemy row requires opposite colors")
            result = p(i, j) - 1 + t[i]
            if code == "a3":
                cut, = rest
                _, b = branch_interval(box, i, 0, cut)
                return result + (1-b) * t[j] - near(b) * h[j]
            if code == "px1":
                cut, = rest
                need(branch_interval(box, i, 0, cut)[1] <= Q(1, 2), "px1 requires x at most 1/2")
            else:
                need(not rest, "unexpected row arguments")
            if code == "px":
                need(any(i == cycle[2] for cycle in self.case.cycles), "px requires a middle site")
            return result - {"o3": (1+H)/2*h[j], "p3": H*ell[i],
                             "px": Q(4, 49)*ell[i], "px1": Q(4, 49)*ell[i]}[code]
        if code in ("rv1", "rv2"):
            i, j, low, high = args
            base = p(i, self.P + bit[j]) - p(i, j)
            if code == "rv2":
                _, b = branch_interval(box, i, low, high)
                need(bit[i] != bit[j], "rv2 requires opposite colors")
                return base - (1+min(b, H))*t[j] - near(b)*h[j]
            cap = distances(i, bit[j], low, high)[1]
            far = distances(i, 1-bit[j], low, high)[1]
            return base - cap*t[j] - far*ell[j]
        if code in ("pp", "cross"):
            s, c, i, sign, lo_s, hi_s, lo_c, hi_c, hi_i = args
            need(sign in (-1, 1), "invalid cross sign")
            endpoint = self.P + bit[i]
            bound = max(distances(s, bit[i], lo_s, hi_s)[0],
                        distances(c, bit[i], lo_c, hi_c)[0])
            cap = near(branch_interval(box, i, 0, hi_i)[1])
            difference = sign*(p(i, s) - p(endpoint, s) - p(i, c) + p(endpoint, c))
            if code == "cross":
                return bound*difference - 2*cap*p(s, c)
            need(bound > 0, "missing positive denominator for pp")
            return difference - 2*cap/bound*p(s, c)
        if code in ("pp2", "sp"):
            s, i, j, low, high, *ends = args
            need(bit[i] == bit[j], "sp requires equal colors")
            if code == "sp":
                lo_i, hi_i, lo_j, hi_j = ends
            else:
                hi_i, hi_j = ends
                lo_i = lo_j = 0
            far = distances(s, 1-bit[i], low, high)[1]
            a, b = distances(s, bit[i], low, high)
            top = min(1, b + near(branch_interval(box, i, lo_i, hi_i)[1]))
            bottom = max(0, a - near(branch_interval(box, j, lo_j, hi_j)[1]))
            return p(s, i) - p(s, j) - far*p(i, j) - top*t[j] + bottom*t[i]
        raise ValueError(f"unknown geometric row {code!r}")

    def energy(self, weights, total):
        need(len(weights) == len(self.colors), "wrong mass vector size")
        size = sum(weights)
        need(size > 0, "empty mass vector")
        mass = tuple((i, Q(w, size)*total) for i, w in enumerate(weights) if w)
        energy = Affine()
        for (i,u), (j,v) in combinations(mass,2):
            energy.add_scaled(self.distance(i,j),u*v)
        return energy, mass

    def cycle_pairs(self, i):
        return sum(self.distance(a, b) for a,b in combinations(self.case.cycles[i], 2))


def make_case(cycles, bits, orders, special=()):
    colors = {}
    for cycle, bit in zip(cycles, bits, strict=True):
        need(len(set(cycle)) == 5, "invalid pentagon")
        for index, site in enumerate(cycle):
            color = bit ^ (index % 2)
            need(colors.setdefault(site, color) == color, "inconsistent colors")
    need(set(colors) == set(range(len(colors))), "nonconsecutive vertex labels")
    return Case(tuple(cycles), tuple(colors[i] for i in range(len(colors))),
                tuple(orders), tuple(special))


def ordered_pair(start, end, digit):
    return (start, end) if digit == "0" else (end, start)


def path_case(length, internal, external=(), orders=()):
    fresh = count(length + 1)

    def filled(sites):
        return tuple(next(fresh) if site is None else site for site in sites)

    cycles = [filled((i, None, internal.get(i), None, i+1)) for i in range(length)]
    bits = [0] * length
    for witness in external:
        sites = [None] * 5
        for position, site in witness.blocks:
            sites[position] = site
        cycles.append(filled(sites))
        bits.append(witness.blocks[0][0] % 2)
    order = [ordered_pair(i, j, digit) for i, j, digit in orders]
    external_cycles = cycles[length:]
    for cycle, witness in zip(external_cycles, external, strict=True):
        order.append(ordered_pair(cycle[0], cycle[-1], witness.digit))
    return make_case(cycles, bits, order, tuple(pair[0] for pair in order))


@dataclass(frozen=True)
class Witnesses:
    """External blocking positions and order of the edge ends."""

    digit: str
    blocks: tuple


def short_catalogue():
    cases = {key: case for key, case in catalogue().items() if key != "triangle"}
    for digit in "01":
        cases["joint" + digit] = path_case(
            3, {}, (Witnesses(digit, ((1, 0), (3, 3))),), ((1, 2, "0"),))
    for template, index in (("middle", 1), ("far", 2)):
        for digit, kind in product("01", ("j0", "j1", "y0")):
            position = 1 if kind[0] == "j" else 2
            cases[template + digit + kind] = path_case(
                3, {index: 0}, (Witnesses(kind[1], ((position, 3),)),), ((1, 2, digit),))
    outer = [("0", "j"+first, "j"+second) for first,second in product("01", repeat=2)]
    outer.extend((digit, first, "y0") for digit, first in product("01", ("j0", "j1")))
    outer.append(("0", "y0", "y0"))
    for digit, a, b in outer:
        cases["outer" + digit + a + b] = path_case(
            3, {}, (Witnesses(a[1], (((1 if a[0] == "j" else 2), 0),)),
                    Witnesses(b[1], (((1 if b[0] == "j" else 2), 3),))), ((1, 2, digit),))
    return cases


def support(residual, limits):
    return residual.terms.get(None, 0) + sum(
        value * limits.get(key, (0, 1))[value > 0]
        for key, value in residual.terms.items() if key is not None
    )


def tree_check(root, model, scale):
    stack = [(root, ((0, GRID),) * model.P, "")]
    methods = [0, 0]
    target = scale * model.target
    bounds_codes = {"b","a3","l3","rv1","rv2","pp","pp2","px1","sp","cross"}
    static_rows = {}
    while stack:
        node, box, path = stack.pop()
        try:
            need(type(node) is list and node, "invalid tree node")
            if type(node[0]) is int:
                i, cut, less, more = node
                need(type(cut) is int and 0 <= i < model.P, "invalid split")
                low, high = box[i]
                need(low < cut < high, "split must divide the current interval")
                stack.append((more, box[:i] + ((cut, high),) + box[i+1:], path + "R"))
                stack.append((less, box[:i] + ((low, cut),) + box[i+1:], path + "L"))
                continue
            residual = Affine() + target
            for weight, code, *args in node:
                need(type(weight) is int and weight > 0, "invalid row multiplier")
                if code not in ("min", "max"):
                    need(all(type(arg) is int and (arg >= 0 or
                         code in ("pp", "cross") and index == 3 and arg == -1)
                         for index, arg in enumerate(args)), "invalid row arguments")
                if code in bounds_codes:
                    row = model.row(box, code, args)
                else:
                    key = (code, *args)
                    if key not in static_rows:
                        static_rows[key] = model.row(box, code, args)
                    row = static_rows[key]
                residual.add_scaled(row, -weight)
            if support(residual, model.limits) <= 0:
                methods[0] += 1
            else:
                model.project(residual)
                methods[1] += 1
        except (ValueError, IndexError, TypeError, ZeroDivisionError, AttributeError) as error:
            raise ValueError(f"branch {path or 'root'}: {error}") from error
    return methods
