"""Verify the two pentagon price certificates in data/070-piec-ulamki."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product

from trees import read_certificate, require
from trees_blocking import CASES, DELTA, KAPPA, Form, cycle_vertices


SCALE = 10**17
GRID = 10000
MIN_L = Q(49, 10)
MAX_L = 5
SMALL_K = Q(18, 1000)
MAX_K = Q(101, 1000)
M = Form((("M", 1),))
TRIPLES = ("triangle", "three", "threea", "threeb", *CASES)
GREEDY = ("DD_0", "DJ_0", "DJ_1", "DY_0", "DY1_0")
FOUR = ("joint0", "joint1", *(
    f"{family}{order}{site}" for family, order, site
    in product(("middle", "far"), ("0", "1"), ("j0", "j1", "y0"))
))


def endpoint_order(cycle, digit):
    pair = (cycle[0], cycle[-1])
    return pair[::-1] if digit == "1" else pair


def triple(case):
    if case == "triangle":
        return (
            ((0, 3, 4, 5, 1), (1, 6, 7, 8, 2), (2, 9, 10, 11, 0)),
            (0, 0, 0), ((0, 1), (1, 2)), (0,), False,
        )
    if case.startswith("three"):
        middle, last = ((1, 6, 9, 7, 2), (2, 8, 0, 10, 3))
        if case != "three":
            middle, last = ((1, 6, 0, 7, 2), (2, 8, 9, 10, 3))
        pair = (2, 1) if case == "threeb" else (1, 2)
        return ((0, 4, 3, 5, 1), middle, last), (0, 0, 0), (pair,), (pair[0],), False

    cycles = cycle_vertices(case)
    colors = (0, int(case[0] == "j"), int(case.startswith(("jj0", "jj1"))))
    orders = tuple(endpoint_order(cycle, digit)
                   for cycle, digit in zip(cycles[1:], case.split("_")[1]))
    symmetric = case in ("jj0_00", "jj0_11", "yy0_00")
    return cycles, colors, orders, tuple(pair[0] for pair in orders), symmetric


def greedy(case):
    pattern, digit = case.split("_")
    if pattern == "DY1":
        return ((0, 3, 2, 4, 1), (1, 5, 6, 7, 2)), (0, 0), (), (0,), False
    cycles = ((0, 4, 5, 6, 1), (1, 7, 8, 9, 2))
    if pattern == "DD":
        return (*cycles, (2, 10, 11, 12, 3)), (0, 0, 0), (), (0, 3), False
    witness = (3, 2, 10, 11, 12) if pattern == "DJ" else (3, 10, 2, 11, 12)
    order = endpoint_order(witness, digit)
    return (*cycles, witness), (0, 0, int(pattern == "DJ")), (order,), (0, order[0]), False


def four(case):
    joint = case.startswith("joint")
    pair = (2, 1) if not joint and case[-3] == "1" else (1, 2)
    first = (0, 4, 5, 6, 1)
    if joint:
        middle, last, witness = (1, 7, 8, 9, 2), (2, 10, 11, 12, 3), (13, 0, 14, 3, 15)
    else:
        if case.startswith("middle"):
            middle, last = (1, 7, 0, 8, 2), (2, 9, 10, 11, 3)
        else:
            middle, last = (1, 7, 8, 9, 2), (2, 10, 0, 11, 3)
        witness = (12, 3, 13, 14, 15) if case[-2] == "j" else (12, 13, 3, 14, 15)
    order = endpoint_order(witness, case[-1])
    return (first, middle, last, witness), (0, 0, 0, int(joint or case[-2] == "j")), (
        pair, order
    ), (pair[0], order[0]), False


class PriceModel:
    def __init__(self, mode, description):
        cycles, colors, orders, marked, symmetric = description
        self.mode = mode
        self.height = Q(436 if mode == "b12" else 160, 1000)
        self.p = 1 + max(i for cycle in cycles for i in cycle)
        self.q = self.p + 1
        self.sites = range(self.p)
        self.pairs = tuple(combinations(range(self.q + 1), 2))
        self.near = {}
        self.distances = {
            pair: Form(constant=1) if pair == (self.p, self.q) else Form(((pair, 1),))
            for pair in self.pairs
        }
        for cycle, color in zip(cycles, colors):
            for position, site in enumerate(cycle):
                endpoint = self.p + (color ^ (position % 2))
                require(self.near.setdefault(site, endpoint) == endpoint, "conflicting colors")
        require(set(self.near) == set(self.sites), "site numbering must be consecutive")
        self.far = {i: self.p + self.q - near for i, near in self.near.items()}
        self.ell = {i: self.d(i, self.near[i]) for i in self.sites}
        self.t = {i: 1 - self.d(i, self.far[i]) for i in self.sites}
        self.h = {i: self.ell[i] - self.t[i] for i in self.sites}
        self.x = {i: self.ell[i] + self.t[i] for i in self.sites}
        self.orders = orders
        self.marked = marked
        self.symmetric = symmetric
        self.height_orders = ((1, 0),)
        if mode == "g12" and not orders and len(cycles) == 3:
            self.height_orders += ((2, 1), (2, 3))
        perimeters = [sum(self.d(i, j) for i, j in zip(cycle, cycle[1:] + cycle[:1]))
                      for cycle in cycles]
        self.excess = [perimeter - 4 for perimeter in perimeters]
        self.chord = [
            2 * perimeter - 2 - sum(self.d(i, j) for i, j in combinations(cycle, 2))
            for perimeter, cycle in zip(perimeters, cycles)
        ]
        self.height_sum = [sum(self.h[i] for i in cycle) for cycle in cycles]
        price = {"s12": Q(1, 2), "b12": 0, "g12": len(cycles) - 12, "four": -Q(17, 4)}[mode]
        self.goal = sum(self.excess) - (len(cycles) - 1) * M + price * DELTA
        self.groups = tuple(
            [endpoint] + [i for i in self.sites if self.near[i] == endpoint and i not in marked]
            for endpoint in (self.p, self.q)
        ) + (marked,)
        source = marked[0]
        self.buffer = M - self.h[source] + DELTA + sum(self.d(source, i) for i in marked[1:])
        self.buffer += sum(self.ell[i] for i in self.sites if i not in marked)
        self.cache = {}

    def d(self, i, j):
        return self.distances[min(i, j), max(i, j)] if i != j else Form()

    def mass_row(self, args):
        require(len(args) == self.q + 1 and min(args) >= 0 and sum(args) > 0, "bad masses")
        return (sum(4 * args[i] * args[j] * self.d(i, j) for i, j in self.pairs)
                - sum(args)**2 * (1 + KAPPA))

    def group_row(self, args):
        require(len(args) == self.q + 1 and min(args) >= 0, "bad group masses")
        weights = {}
        for group in self.groups:
            total = sum(args[i] for i in group)
            require(total > 0, "empty mass group")
            weights.update((i, Q(args[i], total)) for i in group)
        p, q, s = self.groups

        def weighted_sum(pairs):
            return sum(weights[i] * weights[j] * self.d(i, j)
                       for i, j in pairs if weights[i] and weights[j])

        return (
            MIN_L * weighted_sum((*combinations(p, 2), *combinations(q, 2)))
            + MAX_L * (weighted_sum(product(p, q)) - 1)
            + weighted_sum(product((*p, *q), s))
            + Q(1, MAX_L) * weighted_sum(combinations(s, 2))
            - 1 - M
        )

    def row(self, code, args, box):
        if code in {"b", "a3", "l3", "rv1", "rv2"}:
            return self.branch_row(code, args, box)
        key = (code, args)
        if key not in self.cache:
            self.cache[key] = self.fixed_row(code, args)
        return self.cache[key]

    def fixed_row(self, code, args):
        if code in {"M", "k", "lo", "cap", "dn", "s"}:
            require(not args, f"unexpected operands for {code}")
            if code == "M":
                return Q(119, 20) * KAPPA + Q(1, 20) - M
            if code == "k":
                require(self.mode != "b12", "small k outside small branch")
                return KAPPA - SMALL_K
            if code == "lo":
                require(self.mode == "b12", "large k outside large branch")
                return SMALL_K - KAPPA
            if code == "cap":
                require(self.mode in {"s12", "g12"}, "cap outside small charge branch")
                return 12 * DELTA - M
            if code == "dn":
                return -DELTA
            require(self.symmetric, "order symmetry does not apply")
            return self.x[1] - self.x[0]
        if code == "m":
            return self.mass_row(args)
        if code == "mp":
            return self.group_row(args)
        if code in {"d", "n", "t"}:
            require(len(args) == (3 if code == "t" else 2) and len(set(args)) == len(args)
                    and all(0 <= i <= self.q for i in args), f"invalid {code} arguments {args}")
            i, j = args[:2]
            if code == "t":
                return self.d(i, j) - self.d(i, args[2]) - self.d(args[2], j)
            return self.d(i, j) - 1 if code == "d" else -self.d(i, j)
        if code in {"w", "dd", "g"}:
            require(len(args) == (2 if code == "g" else 1)
                    and 0 <= args[0] < len(self.excess), f"invalid {code} arguments {args}")
            index = args[0]
            if code == "w":
                return self.chord[index]
            if code == "dd":
                require(self.mode != "b12", "charge row in the large k branch")
                return self.excess[index] + DELTA - M
            z = Q(args[1], 2)
            require(z >= 2, "energy parameter less than two")
            return (2 * self.excess[index] + (z - 2) * self.height_sum[index]
                    - (z + Q(1, 2))**2 * KAPPA - Q(1, 4))
        if code == "r":
            require(args in self.orders, f"unexpected x order {args}")
            i, j = args
            return self.x[j] - self.x[i]
        if code == "hh":
            require(self.mode == "g12" and args in self.height_orders, f"unexpected height order {args}")
            i, j = args
            return self.h[i] - self.h[j]
        if code == "c":
            require(len(args) == 1 and args[0] in self.sites, f"invalid c arguments {args}")
            return self.x[args[0]] - 1
        require(code in {"tr", "o3", "p3"} and len(args) == 2 and args[0] in self.sites,
                f"unknown row {code}, {args}")
        i, j = args
        if code == "tr":
            require(self.mode == "g12" and 1 <= j <= 11, "invalid transfer")
            a = Q(j, 10)
            return a * (self.h[i] - (1 + a) / MIN_L * self.ell[i]) - DELTA
        require(j in self.sites and self.near[i] != self.near[j], f"invalid {code} colors")
        gain = (1 + self.height) / 2 * self.h[j] if code == "o3" else self.height * self.ell[i]
        return self.d(i, j) - 1 + self.t[i] - gain

    def branch_row(self, code, args, box):
        require(len(args) == (4 if code in {"rv1", "rv2"} else 3) and args[0] in self.sites,
                f"bad {code} operands {args}")
        i, j, split = args[:3]
        lower, upper = box[i]
        if code == "b":
            require(0 <= j <= GRID and split in (0, 1), "invalid split bound")
            require(j >= upper if split else j <= lower, f"unjustified split {args}, {box[i]}")
            return self.x[i] - Q(j, GRID) if split else Q(j, GRID) - self.x[i]

        require(j in self.sites and i != j and 0 <= split <= GRID,
                f"bad {code} site or threshold {args}")
        same = self.near[i] == self.near[j]
        level = Q(split, GRID)
        if code == "l3":
            require(same and split <= lower, f"unjustified {code} row {args}, {box[i]}")
            return (self.d(i, j) - self.ell[i] - self.ell[j] + level * self.t[j]
                    + max(0, (level - self.height) / 2) * self.h[j])
        if code == "rv1":
            ceiling = args[3]
            require(split <= lower and upper <= ceiling <= GRID,
                    f"unjustified {code} bounds {args}, {box[i]}")
            high = Q(ceiling, GRID)
            close = min(high, (high + self.height) / 2)
            far = min(1, 1 - (level - self.height) / 2)
            first, second = (close, far) if same else (far, close)
            return self.d(i, self.near[j]) - self.d(i, j) - first * self.t[j] - second * self.ell[j]

        ceiling = args[3] if code == "rv2" else split
        require(not same and upper <= ceiling <= GRID, f"unjustified {code} row {args}, {box[i]}")
        if code == "rv2":
            require(split <= lower, f"invalid {code} lower endpoint {args}, {box[i]}")
        high = Q(ceiling, GRID)
        close = min(high, (high + self.height) / 2)
        if code == "a3":
            return self.d(i, j) - 1 + self.t[i] - close * self.h[j] + (1 - high) * self.t[j]
        return self.d(i, self.far[i]) - self.d(i, j) - (1 + min(high, self.height)) * self.t[j] - close * self.h[j]

    @staticmethod
    def box_bound(remainder):
        result = remainder[None]
        for key, coefficient in remainder.items():
            if key is not None:
                upper = {"k": MAX_K, "delta": 2}.get(key, 1)
                result += upper * max(0, coefficient)
        return result

    def projection_bound(self, remainder):
        source = self.marked[0]
        image = {self.p: self.p, self.q: self.q, **self.near}
        image.update((i, source) for i in self.marked)
        projected = defaultdict(int, ((key, remainder.get(key, 0)) for key in (None, "k", "delta", "M")))
        errors = defaultdict(int)
        for i, j in self.pairs:
            coefficient = remainder.get((i, j), 0)
            if image[i] == j:
                errors[i] += coefficient
            elif image[j] == i:
                errors[j] += coefficient
            else:
                self.d(image[i], image[j]).accumulate(projected, coefficient)
                for site in (i, j):
                    if image[site] != site:
                        errors[site] += abs(coefficient)
        alpha = projected.pop((source, self.p), 0)
        beta = projected.pop((source, self.q), 0)
        opposite = next((i for i in self.marked if self.near[i] != self.near[source]), None)
        if opposite is not None:
            errors[opposite] += abs(alpha - beta)
            alpha = beta = Q(alpha + beta, 2)
        if alpha != beta or alpha < 0:
            return None
        projected[None] += alpha
        projected["M"] += alpha
        return self.box_bound(projected) + sum(max(0, value) for value in errors.values())

    def implied_box(self, box):
        bounds = list(box)
        orders = self.orders + (((0, 1),) if self.symmetric else ())
        for _ in orders:
            for i, j in orders:
                low_i, high_i = bounds[i]
                low_j, high_j = bounds[j]
                bounds[i] = (max(low_i, low_j), high_i)
                bounds[j] = (low_j, min(high_j, high_i))
        return bounds

    def leaf(self, records, box):
        remainder = defaultdict(int)
        self.goal.accumulate(remainder, SCALE)
        for record in records:
            require(type(record) is list and len(record) >= 2, "invalid weighted row")
            weight, code, *args = record
            require(type(weight) is int and weight > 0 and type(code) is str
                    and all(type(arg) is int for arg in args), "invalid multiplier or row operands")
            self.row(code, tuple(args), box).accumulate(remainder, -weight)
        upper = self.box_bound(remainder)
        if upper <= 0:
            return "box"
        projection = self.projection_bound(remainder)
        if projection is not None and projection <= 0:
            return "projection"
        self.buffer.accumulate(remainder, SCALE // GRID)
        buffered = self.box_bound(remainder)
        require(buffered <= 0, f"positive remainder: box {upper}, projection {projection}, buffered {buffered}")
        return "box with buffer"

    def tree(self, root):
        pending = [(root, ((0, GRID),) * len(self.sites))]
        while pending:
            node, box = pending.pop()
            require(type(node) is list and node, "invalid tree node")
            if type(node[0]) is list:
                yield self.leaf(node, self.implied_box(box))
                continue
            require(len(node) == 4, "invalid branch")
            site, threshold, low_branch, high_branch = node
            require(type(site) is int and site in self.sites, "invalid split site")
            lower, upper = box[site]
            require(type(threshold) is int and lower < threshold < upper, "invalid split threshold")
            for subtree, interval in ((low_branch, (lower, threshold)), (high_branch, (threshold, upper))):
                pending.append((subtree, box[:site] + (interval,) + box[site + 1:]))


def verify(filename, models):
    data = read_certificate(f"070-piec-ulamki/{filename}.json.gz")
    require(data.keys() == models.keys(), f"{filename}: root set differs from geometric cases")
    results = Counter()
    for key, (mode, description) in models.items():
        try:
            results.update(PriceModel(mode, description).tree(data[key]))
        except ValueError as exc:
            raise ValueError(f"{filename}/{key}: {exc}") from exc
    print(f"070/{filename}: {len(models)} trees, {results.total()} exact witnesses ({dict(results)})")
    return results


def main():
    triple_models = {f"{mode}_{case}": (mode, triple(case))
                     for mode, case in product(("s12", "b12"), TRIPLES)}
    greedy_models = {f"g12_{case}": ("g12", greedy(case)) for case in GREEDY}
    results = verify("wagi", triple_models | greedy_models)
    results.update(verify("cztery", {case: ("four", four(case)) for case in FOUR}))
    expected = {"box": 426, "box with buffer": 11, "projection": 31}
    require(results == expected, f"070: unexpected witness counts {dict(results)}")


if __name__ == "__main__":
    main()
