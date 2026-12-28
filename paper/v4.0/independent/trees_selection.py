"""Rebuild the indexed rows for the nine-cycle 043 certificates."""

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cache
from itertools import product

from trees_blocking import Form, require


HALF = Q(1, 2)
L = Q(7, 2)
Z_GRID = tuple(map(Q, ("2.6", "2.9", "3.2", L, "3.6", 4, "4.5", 5, 6, 7, 9)))
PROPORTIONS = (Q(1, 4), HALF, Q(3, 4))
W_GRID = (Q(0), Q(3, 20), Q(3, 10))
COMPLEMENTED = {"dd": (0, 3, 29, 31), "dj": (0, 29, 31),
                "dy": (0, 29, 31), "dy1": (0, 31)}
THIRD_MASS_GRID = (
    ("0", "0", "0"), ("1.6", ".4", ".7"), (".8", ".3", ".8"),
    (".5", ".3", ".4"), ("1", ".3", "1"), ("1.5", ".4", "1.2"),
    ("1.25", "0", ".8"), (".3", ".3", "1"), (".4", ".4", "1.5"),
    (".7", ".7", ".5"), (".9", ".6", "1.4"), ("1.5", "0", "0"),
    ("1", "0", "0"), (".75", "0", ".5"),
)


def variable(index):
    return Form(((index, 1),))


@dataclass(frozen=True)
class Site:
    height: Form
    length: Form

    @property
    def shortfall(self):
        return self.length - self.height


@dataclass(frozen=True)
class Neighbour:
    site: Site
    correction: Form


@dataclass(frozen=True)
class Pair:
    index: int
    first: Site
    second: Site
    loss: Form
    left: Neighbour
    right: Neighbour
    excess: Form
    signed_neighbours: bool

    def oriented(self):
        i = self.index
        yield i, i + 1, self.left
        yield i + 1, i, self.right


def witness_objective_minimum(z, height, start, end, subtract_height):
    beta = (z - 2) * (1 - height)
    values = []
    for step in range(start, end):
        low, high = Q(step, 1000), Q(step + 1, 1000)
        alpha = min(beta, (z - 2) * max(0, 2 * low - subtract_height))
        gap = HALF - high
        first = min(high, max(0, gap - alpha / 2))
        second = max(0, gap - first - beta / 2)
        values.append(max(0, gap - first - second)**2 + alpha * first + beta * second)
    return min(values)


def transfer_cost(z, mass):
    return mass * (1 + mass + (1 - 2 * (1 + mass) / z)**2 / 8)


def neighbour_bound(site, length_upper):
    return length_upper * site.height - max(0, 1 - 2 * length_upper) * site.shortfall


