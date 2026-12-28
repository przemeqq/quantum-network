"""Check the affine certificates for greedy selection with 10 to 26 cycles."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product

from trees import check_indexed_tree, read_certificate
from trees_blocking import Form, require
from trees_selection import (HALF, PROPORTIONS, THIRD_MASS_GRID, W_GRID, Neighbour,
                             Pair, SelectionModel, Site, neighbour_bound, transfer_cost,
                             variable, witness_objective_minimum)


@cache
def width_minimum(z, height, start, end, subtract_height):
    return witness_objective_minimum(z, height, start, end, subtract_height)


class GreedySelection(SelectionModel):
    """Reuse the independent common formulas with the two older parameter sets."""

    def __init__(self, mode, count, start, end, height):
        self.mode = mode
        self.count = count
        self.extended = count <= 11
        self.length = 3 + Q(4, count - 1)
        self.height = height
        self.length_upper = (1 + height) / 2
        self.anchor_lower = Q(start, 1000)
        self.delta, self.kappa = variable(32), variable(33)
        self.m = self.bound(self.length)
        # At t=21, L=3.2 occurs twice in the indexed sequence.
        self.z_grid = tuple(map(Q, ("2.6", "2.9", "3.2", self.length, "3.6", 4, "4.5", 5, 6, 7, 9)))
        self.z_deltas = {z: self.delta + self.bound(z) - self.m for z in self.z_grid}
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
            self.primary_blocker, self.witness = (2, 3) if mode == "dj" else (3, 2)
            self.blockers = ((self.sites[self.primary_blocker], variable(24)),
                             (Site(variable(22), variable(23)), variable(25)))
        last_cycle = self.m - self.delta if mode == "dy1" else variable(29)
        self.objective = (variable(31) + variable(30) + last_cycle
                          - 2 * self.m - (self.count - 3) * self.delta)
        self.initial_rows = tuple(self.root_rows(start, end))
        self.cached_pair_rows = cache(self.pair_box_rows)
        self.cached_third_rows = cache(self.dd_third_rows)

    def make_pairs(self):
        if self.extended:
            return super().make_pairs()
        pairs = []
        for i in range(3 if self.mode == "dd" else 2):
            slot = 8 + 7 * i
            signed = self.mode == "dy1" and i == 0
            neighbours = []
            for shift in range(2):
                length_position = slot + 3 + 2 * shift
                site = Site(variable(length_position + 1), variable(length_position))
                stored = variable(slot + 1 + shift)
                neighbours.append(Neighbour(site, stored - site.length if signed else stored))
            pairs.append(Pair(i, self.sites[i], self.sites[i + 1], variable(slot),
                              neighbours[0], neighbours[1], variable(31 - i), signed))
        return tuple(pairs)

    def root_rows(self, start, end):
        yield self.count * self.delta - self.m
        yield self.kappa - Q("0.066" if self.extended else "0.061")
        yield self.m - Q("0.372" if self.extended else "0.351")
        if self.height == Q("0.226"):
            yield self.m - self.height
        else:
            yield Q("0.226") - self.m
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
        if self.extended:
            height_cap = Q(".455") if h == Q(".330") else Q(11, 9) * h
        else:
            height_cap = Q(".410") if h == Q(".313") else Q(7, 6) * h
        for z in self.z_grid:
            excess_slack = self.z_deltas[z]
            yield -excess_slack
            if 2 * self.anchor_lower > h:
                mass = (z - 2) * min(3 * (2 * self.anchor_lower - h) / 8, (1 - h) / 4)
                allowance = (z / mass + 8 / (3 * (z - 2))) * excess_slack
                upper = tuple((1 + mass) * site.length - z * site.height + allowance
                              for site in self.sites)
                self.anchor_data.append((z, mass, allowance, upper))
                yield from (-term for term in upper)
            if end < 500:
                yield width_minimum(z, h, start, end, h) - z * excess_slack
                yield (width_minimum(z, h, start, end, 0) - z * excess_slack
                       - (z - 2) * height_cap / 8 * (self.m + 2 * self.delta))

    def site_rows(self, site):
        yield -site.shortfall
        yield 2 * site.shortfall + site.height - 1
        yield site.height - self.height
        for z in self.z_grid:
            yield site.height - self.bound(z)
            for proportion in (*PROPORTIONS, 1):
                mass = (z - 2) * proportion / 2
                yield mass * (site.height - (1 + mass) / z * site.length) - self.z_deltas[z]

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
        if self.extended:
            yield from self.double_mass_rows(pair)
            yield from self.asymmetric_mass_rows(pair)
        shifts = map(Q, ("-.2", "-.1", "0", ".1", ".2", ".3", ".4"))
        for z, shift in product(self.z_grid[:9], shifts):
            yield -self.pair_slack(pair, z, shift)
        neighbours = (pair.left, pair.right)
        if self.extended and pair.signed_neighbours:
            neighbours += (self.edges[1].left,)
        length = self.length
        for neighbour, mass, shift in product(neighbours, map(Q, (".6", "1.1", "1.6")), W_GRID):
            gain = mass * ((length - 1 - shift) * neighbour.site.height + neighbour.correction
                           + (2 * shift - mass) * neighbour.site.length)
            yield gain - self.pair_slack(pair, length, shift)

    def double_mass_rows(self, pair):
        for z, proportion in product(self.z_grid, PROPORTIONS):
            total = (z - 2) / 2
            first, second = proportion * total, (1 - proportion) * total
            gain = first * pair.first.height + second * pair.second.height
            cost = (transfer_cost(z, first) * pair.first.length
                    + transfer_cost(z, second) * pair.second.length
                    + first * second * pair.loss)
            yield gain - cost / z - self.z_deltas[z]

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
        length = self.length
        for gap in (middle.height + factor * height_sum + chord_losses,
                    HALF * middle.height + factor * length_sum,
                    (1 - self.height) * middle.length + factor * height_sum):
            yield (length - 2) * gap + length * (excess - self.m)
        for first, second, shift in (tuple(map(Q, masses)) for masses in THIRD_MASS_GRID):
            total = first + second
            gain = (shift * (1 - total / length) * middle.height
                    + shift * (total - 1 - shift) / length * middle.length
                    - first * second / length * loss_between)
            sharper = Form()
            for moved, (site, loss) in zip((first, second), self.blockers):
                height_factor = (moved * (1 - (1 + shift) / length)
                                 - self.length_upper * (1 - moved / length))
                gain += (height_factor * site.height + moved * (shift - moved) / length * site.length
                         + (1 - moved * shift / length) * loss)
                beta = min(moved, self.length_upper * (length - 1 - shift), length - moved)
                sharper += beta / length * (site.height - self.height * site.shortfall)
            yield gain + excess - self.m
            if self.extended:
                yield gain + sharper + excess - self.m

    def product_lower_bounds(self, site, other, own, opposite):
        low, high = own
        other_low, other_high = opposite
        above_low = site.length - low
        deficit_term = 2 * self.delta / (self.length - 2)
        return (
            low * other.shortfall + max(0, other_low - self.height) * above_low,
            low * other.shortfall + other_low / 2 * above_low - (high - low) * deficit_term,
            high * other.shortfall - other_high * (high - site.length),
        )

    def pair_box_rows(self, pair, first_interval, second_interval):
        first_terms = self.product_lower_bounds(pair.first, pair.second, first_interval, second_interval)
        second_terms = self.product_lower_bounds(pair.second, pair.first, second_interval, first_interval)
        rows = [left + right - pair.loss for left, right in product(first_terms, second_terms)]
        intervals = {pair.index: first_interval, pair.index + 1: second_interval}
        z_values = (Q(3), self.length) if self.extended else (self.length,)
        for i, j, neighbour in pair.oriented():
            low, high = intervals[i]
            _, other_high = intervals[j]
            for z, shift, mass in product(z_values, W_GRID, map(Q, ("1.35", "1.65"))):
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

    def localized_rows(self, box):
        for pair in self.edges:
            i = pair.index
            yield from self.cached_pair_rows(pair, box[i], box[i + 1])
        if self.mode == "dd" and self.extended:
            for pair in self.edges:
                i = pair.index
                (low_a, high_a), (low_b, high_b) = box[i:i + 2]
                lower = max(low_a, low_b)
                if lower > 0:
                    spread = max(high_a - low_b, high_b - low_a)
                    for j, (_, upper) in enumerate(box):
                        if j not in (i, i + 1):
                            yield from self.cached_third_rows(pair, j, spread, upper / lower)
        if self.mode != "dd":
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
        if self.extended:
            for pair in self.edges:
                i = pair.index
                (low_a, high_a), (low_b, high_b) = box[i:i + 2]
                lower = low_a * pair.second.height + low_b * pair.first.height
                for z, mass, allowance, _ in self.anchor_data:
                    pivot = 1 - self.anchor_lower + self.height / 2 + mass
                    yield (z - mass) * lower - (high_a + high_b) * allowance - pivot * pair.loss


def expected_roots(counts, upper_height):
    for case, count, (start, end), height in product(
        ("dd", "dj", "dy", "dy1"), counts, ((0, 300), (300, 340), (340, 500)),
        (226, upper_height)
    ):
        yield f"{case}_{count}_{start}_{height}", (case, count, start, end, Q(height, 1000))


def main():
    for number, name, counts, height, leaf_count in (
        ("036", "036-dlugie-greedy", range(12, 27), 313, 6731),
        ("043", "043-wybor", range(10, 12), 330, 7370),
    ):
        data = read_certificate(f"{name}/wagi.json.gz")
        expected = dict(expected_roots(counts, height))
        require(set(data) == set(expected), f"{number}: incorrect root cases")
        totals = Counter()
        weights = 0
        for root, parameters in expected.items():
            model = GreedySelection(*parameters)
            try:
                methods, entries = check_indexed_tree(data[root], model)
            except ValueError as exc:
                raise ValueError(f"{root}: {exc}") from exc
            finally:
                model.clear_cache()
            totals.update(methods)
            weights += entries
        require(sum(totals.values()) == leaf_count, f"{number}: unexpected leaf count")
        print(f"{number}: {len(data)} trees, {leaf_count} exact witnesses, {weights} weights", flush=True)


if __name__ == "__main__":
    main()
