"""Case geometry and targets from Supplement C, Section 4."""

from fractions import Fraction as Q
from itertools import product

from trees_blocking import BlockingModel, CASES, DELTA, cycle_vertices, require


THREE_PENTAGONS = ("triangle", "three", "threea", "threeb", *CASES)
ONE_WITNESS = ("j_0", "j_1", "y_0")
GROUP_BALANCE = {
    "j": -1, "y": -1, "jj": -5, "plain": 5, "A": 3, "B": 3,
    "l": 0, "lr": 0, "lA": -4, "lB": -4, "lC": -2,
}


def ordered_edge(a, b, flip):
    return (b, a) if flip == "1" else (a, b)


class PathLayout:
    """Assign the serialized site numbers in cycle and position order."""

    def __init__(self, length, witnesses):
        self.colors = dict.fromkeys(range(length + 1), 0)
        self.cycles = []
        for i in range(length):
            left = self.site(1)
            center = witnesses[i] if i in witnesses else self.site(0)
            self.cycles.append((i, left, center, self.site(1), i + 1))

    def site(self, color):
        index = len(self.colors)
        self.colors[index] = color
        return index

    def external(self, position, vertex, other=None):
        slots = {1: vertex, 3: other} if position == "j" else {2: vertex}
        terminal_color = 1 if position == "j" else 0
        cycle = tuple(slots[i] if slots.get(i) is not None else self.site(terminal_color ^ (i % 2))
                      for i in range(5))
        self.cycles.append(cycle)
        return cycle[0], cycle[-1]

    def validate_witnesses(self, endpoints, charged):
        for site in endpoints:
            retained = any(site in cycle[1:4] for cycle in self.cycles)
            require(retained == (site not in charged), f"incorrect witness at endpoint {site}")


def plain_model(t, cycles, colors, orders, *, half=False, symmetry=False, special=None):
    model = BlockingModel.__new__(BlockingModel)
    if special is None:
        special = tuple(upper for upper, _ in orders)
    model.configure(t, cycles, colors, orders, special, symmetry=symmetry, half=half)
    return model


def three_pentagons(case, t):
    if case == "triangle":
        cycles = ((0, 3, 4, 5, 1), (1, 6, 7, 8, 2), (2, 9, 10, 11, 0))
        return plain_model(t, cycles, BlockingModel.cycle_colors(cycles, (0, 0, 0)),
                           ((0, 1), (1, 2)), special=(0,))
    if case in {"three", "threea", "threeb"}:
        # The archive numbers the unused central site in the second or third cycle as 9.
        center = (9, 0) if case == "three" else (0, 9)
        cycles = ((0, 4, 3, 5, 1), (1, 6, center[0], 7, 2), (2, 8, center[1], 10, 3))
        order = ordered_edge(1, 2, "1" if case == "threeb" else "0")
        return plain_model(t, cycles, BlockingModel.cycle_colors(cycles, (0, 0, 0)), (order,))
    cycles = cycle_vertices(case)
    name, flags = case.split("_")
    colors = BlockingModel.cycle_colors(cycles, (0, int(name[0] == "j"), int(name in {"jj0", "jj1"})))
    orders = [ordered_edge(cycle[0], cycle[-1], flag) for cycle, flag in zip(cycles[1:], flags, strict=True)]
    return plain_model(t, cycles, colors, orders, symmetry=case in {"jj0_00", "jj0_11", "yy0_00"})


def three_edge_cases(t):
    cases = {"inner0", "head0", "head1", "joint0", "joint1"}
    external = ("j0", "j1", "y0") if t <= 5 else ("",)
    cases.update(f"{case}{order}{tail}" for case, order, tail in
                 product(("middle", "far"), ("0", "1"), external))
    if t >= 6:
        cases.add("dual0")
    if t == 5:
        for left, right in product(external, repeat=2):
            if left[0] == right[0]:
                cases.add(f"outer0{left}{right}")
            elif left[0] < right[0]:
                cases.update({f"outer0{left}{right}", f"outer1{left}{right}"})
    return cases


def witness_fee(model, site):
    height_cost = Q(7, 20) if model.t <= 7 else Q(1, 4)
    return model.shortfall[site] / 2 + height_cost * model.h[site]


def charge_omitted_witnesses(model, sites):
    require(len(model.excess) + len(sites) <= model.t, "omitted witnesses exceed the cycle budget")
    model.target += len(sites) * DELTA - sum(witness_fee(model, site) for site in sites)
    return model


def three_edge_path(case, t):
    kind = case.rstrip("01jy")
    letters = case[len(kind):]
    internal_witnesses = {
        "inner": {0: 3, 2: 0}, "head": {0: 3, 1: 0}, "far": {2: 0},
        "middle": {1: 0}, "joint": {}, "outer": {}, "dual": {},
    }
    layout = PathLayout(3, internal_witnesses[kind])
    orders = [ordered_edge(1, 2, "0" if kind == "joint" else letters[0])]
    charged = ()
    if kind == "joint":
        orders.append(ordered_edge(*layout.external("j", 0, 3), letters[0]))
    elif kind == "dual":
        charged = (0, 3)
    elif kind in {"middle", "far"}:
        if t <= 5:
            orders.append(ordered_edge(*layout.external(letters[1], 3), letters[2]))
        else:
            charged = (3,)
    elif kind == "outer":
        for endpoint, position, flip in ((0, letters[1], letters[2]), (3, letters[3], letters[4])):
            orders.append(ordered_edge(*layout.external(position, endpoint), flip))
    layout.validate_witnesses((0, 3), charged)
    model = plain_model(t, layout.cycles, layout.colors, orders)
    return charge_omitted_witnesses(model, charged)