class SelectionModel:
    """Translate the supplement's equations into the on-disk row sequence."""

    def __init__(self, mode, start, end, height):
        self.mode = mode
        self.height = height
        self.length_upper = (1 + height) / 2
        self.anchor_lower = Q(start, 1000)
        self.delta, self.kappa = variable(32), variable(33)
        self.m = self.bound(L)
        self.z_deltas = {z: self.delta + self.bound(z) - self.m for z in Z_GRID}
        self.sites = tuple(Site(variable(i), variable(i + 4)) for i in range(4))
        self.edges = self.make_pairs()
        self.anchor_data = []
        self.blockers = ()
        if mode == "dy1":
            first = self.edges[0]
            self.witness = 2
            self.blockers = ((first.left.site, variable(22)),
                             (first.right.site, variable(23)))
        elif mode != "dd":
            primary, self.witness = (2, 3) if mode == "dj" else (3, 2)
            self.primary_blocker = primary
            self.blockers = ((self.sites[primary], variable(24)),
                             (Site(variable(22), variable(23)), variable(25)))
        last_cycle = self.m - self.delta if mode == "dy1" else variable(29)
        self.objective = (variable(31) + variable(30) + last_cycle
                          - 2 * self.m - 6 * self.delta)
        self.initial_rows = tuple(self.root_rows(start, end))
        self.cached_pair_rows = cache(self.pair_box_rows)
        self.cached_third_rows = cache(self.dd_third_rows)

    def bound(self, z):
        return (z + 1 + Q(1, 4) / z) * self.kappa + Q(1, 4) / z

    def make_pairs(self):
        pairs = []
        for i in range(3 if self.mode == "dd" else 2):
            slot = 8 + 7 * i
            signed = self.mode == "dy1" and i == 0
            neighbours = []
            for shift in range(2):
                length_index = slot + 3 + 2 * shift
                site = Site(variable(length_index + 1), variable(length_index))
                correction = variable(slot + 1 + shift)
                neighbours.append(Neighbour(site, correction - site.length if signed else correction))
            left = pairs[-1].right if i and self.mode != "dy1" else neighbours[0]
            pairs.append(Pair(i, self.sites[i], self.sites[i + 1], variable(slot),
                              left, neighbours[1], variable(31 - i), signed))
        return tuple(pairs)

    def root_rows(self, start, end):
        yield 9 * self.delta - self.m
        yield self.kappa - Q(66, 1000)
        yield self.m - Q(372, 1000)
        yield Q(226, 1000) - self.m if self.height == Q(330, 1000) else self.m - self.height
        h = tuple(site.height for site in self.sites)
        yield h[1] - h[0]
        if self.mode == "dd":
            yield h[2] - h[1]
            yield h[2] - h[3]
        yield from self.witness_width_rows(start, end)
        for site in self.sites:
            yield from self.site_rows(site)
        for pair in self.edges:
            yield from self.pair_rows(pair)
        if self.mode in {"dj", "dy"}:
            yield from self.blocked_cycle_rows()

    def witness_width_rows(self, start, end):
        h = self.height
        for z, excess_slack in self.z_deltas.items():
            yield -excess_slack
            if 2 * self.anchor_lower > h:
                mass = (z - 2) * min(3 * (2 * self.anchor_lower - h) / 8, (1 - h) / 4)
                allowance = (z / mass + 8 / (3 * (z - 2))) * excess_slack
                upper = tuple((1 + mass) * site.length - z * site.height + allowance
                              for site in self.sites)
                self.anchor_data.append((z, mass, allowance, upper))
                yield from (-term for term in upper)
            if end < 500:
                yield witness_objective_minimum(z, h, start, end, h) - z * excess_slack
                bound = Q(455, 1000) if h == Q(330, 1000) else Q(11, 9) * h
                yield (witness_objective_minimum(z, h, start, end, 0) - z * excess_slack
                       - (z - 2) * bound / 8 * (self.m + 2 * self.delta))

    def site_rows(self, site):
        h, ell, shortfall = site.height, site.length, site.shortfall
        yield -shortfall
        yield 2 * shortfall + h - 1
        yield h - self.height
        for z, excess_slack in self.z_deltas.items():
            yield h - self.bound(z)
            for fraction in (*PROPORTIONS, 1):
                mass = (z - 2) * fraction / 2
                yield mass * (h - (1 + mass) / z * ell) - excess_slack

    def pair_slack(self, pair, z, shift):
        height_sum = pair.first.height + pair.second.height
        length_sum = pair.first.length + pair.second.length
        return ((z + HALF)**2 * self.kappa + Q(1, 4) + pair.loss - z * height_sum
                - shift * (1 - 2 * length_sum + height_sum) + shift**2)

    def pair_rows(self, pair):
        if pair.signed_neighbours:
            for neighbour, edge_loss in self.blockers:
                yield from self.block_bounds(neighbour, self.sites[self.witness], edge_loss)
        excess_upper = (pair.first.height + pair.second.height - pair.loss
                        + pair.left.correction + pair.right.correction)
        if pair.signed_neighbours:
            excess_upper -= sum(loss for _, loss in self.blockers)
        yield pair.excess + self.delta - self.m
        yield pair.excess - excess_upper
        yield pair.loss - 2 * pair.first.length
        yield pair.loss - 2 * pair.second.length
        yield pair.left.correction - pair.first.shortfall
        yield pair.right.correction - pair.second.shortfall
        for neighbour in (pair.left, pair.right):
            yield from self.site_rows(neighbour.site)
            upper = neighbour.correction - self.length_upper * neighbour.site.height
            yield upper
            if not pair.signed_neighbours:
                yield upper + self.missing_edge(neighbour.site)
        yield from self.double_mass_rows(pair)
        yield from self.asymmetric_mass_rows(pair)
        for z, shift in product(Z_GRID[:9], map(Q, ("-.2", "-.1", "0", ".1", ".2", ".3", ".4"))):
            yield -self.pair_slack(pair, z, shift)
        neighbours = (pair.left, pair.right)
        if pair.signed_neighbours:
            neighbours += (self.edges[1].left,)
        for neighbour, mass, shift in product(neighbours, map(Q, (".6", "1.1", "1.6")), W_GRID):
            gain = mass * ((L - 1 - shift) * neighbour.site.height + neighbour.correction
                           + (2 * shift - mass) * neighbour.site.length)
            yield gain - self.pair_slack(pair, L, shift)

    def double_mass_rows(self, pair):
        for z, proportion in product(Z_GRID, PROPORTIONS):
            total = (z - 2) / 2
            first, second = proportion * total, (1 - proportion) * total
            gain = first * pair.first.height + second * pair.second.height
            cost = (transfer_cost(z, first) * pair.first.length
                    + transfer_cost(z, second) * pair.second.length
                    + first * second * pair.loss)
            yield gain - cost / z - self.z_deltas[z]

    def asymmetric_mass_rows(self, pair):
        for left, base, shift in product(map(Q, ("1", "1.1", ".9", ".7", "1.3")),
                                         map(Q, ("3", "3.5", "4", "4.5")),
                                         map(Q, (".15", ".25", ".35", ".45", ".55", ".65"))):
            right = 2 - left
            height_sum = left * pair.first.height + right * pair.second.height
            lengths = (left * (2 * shift - left) * pair.first.length
                       + right * (2 * shift - right) * pair.second.length)
            yield ((base - shift) * height_sum + lengths - left * right * pair.loss
                   - base**2 * self.kappa - shift**2)

    def missing_edge(self, site):
        return (1 - self.height) * site.length - site.height

    def block_bounds(self, site, middle, loss):
        yield self.missing_edge(site) - loss
        yield self.missing_edge(middle) - loss
        yield site.shortfall - self.length_upper * middle.height - loss
        yield middle.shortfall - self.length_upper * site.height - loss

    def blocked_cycle_rows(self):
        _, (additional, _) = self.blockers
        yield from self.site_rows(additional)
        excess = variable(29)
        yield excess + self.delta - self.m
        middle = self.sites[self.witness]
        loss_between = 2 * variable(26)
        for site, loss in self.blockers:
            yield loss_between - 2 * site.length
            yield from self.block_bounds(site, middle, loss)
        height_sum = sum(site.height for site, _ in self.blockers)
        length_sum = sum(site.length for site, _ in self.blockers)
        chord_losses = sum(loss for _, loss in self.blockers)
        factor = 1 - self.length_upper
        for gap in (middle.height + factor * height_sum + chord_losses,
                    HALF * middle.height + factor * length_sum,
                    (1 - self.height) * middle.length + factor * height_sum):
            yield (L - 2) * gap + L * (excess - self.m)
        for first, second, shift in (tuple(map(Q, masses)) for masses in THIRD_MASS_GRID):
            total = first + second
            gain = (shift * (1 - total / L) * middle.height
                    + shift * (total - 1 - shift) / L * middle.length
                    - first * second / L * loss_between)
            sharper = Form()
            for moved, (site, loss) in zip((first, second), self.blockers):
                height_factor = moved * (1 - (1 + shift) / L) - self.length_upper * (1 - moved / L)
                gain += (height_factor * site.height + moved * (shift - moved) / L * site.length
                         + (1 - moved * shift / L) * loss)
                beta = min(moved, self.length_upper * (L - 1 - shift), L - moved)
                sharper += beta / L * (site.height - self.height * site.shortfall)
            yield gain + excess - self.m
            yield gain + sharper + excess - self.m

    def product_lower_bounds(self, site, other, own, opposite):
        low, high = own
        other_low, other_high = opposite
        above_low = site.length - low
        deficit_term = 2 * self.delta / (L - 2)
        return (
            low * other.shortfall + max(0, other_low - self.height) * above_low,
            low * other.shortfall + other_low / 2 * above_low - (high - low) * deficit_term,
            high * other.shortfall - other_high * (high - site.length),
        )

    def pair_box_rows(self, pair, first_interval, second_interval):
        rows = []
        first_terms = self.product_lower_bounds(pair.first, pair.second, first_interval, second_interval)
        second_terms = self.product_lower_bounds(pair.second, pair.first, second_interval, first_interval)
        rows.extend(left + right - pair.loss for left, right in product(first_terms, second_terms))
        intervals = {pair.index: first_interval, pair.index + 1: second_interval}
        for i, j, neighbour in pair.oriented():
            low, high = intervals[i]
            _, other_high = intervals[j]
            for z, shift, mass in product((Q(3), L), W_GRID, map(Q, ("1.35", "1.65"))):
                gain = self.neighbour_gain(neighbour, z, shift, mass, other_high)
                rows.append(gain - self.pair_slack(pair, z, shift))
            correction_limit = neighbour.correction - neighbour_bound(neighbour.site, high)
            rows.append(correction_limit)
            if not pair.signed_neighbours:
                rows.append(correction_limit + self.missing_edge(neighbour.site))
            for _, _, _, upper in self.anchor_data:
                pivot = 1 - self.anchor_lower + self.height / 2
                rows.append(low * (2 * self.sites[j].length - upper[j])
                            - other_high * upper[i] - pivot * pair.loss)
        return tuple(rows)

    def neighbour_gain(self, neighbour, z, shift, mass, opposite_upper):
        site = neighbour.site
        return mass * ((z - shift - opposite_upper) * site.height + neighbour.correction
                       + (2 * shift - mass) * site.length - self.height * site.shortfall)

    def dd_third_rows(self, pair, position, difference_upper, loss_scale):
        other = self.sites[position]
        pair_lengths = pair.first.length + pair.second.length
        rows = []
        for z, shift, mass in product((Q(3), L), (Q(0), Q(3, 20)), map(Q, (".2", ".45"))):
            gain = ((z + shift) * other.height + (1 - 2 * shift - mass) * other.length
                    - pair_lengths - difference_upper - loss_scale * pair.loss)
            rows.append(mass * gain - self.pair_slack(pair, z, shift))
        return tuple(rows)

    def localized_rows(self, box):
        for pair in self.edges:
            i = pair.index
            yield from self.cached_pair_rows(pair, box[i], box[i + 1])
        if self.mode == "dd":
            for pair in self.edges:
                i = pair.index
                (low_a, high_a), (low_b, high_b) = box[i:i + 2]
                lower = max(low_a, low_b)
                if lower > 0:
                    spread = max(high_a - low_b, high_b - low_a)
                    for j, (_, upper) in enumerate(box):
                        if j not in (i, i + 1):
                            yield from self.cached_third_rows(pair, j, spread, upper / lower)
        else:
            y = self.witness
            middle = self.sites[y]
            for neighbour, edge_loss in self.blockers:
                yield middle.shortfall - neighbour_bound(neighbour, box[y][1]) - edge_loss
            if self.mode != "dy1":
                j = self.primary_blocker
                neighbour, edge_loss = self.blockers[0]
                yield neighbour.shortfall - neighbour_bound(middle, box[j][1]) - edge_loss
        for site, (lower, upper) in zip(self.sites, box):
            yield site.length - upper
            yield lower - site.length
        for pair in self.edges:
            i = pair.index
            (low_a, high_a), (low_b, high_b) = box[i:i + 2]
            lower = low_a * pair.second.height + low_b * pair.first.height
            for z, mass, allowance, _ in self.anchor_data:
                pivot = 1 - self.anchor_lower + self.height / 2 + mass
                yield (z - mass) * lower - (high_a + high_b) * allowance - pivot * pair.loss
        if self.mode in {"dj", "dy1"}:
            yield from self.two_transfer_rows(box)

    def two_transfer_rows(self, box):
        first, second = self.edges
        site = self.sites[2]
        neighbours = ((first.left, 1), (first.right, 0))
        if self.mode == "dy1":
            neighbours += ((second.left, 0),)
        shift_grid = tuple(map(Q, (".1", ".15", ".2")))
        mass_grid = tuple(map(Q, (".65", "1.05")))
        neighbour_mass = Q(3, 2)
        for z, shift, mass in product((Q(3), L), shift_grid, mass_grid):
            gain = mass * ((z + shift) * site.height - (1 + 2 * shift + mass) * site.length - second.loss)
            slack = self.pair_slack(first, z, shift)
            for neighbour, opposite in neighbours:
                mixed = mass * neighbour_mass * box[2][1] * neighbour.site.length
                yield (gain - slack - mixed
                       + self.neighbour_gain(neighbour, z, shift, neighbour_mass, box[opposite][1]))

    def verify_dual(self, entries, box):
        rows = self.initial_rows + tuple(self.localized_rows(box))
        residual = defaultdict(int)
        self.objective.accumulate(residual, 10**11)
        for index, weight in entries:
            require(index < len(rows), f"043 row {index} outside catalog of {len(rows)} rows")
            rows[index].accumulate(residual, -weight)
        if self.support_box(residual) <= 0:
            return "box"
        for index in COMPLEMENTED[self.mode]:
            coefficient = residual[index]
            self.m.accumulate(residual, coefficient)
            residual[index] = -coefficient
        upper = self.support_box(residual)
        require(upper <= 0, f"043 positive remainder bound {upper}; box {box}")
        return "box after substitution"

    @staticmethod
    def support_box(residual):
        return residual[None] + 2 * sum(max(0, residual[i]) for i in range(34))

    def clear_cache(self):
        self.cached_pair_rows.cache_clear()
        self.cached_third_rows.cache_clear()
