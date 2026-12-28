"""Second exact check of the finite triple computations of Supplement F."""

from dataclasses import dataclass
from fractions import Fraction as Q
import gzip
from itertools import combinations
import json
from pathlib import Path

from triples_small import verify_small


DATA = Path(__file__).resolve().parents[1] / "data"
H = Q(167, 1000)
U = (1 + H) / 2
LIMITS = {"M": Q(174, 1000), "D": Q(11, 1000), "N": Q(6, 100)}
SCALE = 10**14
EPS = 10**10
GRID = 10_000


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


class Affine:
    """An affine polynomial, with None as the constant monomial."""

    def __init__(self, value=0):
        self.terms = {None: Q(value)} if value else {}

    @classmethod
    def variable(cls, name):
        result = cls()
        result.terms[name] = Q(1)
        return result

    def add_scaled(self, other, weight=1):
        for key, coefficient in other.terms.items():
            value = self.terms.get(key, 0) + weight * coefficient
            if value:
                self.terms[key] = value
            else:
                self.terms.pop(key, None)

    def __add__(self, other):
        result = Affine()
        result.terms.update(self.terms)
        result.add_scaled(other if isinstance(other, Affine) else Affine(other))
        return result

    __radd__ = __add__

    def __mul__(self, factor):
        result = Affine()
        result.add_scaled(self, factor)
        return result

    __rmul__ = __mul__

    def __neg__(self):
        return self * -1

    def __sub__(self, other):
        return self + -other

    def __rsub__(self, other):
        return -self + other

    def evaluate(self, point):
        return self.terms.get(None, 0) + sum(
            coefficient * point(key)
            for key, coefficient in self.terms.items()
            if key is not None
        )

    def box_support(self):
        # Support of a centered box plus the value at its center.
        offset = sum(
            abs(value) * LIMITS.get(key, 1)
            for key, value in self.terms.items() if key is not None
        )
        return self.evaluate(lambda key: LIMITS.get(key, 1) / Q(2)) + offset / Q(2)


@dataclass(frozen=True)
class Case:
    cycles: tuple
    colors: tuple
    order: tuple
    special: tuple
    symmetric: bool = False


def make_case(cycles, edge_colors, order, special, symmetric=False):
    colors = {}
    edges = set()
    for cycle, bit in zip(cycles, edge_colors, strict=True):
        need(len(set(cycle)) == 5, "invalid pentagon")
        for index, site in enumerate(cycle):
            color = bit ^ (index % 2)
            need(colors.setdefault(site, color) == color, "inconsistent colors")
        for first, last in zip(cycle, cycle[1:] + cycle[:1]):
            edge = frozenset((first, last))
            need(edge not in edges, "pentagons share an edge")
            edges.add(edge)
    need(set(colors) == set(range(len(colors))), "nonconsecutive vertex labels")
    blocked = {site for cycle in cycles for site in cycle[1:-1]}
    endpoints = tuple((cycle[0], cycle[-1]) for cycle in cycles)
    selectable = {site for edge in endpoints for site in edge} - blocked
    for size in (1, 2, 3):
        for selected in combinations(selectable, size):
            need(not all(len(set(selected).intersection(edge)) == 1 for edge in endpoints),
                 "selection is compatible with the diameter colors")
    need(any(set(special).isdisjoint(cycle) for cycle in cycles),
         "every pentagon meets the special set")
    return Case(cycles, tuple(colors[i] for i in range(len(colors))),
                order, special, symmetric)


def catalogue():
    cases = {
        "triangle": make_case(((0, 3, 4, 5, 1), (1, 6, 7, 8, 2), (2, 9, 10, 11, 0)),
                              (0, 0, 0), ((0, 1), (1, 2)), (0,)),
        "three": make_case(((0, 4, 3, 5, 1), (1, 6, 9, 7, 2), (2, 8, 0, 10, 3)),
                           (0, 0, 0), ((1, 2),), (1,)),
    }
    inner = ((0, 4, 3, 5, 1), (1, 6, 0, 7, 2), (2, 8, 9, 10, 3))
    for label, ends in (("threea", (1, 2)), ("threeb", (2, 1))):
        cases[label] = make_case(inner, (0, 0, 0), (ends,), ends[:1])

    first = (0, 2, 3, 4, 1)
    for label, last_color in (("jj1_00", 1), ("jj2_00", 0)):
        cases[label] = make_case((first, (5, 0, 6, 1, 7), (8, 9, 10, 11, 12)),
                                 (0, 1, last_color), ((5, 7), (8, 12)), (5, 8))
    second = {"j": (5, 0, 6, 7, 8), "y": (5, 6, 0, 7, 8)}
    third = {"j": (9, 1, 10, 11, 12), "y": (9, 10, 1, 11, 12)}
    for positions, suffixes in (("jj", ("00", "01", "11")),
                                ("jy", ("00", "10")), ("yy", ("00",))):
        cycles = (first, second[positions[0]], third[positions[1]])
        for suffix in suffixes:
            label = positions + "0_" + suffix
            order = tuple((cycle[0], cycle[-1])[::(-1 if digit == "1" else 1)]
                          for cycle, digit in zip(cycles[1:], suffix, strict=True))
            bits = (0,) + tuple(int(pos == "j") for pos in positions)
            cases[label] = make_case(cycles, bits, order,
                                     tuple(first for first, _ in order),
                                     label in {"jj0_00", "jj0_11", "yy0_00"})
    return cases