def one_witness(case, t):
    position, flip = case.split("_")
    cycles = ((0, 2, 3, 4, 1),)
    model = plain_model(t, cycles, BlockingModel.cycle_colors(cycles, (0,)),
                        (ordered_edge(0, 1, flip),))
    model.target = model.excess[0] + witness_fee(model, 2 if position == "j" else 3) - model.m
    return model


def group_cases(t):
    require(t in (8, 9), f"invalid group parameter {t}")
    one_order = {"y", "jj", "plain", "A"}
    return {f"{kind}_{flip}" for kind in GROUP_BALANCE
            for flip in (("0",) if kind in one_order else ("0", "1"))}


def group_price(model, site, prime=False):
    shortfall, height = (1, Q(1, 10)) if prime else (Q(7, 10), Q(1, 4))
    return shortfall * model.shortfall[site] + height * model.h[site]


def split_group(case, t):
    kind, flip = case.split("_")
    external = kind in {"j", "jj", "y"}
    end = kind.startswith("l")
    if external:
        cycles, extras, halves = ((0, 2, 3, 4, 1),), (), ()
    elif end:
        cycles = ((0, 4, 3, 5, 1), (0, 7, 6, 8, 2))
        extras, halves = ((9, 0), (10, 1)), ((1, 10, 9),)
    else:
        cycles = ((0, 3, 2, 4, 1),)
        extras, halves = ((5, 0), (6, 1), (7, 0), (8, 1)), ((0, 6, 5), (1, 8, 7))
    colors = BlockingModel.cycle_colors(cycles, (0,) * len(cycles))
    colors.update(extras)
    model = plain_model(t, cycles, colors, (ordered_edge(0, 1, flip),), half=True)
    target = sum(model.excess) - (1 if external else 2) * model.m + Q(GROUP_BALANCE[kind], 10) * DELTA
    for endpoint, adjacent, middle in halves:
        target += (model.distance(endpoint, adjacent) + model.distance(adjacent, middle)
                   + model.ell[endpoint] - 2)
    if external:
        target += group_price(model, 3 if kind == "y" else 2)
        if kind == "jj":
            target += group_price(model, 4, prime=True)
    elif end:
        target -= group_price(model, 2, prime=kind == "lr")
        if kind in {"lA", "lB", "lC"}:
            site, share = {"lA": (3, 1), "lB": (6, 1), "lC": (9, Q(1, 2))}[kind]
            target += share * group_price(model, site)
    elif kind in {"A", "B"}:
        site, share = (2, 1) if kind == "A" else (5, Q(1, 2))
        target += share * group_price(model, site)
    model.target = target
    return model


def check_group_balance():
    # Each entry records which cycle numbers contribute to a group, with split cycles counted half.
    groups = ({0: 1, 1: 1, 2: Q(1, 2)}, {2: Q(1, 2), 3: 1, 4: Q(1, 2)},
              {4: Q(1, 2), 5: 1, 6: 1})
    scenarios = 0
    for t in (8, 9):
        for external_kinds in (("jj",), ("j", "j")):
            if 7 + len(external_kinds) <= t:
                total = GROUP_BALANCE["plain"] + sum(GROUP_BALANCE[kind] for kind in external_kinds)
                require(total >= 0, "negative balance with two external witnesses")
                scenarios += 1
        for witness in range(1, 7):
            contributions = [g.get(witness, 0) for g in groups]
            require(sum(contributions) == 1, "incorrect allocation of a witness")
            end_kinds = {0: "l", Q(1, 2): "lC", 1: "lA"}
            middle_kinds = {0: "plain", Q(1, 2): "B", 1: "A"}
            require(GROUP_BALANCE["lA"] == GROUP_BALANCE["lB"], "end charges differ")
            kinds = [end_kinds[contributions[0]], middle_kinds[contributions[1]], end_kinds[contributions[2]]]
            total = GROUP_BALANCE["j"] + sum(GROUP_BALANCE[kind] for kind in kinds)
            require(total >= 0, "negative balance with one external witness")
            scenarios += 1
    return scenarios


def five_edge_cases(t):
    if t == 5:
        return {f"{i}{j}{a}{b}" for i, j, a, b in product(range(1, 5), range(4), range(2), range(2))
                if i != j and (i, j, a, b) <= (4 - j, 4 - i, 1 - b, 1 - a)}
    witnesses = ("1E", "2E", "3E", "4E", "JJ")
    cases = {f"{kind}{a}{b}" for kind, a, b in product(witnesses, range(2), range(2))}
    if t >= 7:
        cases.update({"EE00", "EE01", "EE10"})
    return cases


def five_edge_path(case, t):
    left, right, flip_a, flip_b = case
    endpoints = dict(zip((0, 5), (left, right)))
    layout = PathLayout(5, {int(kind): site for site, kind in endpoints.items() if kind.isdecimal()})
    orders = [ordered_edge(1, 2, flip_a), ordered_edge(3, 4, flip_b)]
    if left == "J":
        orders.append(layout.external("j", 0, 5))
    charged = tuple(site for site, kind in endpoints.items() if kind == "E")
    layout.validate_witnesses((0, 5), charged)
    return charge_omitted_witnesses(plain_model(t, layout.cycles, layout.colors, orders), charged)
