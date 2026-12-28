"""Build the affine rows indexed by the 060 and 064 dual certificates."""

from fractions import Fraction as Q
from functools import cache
from itertools import product

from trees_blocking import require
from trees_selection import (
    HALF, PROPORTIONS, THIRD_MASS_GRID, W_GRID, SelectionModel, Site,
    transfer_cost, variable,
)


Z_VALUES = tuple(map(Q, ("2.6", "2.9", "3.1", "3.3", "3.5", 4, "4.5", 5, 6, 7, 9)))
POINT_SHARES = (*PROPORTIONS, Q(1))
SHIFTS = tuple(Q(i, 10) for i in range(-2, 5))
NEIGHBOUR_MASSES = tuple(map(Q, (".6", "1.1", "1.6")))
A0 = Q(".330")
LOW_HEIGHT = Q(".2")
INTERVALS = {
    9: (Q("3.4"), Q("3.5"), Q(".236")),
    11: (Q("3.25"), Q("3.4"), Q(".236")),
    17: (Q(3), Q("3.25"), Q(".236")),
    6: (Q(11, 3), Q(19, 5), Q(".253")),
    7: (Q("3.5"), Q(11, 3), Q(".246")),
}


def perimeter_excess(z):
    return 1 / (2 * z) - 3 / (4 * z**2)


def diameter_bound(z, k):
    return (z + 1) * k + (1 + k) / (4 * z)


def loss_at(z, k):
    return (z - 3) * (k - (1 + k) / (4 * z**2))


def check_constants():
    for n, (a, b, h) in INTERVALS.items():
        s = 1 / Q(3) - 1 / (2 * b)
        k = s**2 / (1 - s**2)
        m = diameter_bound(b, k)
        loss = loss_at(b, k)
        require(b == 3 + Q(4, n - 1), f"non-covering L interval for {n}")
        require(s / (1 - s) < h and perimeter_excess(b) <= perimeter_excess(a), "range bounds")
        if n >= 9:
            require(k < Q(".038") and m < Q(".245") and loss < Q(".0083"), "060 root bounds")
            z = b
            f_upper = Q(".170")
        else:
            require(k < Q(".045") and m < Q(".300") and loss < Q(".030"), "064 root bounds")
            z = Q(3)
            m = diameter_bound(z, k)
            loss = (1 + k) * (Q(1, 12) - perimeter_excess(b))
            f_upper = Q(".110")
        require(z * loss < f_upper**2 and (1 - h) > 2 * f_upper, "anchor size")
        require(z * loss + (m + 2 * loss)**2 / 8 < Q(".2")**2, "anchor comparison")
        require(Q(".6") - h > 2 * f_upper and HALF - f_upper >= A0, "anchor lower bound")
        for height in (LOW_HEIGHT, h):
            require(0 < 3 * (2 * A0 - height) / 8 <= (1 - height) / 4,
                    "invalid mass in distance comparison")