class Model:
    def __init__(self, case, left, right):
        self.case = case
        self.left = left
        self.right = right
        self.P = len(case.colors)
        self.Q = self.P + 1
        self.colors = case.colors + (0, 1)
        self.M, self.D, self.N = (Affine.variable(key) for key in ("M", "D", "N"))
        self.V = Q(1, 2) + (Q(1, 2) - left) * self.M - Q(5, 2) * self.D + 6 * self.N
        self.k = self.D + Q(1, 2 * left + 1) * (self.M - 6 * self.D)
        self.ells = tuple(self.distance(i, self.P + bit) for i, bit in enumerate(self.colors))
        self.ts = tuple(1 - self.distance(i, self.Q - bit) for i, bit in enumerate(self.colors))
        self.hs = tuple(ell - t for ell, t in zip(self.ells, self.ts, strict=True))
        self.xs = tuple(ell + t for ell, t in zip(self.ells, self.ts, strict=True))
        self.zs = tuple(Affine.variable(("z", i)) for i in range(self.P)) + (Affine(), Affine())
        self.excesses = tuple(self.excess(cycle) for cycle in case.cycles)
        self.target = SCALE * (sum(self.excesses) - 2 * self.M)
        self.gap = sum(
            self.M - self.hs[i] + self.distance(i, case.special[0])
            if i in case.special else self.ells[i] for i in range(self.P)
        )

    def distance(self, i, j):
        need(0 <= i <= self.Q and 0 <= j <= self.Q, "invalid site index")
        edge = tuple(sorted((i, j)))
        if i == j:
            return Affine()
        if edge == (self.P, self.Q):
            return Affine(1)
        return Affine.variable(edge)

    def excess(self, cycle):
        return sum(self.distance(i, j) for i, j in zip(cycle, cycle[1:] + cycle[:1])) - len(cycle) + 1

    def verify_projection(self, residual):
        adjusted = residual + EPS * self.gap
        size = sum(abs(v) for key, v in adjusted.terms.items() if key is not None)
        need(20 * size < EPS, "projection error exceeds the allowed budget")
        special = self.case.special
        special_bits = {self.colors[i] for i in special}
        sites = tuple(2 if i in special else bit for i, bit in enumerate(self.colors))

        for L in (self.left, self.right):
            M = 1 / (2 * L - 1)
            extremal = [Q(0)]
            if len(special_bits) == 1:
                extremal.append((2 * self.colors[special[0]] - 1) * (1 - M))
            for difference in extremal:
                from_special = ((1 + M + difference) / 2, (1 + M - difference) / 2)

                def projected(key):
                    if key == "M":
                        return M
                    if key in ("D", "N"):
                        return 0
                    i, j = key
                    if i == "z":
                        return (L - self.left) * M if j in special else 0
                    a, b = sorted((sites[i], sites[j]))
                    if a == b:
                        return 0
                    return 1 if b < 2 else from_special[a]

                need(adjusted.evaluate(projected) <= 0, "positive projected residual")


def near_cap(upper):
    return min(upper, (upper + H) / 2)


def branch_interval(box, i, low, high):
    need(0 <= i < len(box), "invalid split site")
    smaller, larger = box[i]
    need(0 <= low <= smaller <= larger <= high <= GRID,
         "row interval does not follow from the branch")
    return Q(low, GRID), Q(high, GRID)


def endpoint_interval(box, model, i, color, low, high):
    a, b = branch_interval(box, i, low, high)
    if model.colors[i] == color:
        return a / 2, near_cap(b)
    return 1 - b / 2, min(1, 1 - (a - H) / 2)


