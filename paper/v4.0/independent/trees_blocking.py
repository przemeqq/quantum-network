"""Rebuild the affine 031 rows from Supplement C, Sections 3 and 4."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations


CASES = (
    "jj0_00", "jj0_01", "jj0_11", "jy0_00",
    "jy0_10", "yy0_00", "jj1_00", "jj2_00",
)
P, R = 13, 14
SITES = range(P)
PAIRS = tuple(combinations(range(R + 1), 2))
UPPER_K = Q(101, 1000)
LOOSE_HEIGHT = Q(436, 1000)
REMAINDER_SCALE = 10**17
ROWS_027 = frozenset({"m", "d", "n", "t", "c", "r", "s", "w", "o", "p", "a", "l", "b"})


def require(condition, message):
    if not condition:
        raise ValueError(message)


class Form:
    """Sparse affine form with an explicit constant."""

    def __init__(self, coefficients=(), constant=0):
        self.coefficients = dict(coefficients)
        self.constant = constant

    def __add__(self, other):
        if not isinstance(other, Form):
            return Form(self.coefficients, self.constant + other)
        terms = self.coefficients.copy()
        for key, coefficient in other.coefficients.items():
            terms[key] = terms.get(key, 0) + coefficient
        return Form(terms, self.constant + other.constant)

    __radd__ = __add__

    def __neg__(self):
        return -1 * self

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __rmul__(self, scale):
        return Form(((key, scale * c) for key, c in self.coefficients.items()),
                    scale * self.constant)

    def __truediv__(self, divisor):
        return (Q(1) / divisor) * self

    def accumulate(self, target, scale):
        for key, coefficient in self.coefficients.items():
            target[key] += scale * coefficient
        target[None] += scale * self.constant


def distance(i, j, endpoints=(P, R)):
    if i == j:
        return Form()
    if tuple(sorted((i, j))) == endpoints:
        return Form(constant=1)
    return Form(((tuple(sorted((i, j))), 1),))


KAPPA = Form((("k", 1),))
DELTA = Form((("delta", 1),))


def cycle_vertices(case):
    first = (0, 2, 3, 4, 1)
    if case.startswith(("jj1", "jj2")):
        return first, (5, 0, 6, 1, 7), (8, 9, 10, 11, 12)
    second = (5, 6, 0, 7, 8) if case.startswith("yy") else (5, 0, 6, 7, 8)
    third = (9, 1, 10, 11, 12) if case.startswith("jj") else (9, 10, 1, 11, 12)
    return first, second, third


def mass_bound(z):
    return (z + 1 + Q(1, 4) / z) * KAPPA + Q(1, 4) / z


class BlockingModel:
    def __init__(self, name, t):
        cycles = cycle_vertices(name)
        colors = (0, int(name[0] == "j"), int(name.startswith(("jj0", "jj1"))))
        digits = name.split("_")[1]
        orders = tuple(
            (cycle[-1], cycle[0]) if digit == "1" else (cycle[0], cycle[-1])
            for cycle, digit in zip(cycles[1:], digits)
        )
        symmetry = name in {"jj0_00", "jj0_11", "yy0_00"}
        bits = self.cycle_colors(cycles, colors)
        self.configure(t, cycles, bits, orders, tuple(i for i, _ in orders), symmetry=symmetry)

    @staticmethod
    def cycle_colors(cycles, terminal_colors):
        bits = {}
        for cycle, terminal in zip(cycles, terminal_colors, strict=True):
            for position, site in enumerate(cycle):
                color = terminal ^ (position % 2)
                require(site not in bits or bits[site] == color, "inconsistent cycle colors")
                bits[site] = color
        return bits

    def configure(self, t, cycles, colors, orders, special, *, symmetry=False, half=False):
        self.t = t
        self.z = 3 + Q(4, t - 1)
        self.m = mass_bound(self.z)
        self.height = LOOSE_HEIGHT if t == 3 else Q(401 if t <= 11 else 313, 1000)
        self.height3 = Q(379 if t <= 8 else 338, 1000)
        self.mass_ratio = Q(1, 2) if t >= 12 or half else Q(2, 5)
        self.target_scale = 10**14 if t == 3 else REMAINDER_SCALE
        self.static_rows = {}
        self.p, self.q = len(colors), len(colors) + 1
        self.sites = range(self.p)
        self.pairs = tuple(combinations(range(self.q + 1), 2))
        require(set(colors) == set(self.sites) and all(c in (0, 1) for c in colors.values()),
                "invalid site colors")
        for cycle in cycles:
            require(len(set(cycle)) == 5 and all(colors[i] == colors[cycle[0]] ^ (j % 2)
                                                for j, i in enumerate(cycle)), "invalid cycle layout")
        require(len(set(special)) == len(special) and special and all(i in colors for i in special),
                "invalid distinguished sites")
        self.near = {i: self.p + bit for i, bit in colors.items()}
        self.far = {i: self.q - bit for i, bit in colors.items()}
        self.ell = [self.distance(i, self.near[i]) for i in self.sites]
        self.shortfall = [1 - self.distance(i, self.far[i]) for i in self.sites]
        self.h = [ell - shortfall for ell, shortfall in zip(self.ell, self.shortfall)]
        self.x = [ell + shortfall for ell, shortfall in zip(self.ell, self.shortfall)]

        perimeter = [sum(self.distance(i, j) for i, j in zip(cycle, cycle[1:] + cycle[:1]))
                     for cycle in cycles]
        self.excess = [p - 4 for p in perimeter]
        self.sum_h = [sum(self.h[i] for i in cycle) for cycle in cycles]
        self.chord = [
            2 * p - 2 - sum(self.distance(i, j) for i, j in combinations(cycle, 2))
            for p, cycle in zip(perimeter, cycles)
        ]
        self.endpoint_orders = tuple(orders)
        self.orders = self.endpoint_orders + (((0, 1),) if symmetry else ())
        self.special = tuple(special)
        self.first = self.special[0]
        self.second = self.special[1] if len(self.special) > 1 else self.first
        self.target = sum(self.excess) - (len(cycles) - 1) * self.m - (t - len(cycles)) * DELTA
        if t == 3:
            self.target = sum(perimeter) - Q(121, 10) * (1 + KAPPA)
        self.buffer = (self.m - self.h[self.first] + DELTA
                       + sum(self.distance(self.first, i) for i in self.special[1:])
                       + sum(self.ell[i] for i in self.sites if i not in self.special))

    def distance(self, i, j):
        return distance(i, j, (self.p, self.q))

    def check_tree(self, root):
        pending = [(root, ((0, 10000),) * len(self.sites))]
        while pending:
            node, box = pending.pop()
            require(type(node) is list and node, "invalid blocking node")
            if type(node[0]) is list:
                yield self.check_leaf(node, self.implied_box(box))
                continue
            require(len(node) == 4, "invalid split record")
            site, threshold, low_branch, high_branch = node
            require(type(site) is int and site in self.sites, f"invalid split site {site}")
            lower, upper = box[site]
            require(type(threshold) is int and lower < threshold < upper,
                    f"invalid split threshold {site}, {threshold} in [{lower}, {upper}]")
            for branch, interval in ((low_branch, (lower, threshold)),
                                     (high_branch, (threshold, upper))):
                pending.append((branch, box[:site] + (interval,) + box[site + 1:]))

    def implied_box(self, box):
        if self.t == 3:
            return box
        bounds = list(box)
        for earlier, later in self.orders:
            low_a, high_a = box[earlier]
            low_b, high_b = box[later]
            bounds[earlier] = (max(low_a, low_b), high_a)
            bounds[later] = (low_b, min(high_a, high_b))
        return bounds

    def check_leaf(self, records, box):
        remainder = defaultdict(int)
        self.target.accumulate(remainder, self.target_scale)
        for record in records:
            require(type(record) is list and len(record) >= 2, "invalid row record")
            weight, code, *args = record
            require(type(weight) is int and weight > 0, "invalid blocking weight")
            require(type(code) is str and all(type(arg) is int for arg in args),
                    f"invalid blocking row: {code} {args}")
            require(self.t != 3 or code in ROWS_027, f"invalid 027 row {code}")
            row_scale = 20000 if self.t == 3 and code != "m" else 1
            self.row(code, tuple(args), box).accumulate(remainder, -weight * row_scale)
        if self.box_bound(remainder) <= 0:
            return "box"
        if self.projected_bound(remainder) <= 0:
            return "projection"
        require(self.t != 3, f"027 remainder is positive; box {box}")
        self.buffer.accumulate(remainder, self.target_scale // 5000)
        upper = self.box_bound(remainder)
        require(upper <= 0, f"positive remainder bound {upper}; box {box}")
        return "box with buffer"

    @staticmethod
    def box_bound(remainder):
        distance_part = sum(max(0, value) for pair, value in remainder.items() if isinstance(pair, tuple))
        return (remainder[None] + distance_part
                + UPPER_K * max(0, remainder.get("k", 0))
                + 2 * max(0, remainder.get("delta", 0)))

    def projected_bound(self, remainder):
        first = self.first
        image = {self.p: self.p, self.q: self.q, **self.near,
                 **dict.fromkeys(self.special, first)}
        projected = defaultdict(int)
        errors = defaultdict(int)
        projected[None] = remainder[None]
        for i, j in self.pairs:
            coefficient = remainder.get((i, j), 0)
            if image[i] == j:
                errors[i] += coefficient
            elif image[j] == i:
                errors[j] += coefficient
            else:
                self.distance(image[i], image[j]).accumulate(projected, coefficient)
                for site in (i, j):
                    if image[site] != site:
                        errors[site] += abs(coefficient)
        alpha, beta = projected[first, self.p], projected[first, self.q]
        if self.t != 3:
            for other in self.special[1:]:
                if self.near[first] != self.near[other]:
                    errors[other] += abs(alpha - beta)
                    alpha = beta = Q(alpha + beta, 2)
                    break
        if alpha != beta or alpha < 0:
            # A positive placeholder makes this upper-bound method unavailable.
            return 1
        self.m.accumulate(projected, alpha)
        constant = projected[None] + alpha
        k = remainder.get("k", 0) + projected["k"]
        return (constant + UPPER_K * max(0, k)
                + 2 * max(0, remainder.get("delta", 0))
                + sum(max(0, coefficient) for coefficient in errors.values()))

    def row(self, code, args, box):
        if code in {"b", "a", "l", "rev", "a3", "l3", "rv1", "rv2"}:
            return self.branch_row(code, args, box)
        key = (code, args)
        if key not in self.static_rows:
            self.static_rows[key] = self.static_row(code, args)
        return self.static_rows[key]

    def branch_row(self, code, args, box):
        if code in {"rv1", "rv2"}:
            return self.reverse_ptolemy(code, args, box)
        require(len(args) == 3 and args[0] in self.sites, f"invalid {code} operands {args}")
        i, operand, threshold = args
        lower, upper = box[i]
        if code == "b":
            require(0 <= operand <= 10000 and threshold in (0, 1), f"invalid b operands {args}")
            value = Q(operand, 10000)
            if threshold == 1:
                require(operand >= upper, f"unjustified upper bound: {args}, {box[i]}")
                return self.x[i] - value
            require(operand <= lower, f"unjustified lower bound: {args}, {box[i]}")
            return value - self.x[i]
        j = operand
        require(j in self.sites and i != j and 0 <= threshold <= 10000, f"invalid {code} operands {args}")
        level = Q(threshold, 10000)
        d = self.distance(i, j)
        hj = self.h[j]
        ti, tj = self.shortfall[i], self.shortfall[j]
        if code in {"a3", "l3"}:
            require(self.t >= 5, f"{code} requires at least five cycles")
        height_bound = self.height3 if code in {"a3", "l3"} else LOOSE_HEIGHT
        if code in {"a", "a3"}:
            require(threshold >= upper and self.near[i] != self.near[j],
                    f"unjustified a row: {args}, {box[i]}")
            ell_bound = min(level, (level + height_bound) / 2)
            return d - 1 + ti - ell_bound * hj + (1 - level) * tj
        require(threshold <= lower, f"unjustified lower bound {code}: {args}, {box[i]}")
        if code in {"l", "l3"}:
            require(self.near[i] == self.near[j], f"unjustified l colors: {args}")
            return d - self.ell[i] - self.ell[j] + level * tj + max(0, (level - height_bound) / 2) * hj
        near_i = Q(701, 1000)
        far_i = min(1, 1 - (level - Q(401, 1000)) / 2)
        first, second = (near_i, far_i) if self.near[i] == self.near[j] else (far_i, near_i)
        return self.distance(i, self.near[j]) - d - first * tj - second * self.ell[j]

    def reverse_ptolemy(self, code, args, box):
        require(self.t >= 5 and len(args) == 4, f"invalid {code} operands {args}")
        i, j, low, high = args
        require(i in self.sites and j in self.sites and i != j and 0 <= low <= high <= 10000,
                f"invalid {code} operands {args}")
        require(low <= box[i][0] and high >= box[i][1], f"unjustified {code} bounds: {args}, {box[i]}")
        a, b = Q(low, 10000), Q(high, 10000)
        near = min(b, (b + self.height3) / 2)
        far = min(1, 1 - (a - self.height3) / 2)
        difference = self.distance(i, self.near[j]) - self.distance(i, j)
        if code == "rv2":
            require(self.near[i] != self.near[j], f"unjustified {code} colors: {args}")
            return difference - (1 + min(b, self.height3)) * self.shortfall[j] - near * self.h[j]
        first, second = (near, far) if self.near[i] == self.near[j] else (far, near)
        return difference - first * self.shortfall[j] - second * self.ell[j]

    def static_row(self, code, args):
        if code == "m":
            require(len(args) == self.q + 1 and min(args) >= 0 and sum(args) > 0,
                    "invalid mass vector")
            mass_squared = sum(args)**2
            active = (i for i, mass in enumerate(args) if mass)
            coefficients = {(i, j): 4 * args[i] * args[j] for i, j in combinations(active, 2)}
            constant = coefficients.pop((self.p, self.q), 0) - mass_squared
            coefficients["k"] = -mass_squared
            return Form(coefficients, constant)
        if code in {"d", "n", "t"}:
            require(len(args) == (3 if code == "t" else 2) and len(set(args)) == len(args)
                    and all(0 <= i <= self.q for i in args), f"invalid distance operands {code} {args}")
            d = self.distance(*args[:2])
            if code == "d":
                return d - 1
            if code == "n":
                return -d
            i, j, via = args
            return d - self.distance(i, via) - self.distance(j, via)
        if code == "s":
            require(not args and (0, 1) in self.orders, "unjustified symmetry row")
            return self.x[1] - self.x[0]
        if code == "r":
            require(args in self.endpoint_orders, f"unjustified order {args}")
            i, j = args
            return self.x[j] - self.x[i]
        if code in {"w", "g", "dd", "e", "cmin"}:
            require(len(args) == (2 if code == "g" else 1) and 0 <= args[0] < len(self.excess),
                    f"invalid cycle operands {code} {args}")
            i = args[0]
            if code == "w":
                return self.chord[i]
            if code == "dd":
                return self.excess[i] + DELTA - self.m
            if code == "e":
                return self.excess[i] - self.sum_h[i]
            if code == "cmin":
                return (self.t - 1) * DELTA - self.excess[i]
            z = Q(args[1], 2)
            require(z >= 2, f"invalid g parameter: {z}")
            return 2 * self.excess[i] + (z - 2) * self.sum_h[i] - (z + Q(1, 2))**2 * KAPPA - Q(1, 4)
        if code == "dn":
            require(not args, "invalid dn operands")
            return -DELTA
        if code == "tm":
            require(not args, "invalid tm operands")
            return self.t * DELTA - self.m
        if code == "gamma":
            require(len(args) == 1 and args[0] >= 40, f"invalid gamma operand {args}")
            return self.m - mass_bound(Q(args[0], 20)) - DELTA
        require(code in {"c", "o", "p", "o3", "p3", "H3", "delta", "sup"}, f"unknown row {code}")
        require(len(args) == (1 if code in {"c", "H3"} else 2) and args[0] in self.sites,
                f"invalid {code} operands {args}")
        i = args[0]
        if code == "c":
            return self.x[i] - 1
        if code in {"o3", "p3", "H3"}:
            require(self.t >= 5, f"{code} requires at least five cycles")
        if code == "H3":
            return self.h[i] - self.height3
        j = args[1]
        if code in {"o", "p", "o3", "p3"}:
            require(j in self.sites and self.near[i] != self.near[j], f"unjustified {code} colors: {args}")
            height = self.height3 if code.endswith("3") else self.height
            gain = (1 + height) / 2 * self.h[j] if code.startswith("o") else height * self.ell[i]
            return self.distance(i, j) - 1 + self.shortfall[i] - gain
        z = self.z if code == "delta" else Q(j, 20)
        r = Q(j, 20) if code == "delta" and j else self.mass_ratio * (z - 2)
        require(z > 2 and 0 < r <= self.mass_ratio * (z - 2), f"invalid transfer: {code} {args}")
        return self.m - mass_bound(z) + r * (self.h[i] - (1 + r) / z * self.ell[i]) - DELTA