class TangentRows(SelectionModel):
    """Reuse the fixed-parameter geometric formulas with real-parameter rows."""

    def __init__(self, mode, n, height, include_two_transfers=True):
        self.mode = mode
        self.n = n
        self.height = height
        self.a, self.b, _ = INTERVALS[n]
        self.length_upper = (1 + height) / 2
        self.anchor_lower = A0
        self.include_two_transfers = include_two_transfers
        self.delta, self.kappa, self.m = (variable(i) for i in (32, 33, 35))
        self.z_deltas = {z: self.delta + self.bound(z) - self.m for z in Z_VALUES}
        self.sites = tuple(Site(variable(i), variable(i + 4)) for i in range(4))
        self.edges = self.make_pairs()
        self.blockers = ()
        if mode == "dy1":
            self.witness = 2
            edge = self.edges[0]
            self.blockers = ((edge.left.site, variable(22)), (edge.right.site, variable(23)))
        elif mode != "dd":
            self.primary_blocker, self.witness = (2, 3) if mode == "dj" else (3, 2)
            self.blockers = ((self.sites[self.primary_blocker], variable(24)),
                             (Site(variable(22), variable(23)), variable(25)))
        self.anchor_data = []
        last_cycle = self.m - self.delta if mode == "dy1" else variable(29)
        self.objective = (variable(31) + variable(30) + last_cycle
                          - 2 * self.m - (n - 3) * self.delta)
        self.initial_rows = tuple(self.root_rows())
        self.cached_pair_rows = cache(self.pair_box_rows)
        self.cached_third_rows = cache(self.dd_third_rows)

    def range_rows(self):
        a, b = self.a, self.b
        k, m, loss = self.kappa, self.m, self.delta
        b_min = self.height == LOW_HEIGHT
        split = m - LOW_HEIGHT if b_min else LOW_HEIGHT - m
        kb = 1 / (4 * b**2 - 1)
        m_lower = 1 / (2 * b - 1) + (a + 1 + 1 / (4 * a)) * (k - kb) - m
        m_upper = m - self.bound(b)
        excess = m - loss - 4 * k
        loss_upper = loss - loss_at(b, k)
        loss_lower = loss_at(a, k) - loss
        yield self.n * loss - m
        if self.n >= 9:
            yield k - Q(".038")
            yield split
            yield from (m_lower, m_upper, kb - k, m - Q(".245"), Q(".165") - m)
            yield from (loss - Q(".0083"), loss_upper, loss_lower)
            yield excess - (1 + k) / 12
            yield Q(4, 49) * (1 + k) - excess
        else:
            yield from (k - Q(".045"), m - Q(".300"), loss - Q(".030"))
            yield from (m_lower, m_upper, kb - k, loss_upper, loss_lower)
            yield excess - perimeter_excess(a) * (1 + k)
            yield perimeter_excess(b) * (1 + k) - excess
            yield split
            if self.mode == "dj" and self.n == 6:
                yield from self.extra_block_rows()

    def root_rows(self):
        yield from self.range_rows()
        h = tuple(point.height for point in self.sites)
        yield h[1] - h[0]
        if self.mode == "dd":
            yield from (h[2] - h[1], h[2] - h[3])
        for z, loss in self.z_deltas.items():
            yield -loss
            mass = min(3 * (2 * A0 - self.height) / 8, (1 - self.height) / 4) * (z - 2)
            yield from self.anchor_rows(z, mass, (z / mass + 8 / (3 * (z - 2))) * loss)
        mass = 3 * (2 * A0 - self.height) * (self.a - 2) / 8
        yield from self.anchor_rows(self.a, mass, (self.b / mass + 8 / (3 * (self.a - 2))) * self.delta)
        for site in self.sites:
            yield from self.site_rows(site)
        for pair in self.edges:
            yield from self.pair_rows(pair)
        if self.mode in {"dj", "dy"}:
            yield from self.blocked_cycle_rows()

    def anchor_rows(self, scale, mass, allowance):
        bounds = tuple((1 + mass) * point.length - scale * point.height + allowance
                       for point in self.sites)
        self.anchor_data.append((scale, mass, allowance, bounds))
        yield from (-bound for bound in bounds)

    def site_rows(self, site):
        h, ell, t = site.height, site.length, site.shortfall
        yield from (-t, 2 * t + h - 1, h - self.height, h - self.m)
        for mass in ((self.a - 2) * share / 2 for share in POINT_SHARES):
            yield mass * (h - (1 + mass) / self.a * ell) - self.delta
        for z, loss in self.z_deltas.items():
            yield h - self.bound(z)
            for mass in ((z - 2) * share / 2 for share in POINT_SHARES):
                yield mass * (h - (1 + mass) / z * ell) - loss

    def scaled_pair_budget(self, pair):
        return self.m - pair.first.height - pair.second.height + pair.loss / self.a

    def double_rows(self, pair, scale, cost_scale, loss):
        for share in PROPORTIONS:
            total = (scale - 2) / 2
            first, second = share * total, (1 - share) * total
            cost = (
                transfer_cost(cost_scale, first) * pair.first.length
                + transfer_cost(cost_scale, second) * pair.second.length
                + first * second * pair.loss
            )
            yield first * pair.first.height + second * pair.second.height - cost / scale - loss

    def pair_rows(self, pair):
        if pair.signed_neighbours:
            for site, edge_loss in self.blockers:
                yield from self.block_bounds(site, self.sites[self.witness], edge_loss)
        budget = self.scaled_pair_budget(pair)
        yield -budget
        upper = (pair.first.height + pair.second.height - pair.loss
                 + pair.left.correction + pair.right.correction)
        if pair.signed_neighbours:
            upper -= self.blockers[0][1] + self.blockers[1][1]
        yield from (pair.excess + self.delta - self.m, pair.excess - upper)
        yield from (pair.loss - 2 * point.length for point in (pair.first, pair.second))
        yield from (pair.left.correction - pair.first.shortfall,
                    pair.right.correction - pair.second.shortfall)
        for neighbour in (pair.left, pair.right):
            yield from self.site_rows(neighbour.site)
            correction = neighbour.correction - self.length_upper * neighbour.site.height
            yield correction
            if not pair.signed_neighbours:
                yield correction + self.missing_edge(neighbour.site)
        for z, loss in self.z_deltas.items():
            yield from self.double_rows(pair, z, z, loss)
        yield from self.double_rows(pair, self.a, self.b, self.delta)
        yield from self.asymmetric_mass_rows(pair)
        for z, shift in product(Z_VALUES[:9], SHIFTS):
            yield -self.pair_slack(pair, z, shift)
        for neighbour in self.transfer_neighbours(pair):
            h, ell = neighbour.site.height, neighbour.site.length
            x = neighbour.correction
            for mass in NEIGHBOUR_MASSES:
                yield mass * ((1 - 1 / self.a) * h + x / self.b
                              - (mass / self.a + 1 / self.a - 1 / self.b) * ell) - budget
            for mass, shift in product(NEIGHBOUR_MASSES, W_GRID):
                gain = mass * ((self.a - 1 - shift) * h + x + (2 * shift - mass) * ell)
                yield gain - self.pair_slack(pair, self.a, shift)

    def transfer_neighbours(self, pair):
        neighbours = (pair.left, pair.right)
        if pair.signed_neighbours:
            neighbours += (self.edges[1].left,)
        return neighbours

    def blocked_cycle_rows(self):
        extra_site = self.blockers[1][0]
        yield from self.site_rows(extra_site)
        deficit = variable(29) - self.m
        yield deficit + self.delta
        middle = self.sites[self.witness]
        loss_between = 2 * variable(26)
        for site, loss in self.blockers:
            yield loss_between - 2 * site.length
            yield from self.block_bounds(site, middle, loss)
        height_sum = sum(site.height for site, _ in self.blockers)
        length_sum = sum(site.length for site, _ in self.blockers)
        chord_loss = sum(loss for _, loss in self.blockers)
        complement = 1 - self.length_upper
        for gap in (middle.height + complement * height_sum + chord_loss,
                    HALF * middle.height + complement * length_sum,
                    (1 - self.height) * middle.length + complement * height_sum):
            yield (self.a - 2) * gap + self.a * deficit
        for first, second, shift in (tuple(map(Q, masses)) for masses in THIRD_MASS_GRID):
            stored = self.blocked_gain(first, second, shift, middle, loss_between)
            correction = sum(
                self.beta(mass, shift) * (site.height / self.b - self.height * site.shortfall / self.a)
                for mass, (site, _) in zip((first, second), self.blockers)
            )
            yield stored + deficit
            yield stored + deficit + correction

    def beta(self, mass, shift):
        return min(mass, self.length_upper * (self.a - 1 - shift), self.a - mass)

    def weak_divide(self, coefficient):
        return coefficient / (self.a if coefficient < 0 else self.b)

    def check_block_moves(self, first, second, shift):
        a, u = self.a, self.length_upper
        require(first + second <= a and shift <= a - 1
                and all(mass + (a - 1 - shift) * u <= a for mass in (first, second)),
                "inadmissible mass transfer in blocking cycle")

    def blocked_gain(self, first, second, shift, middle, loss_between):
        self.check_block_moves(first, second, shift)
        a, u = self.a, self.length_upper
        total = first + second
        gain = (
            shift * (1 - total / a) * middle.height
            + self.weak_divide(shift * (total - 1 - shift)) * middle.length
            - first * second / a * loss_between
        )
        for mass, (point, loss) in zip((first, second), self.blockers):
            gain += (
                (mass - u + mass * (u - 1 - shift) / a) * point.height
                + self.weak_divide(mass * (shift - mass)) * point.length
                + (1 - mass * shift / a) * loss
            )
        return gain

    def extra_block_rows(self):
        a, u = self.a, self.length_upper
        for first, second in product(map(Q, (".6", ".9", "1.2", "1.5", "1.7", "1.9")),
                                     map(Q, ("0", ".2", ".4", ".6", ".8"))):
            if first + second > a or first + (a - 1) * u > a:
                continue
            self.check_block_moves(first, second, Q(0))
            gain = variable(29) - self.m - 2 * first * second / a * variable(26)
            for mass, (point, loss) in zip((first, second), self.blockers):
                beta = self.beta(mass, 0)
                c = beta - mass * (1 - u + mass)
                gain += ((mass - u + self.weak_divide(c)) * point.height + loss
                         - (mass**2 + beta * self.height) / a * point.shortfall)
            yield gain

    def product_lower_bounds(self, site, other, own, opposite):
        low, high = own
        other_low, other_high = opposite
        above_low = site.length - low
        error = 2 * self.delta / (self.a - 2)
        return (
            low * other.shortfall + max(0, other_low - self.height) * above_low,
            low * other.shortfall + other_low / 2 * above_low - (high - low) * error,
            high * other.shortfall - other_high * (high - site.length),
        )

    def pair_box_rows(self, pair, first_interval, second_interval):
        left = self.product_lower_bounds(pair.first, pair.second, first_interval, second_interval)
        right = self.product_lower_bounds(pair.second, pair.first, second_interval, first_interval)
        rows = [lhs + rhs - pair.loss for lhs, rhs in product(left, right)]
        bounds = {pair.index: first_interval, pair.index + 1: second_interval}
        for i, j, neighbour in pair.oriented():
            low, high = bounds[i]
            _, other_high = bounds[j]
            for z, shift, mass in product((Q(3), self.a), W_GRID, map(Q, ("1.35", "1.65"))):
                gain = self.neighbour_gain(neighbour, z, shift, mass, other_high)
                rows.append(gain - self.pair_slack(pair, z, shift))
            cap = (high * neighbour.site.height
                   - max(0, 1 - 2 * high) * neighbour.site.shortfall)
            rows.append(neighbour.correction - cap)
            if not pair.signed_neighbours:
                rows.append(neighbour.correction - cap + self.missing_edge(neighbour.site))
            for _, _, _, upper in self.anchor_data:
                rows.append(low * (2 * self.sites[j].length - upper[j])
                            - other_high * upper[i] - (1 - A0 + self.height / 2) * pair.loss)
        return tuple(rows)

    def two_transfer_rows(self, box):
        if not self.include_two_transfers:
            return
        first, second = self.edges
        site = self.sites[2]
        s = Q(3, 2)
        others = (1, 0, 0)
        neighbours = tuple(zip(self.transfer_neighbours(first), others))
        for z, shift, mass in product((Q(3), self.a), map(Q, (".1", ".15", ".2")),
                                      map(Q, (".65", "1.05"))):
            gain = mass * ((z + shift) * site.height
                           - (1 + 2 * shift + mass) * site.length - second.loss)
            slack = self.pair_slack(first, z, shift)
            for neighbour, opposite in neighbours:
                mixed = mass * s * box[2][1] * neighbour.site.length
                yield gain + self.neighbour_gain(neighbour, z, shift, s, box[opposite][1]) - mixed - slack
        for mass in map(Q, (".4", ".65", ".85", "1.05", "1.3")):
            gain = mass * (site.height - ((1 + mass) * site.length + second.loss) / self.a)
            for neighbour, opposite in neighbours:
                point = neighbour.site
                extra = s * (
                    point.height - (box[opposite][1] * point.height
                                    + self.height * point.shortfall + s * point.length) / self.a
                    + neighbour.correction / self.b - (1 / self.a - 1 / self.b) * point.length
                )
                mixed = mass * s * box[2][1] * point.length / self.a
                yield gain + extra - mixed - self.scaled_pair_budget(first)