def geometry_row(model, box, code, args):
    p = model.distance
    ell, t, h, x = model.ells, model.ts, model.hs, model.xs
    colors = model.colors

    if code == "t":
        i, j, k = args
        return p(i, j) - p(i, k) - p(k, j)
    if code == "c":
        i, = args
        return x[i] - 1
    if code == "r":
        i, j = args
        need((i, j) in model.case.order, "unjustified configuration order")
        return x[j] - x[i]
    if code == "s":
        need(not args and model.case.symmetric, "unjustified symmetry")
        return x[1] - x[0]
    if code == "b":
        i, cut, upper = args
        need(upper in (0, 1), "invalid branch direction")
        bound = branch_interval(box, i, 0, cut)[1] if upper else (
            branch_interval(box, i, cut, GRID)[0]
        )
        return x[i] - bound if upper else bound - x[i]
    if code == "l3":
        i, j, cut = args
        a, _ = branch_interval(box, i, cut, GRID)
        need(colors[i] == colors[j], "l3 requires equal colors")
        return p(i, j) - ell[i] - ell[j] + a * t[j] + max(0, (a - H) / 2) * h[j]
    if code in ("a3", "o3", "p3", "px1"):
        i, j, *rest = args
        need(colors[i] != colors[j], "Ptolemy row requires opposite colors")
        base = p(i, j) - 1 + t[i]
        if code in ("o3", "p3"):
            need(not rest, "unexpected row arguments")
            return base - (U * h[j] if code == "o3" else H * ell[i])
        cut, = rest
        _, b = branch_interval(box, i, 0, cut)
        if code == "a3":
            return base + (1 - b) * t[j] - near_cap(b) * h[j]
        need(b <= Q(1, 2), "px1 requires x at most one half")
        return base - Q(4, 49) * ell[i]
    if code in ("rv1", "rv2"):
        i, j, low, high = args
        a, b = branch_interval(box, i, low, high)
        endpoint = model.P + colors[j]
        base = p(i, endpoint) - p(i, j)
        if code == "rv2":
            need(colors[i] != colors[j], "rv2 requires opposite colors")
            return base - (1 + min(b, H)) * t[j] - near_cap(b) * h[j]
        cap1 = endpoint_interval(box, model, i, colors[j], low, high)[1]
        cap2 = endpoint_interval(box, model, i, 1 - colors[j], low, high)[1]
        return base - cap1 * t[j] - cap2 * ell[j]
    if code == "pp":
        s, c, j, sign, lo_s, hi_s, lo_c, hi_c, hi_j = args
        need(sign in (-1, 1), "invalid pp sign")
        bit = colors[j]
        endpoint = model.P + bit
        divisor = max(endpoint_interval(box, model, s, bit, lo_s, hi_s)[0],
                      endpoint_interval(box, model, c, bit, lo_c, hi_c)[0])
        need(divisor > 0, "missing positive denominator for pp")
        cap = near_cap(branch_interval(box, j, 0, hi_j)[1])
        return sign * (p(j, s) - p(endpoint, s) - p(j, c) + p(endpoint, c)) - (
            2 * cap / divisor * p(s, c)
        )
    if code == "pp2":
        s, i, j, low, high, hi_i, hi_j = args
        bit = colors[i]
        need(colors[j] == bit, "pp2 requires equal colors")
        far = endpoint_interval(box, model, s, 1 - bit, low, high)[1]
        a, b = endpoint_interval(box, model, s, bit, low, high)
        top = min(1, b + near_cap(branch_interval(box, i, 0, hi_i)[1]))
        bottom = max(0, a - near_cap(branch_interval(box, j, 0, hi_j)[1]))
        return p(s, i) - p(s, j) - far * p(i, j) - top * t[j] + bottom * t[i]
    raise ValueError(f"unknown row code {code!r}")


def linear_row(model, box, code, args):
    A, B = model.left, model.right
    M, D, N, V = model.M, model.D, model.N, model.V
    h, z = model.hs, model.zs
    if code in ("min", "max"):
        name, *indices = args
        need(all(type(i) is int and 0 <= i <= model.Q for i in indices),
             "invalid box index")
        if name == "d":
            value, maximum = model.distance(*indices), 1
        elif name == "z":
            i, = indices
            value, maximum = z[i], 1
        else:
            need(name in LIMITS and not indices, "invalid box parameter")
            value, maximum = {"M": M, "D": D, "N": N}[name], LIMITS[name]
        return -value if code == "min" else value - maximum

    need(all(type(i) is int and i >= 0 for i in args) or (
        code == "pp" and len(args) == 9 and args[3] == -1
        and all(type(i) is int and i >= 0 for i in args[:3] + args[4:])
    ), "invalid row arguments")

    if code in ("Vl", "Vh", "Nl", "Nh", "dM"):
        need(not args, "unexpected parameter row arguments")
        return {"Vl": -V, "Vh": V - (B - A) * M, "Nl": A * D - N,
                "Nh": N - B * D, "dM": 2 * N + 7 * D - M}[code]
    if code in ("zl", "zh", "vl", "vh"):
        i, = args
        value, base = (z[i], h[i]) if code[0] == "z" else (V - z[i], M - h[i])
        return -value if code[1] == "l" else value - (B - A) * base
    if code in ("m", "aM"):
        need(len(args) == len(model.colors) and sum(args) > 0, "invalid mass vector")
        total = 2 * A + 1 if code == "m" else Q(1)
        mass = [(i, Q(weight, sum(args)) * total)
                for i, weight in enumerate(args) if weight]
        energy = sum(u * v * model.distance(i, j) for (i, u), (j, v) in combinations(mass, 2))
        if code == "aM":
            return 4 * energy - 1 - model.k
        return (energy + sum(u * z[i] for i, u in mass)
                - A * (A + 1) - A * M - V - (A + B - 5) * N + A * B * D)
    if code in ("mix", "mix0"):
        if code == "mix":
            numerator, denominator, *args = args
            need(denominator > 0, "invalid mixing denominator")
            f = Q(numerator, denominator)
        else:
            f = Q(0)
        kind, *indices = args
        if kind == 1:
            i, = indices
            cycle = (i, model.P, model.Q)
        elif kind == 2:
            i, j, endpoint = indices
            need(endpoint in (model.P, model.Q), "mixed triangle has no diameter endpoint")
            cycle = (i, j, endpoint)
        else:
            need(kind == 5, "unknown mixing list type")
            i, = indices
            cycle = model.case.cycles[i]
        j = (len(cycle) - 1) // 2
        need(f == 0 or Q(2, 9) <= f <= 1 - Q(7, 6) / (A - j),
             "mixing fraction is outside the permitted interval")
        e = model.excess(cycle)
        g = sum(h[i] for i in cycle) - e
        beta = (1 - f) * (1 - j / A)
        gain = 2 * f**2 + Q(24, 7) * f * (1 - f)
        return e + beta * g - M + (gain - 1) * N + (5 + gain * (j*j / B - 2*j)) * D
    if code in ("w", "nE", "g"):
        index, *rest = args
        cycle = model.case.cycles[index]
        e = model.excesses[index]
        if code == "g":
            amount, = rest
            need(amount >= 2, "invalid additional mass")
            return (2 * e + (amount - 2) * sum(h[i] for i in cycle)
                    - (amount + Q(1, 2))**2 * model.k - Q(1, 4))
        need(not rest, "unexpected perimeter row arguments")
        if code == "nE":
            return -e
        return 2 * e + 6 - sum(model.distance(i, j) for i, j in combinations(cycle, 2))
    return geometry_row(model, box, code, args)


def verify_tree(model, tree):
    pending = [(tree, ((0, GRID),) * model.P, "")]
    direct = projected = 0
    while pending:
        node, box, path = pending.pop()
        need(isinstance(node, list) and node, "empty tree node")
        try:
            if type(node[0]) is int:
                i, cut, lower, upper = node
                need(type(cut) is int and 0 <= i < model.P, "invalid split")
                a, b = box[i]
                need(a < cut < b, "split must divide the current interval")
                pending.append((upper, box[:i] + ((cut, b),) + box[i+1:], path + "R"))
                pending.append((lower, box[:i] + ((a, cut),) + box[i+1:], path + "L"))
                continue

            residual = Affine() + model.target
            for weight, code, *args in node:
                need(type(weight) is int and weight > 0, "invalid inequality weight")
                residual.add_scaled(linear_row(model, box, code, args), -weight)
            if residual.box_support() < 0:
                direct += 1
            else:
                model.verify_projection(residual)
                projected += 1
        except (ValueError, IndexError, TypeError, ZeroDivisionError) as error:
            raise ValueError(f"branch {path or 'root'}: {error}") from error
    return direct, projected


def unique_keys(entries):
    mapping = dict(entries)
    need(len(mapping) == len(entries), "duplicate certificate keys")
    return mapping


def verify_large():
    with gzip.open(DATA / "086-piec-duze-a" / "trojki.json.gz", "rt", encoding="utf-8") as file:
        trees = json.load(file, object_pairs_hook=unique_keys)
    cases = catalogue()
    need(trees.keys() == cases.keys() and len(cases) == 12, "invalid case coverage")
    counts = [0, 0, 0]
    for name, case in cases.items():
        cuts = tuple(map(Q, (5, 6, 7)))
        if name == "triangle":
            cuts = (Q(5), Q(6), Q(13, 2), Q(7))
        need(len(trees[name]) == len(cuts) - 1, f"invalid interval coverage for {name}")
        for (left, right), tree in zip(zip(cuts, cuts[1:]), trees[name], strict=True):
            try:
                direct, projected = verify_tree(Model(case, left, right), tree)
            except ValueError as error:
                raise ValueError(f"{name}, L in [{left}, {right}], {error}") from error
            counts[0] += 1
            counts[1] += direct
            counts[2] += projected
    need(counts == [25, 208, 49], f"unexpected totals: {counts}")
    print("086: 12 configurations, 25 trees, 257 leaves (208 box, 49 projection)")


if __name__ == "__main__":
    verify_small()
    verify_large()
