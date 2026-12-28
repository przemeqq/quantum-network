"""Independent exact scalar verification of the short cases of Appendix D §5."""

from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cached_property
from math import isqrt, lcm

GRID = 2**24
SWITCH = Q("0.34")
SHIFT = Q("0.35")


def root_upper(value):
    """Round a nonnegative square root upwards to a dyadic number."""
    scaled = value * GRID**2
    floor = isqrt(scaled.numerator // scaled.denominator)
    return Q(floor + (floor**2 < scaled), GRID)


def upper_correction(e, z, length):
    """The bound in the manuscript for lengths above one third."""
    return (9 * e / (4 - e) + (1 - 3 * z) * length) / (2 + length)


@dataclass(frozen=True)
class Parameters:
    lower: Q
    upper: Q

    @cached_property
    def h(self):
        return self.s / (1 - self.s)

    @cached_property
    def e(self):
        return 4 * self.s**2

    @cached_property
    def s(self):
        product = self.upper * (self.upper + 1)
        elementary = Q(1, 24) - Q(3, 4) / product
        if elementary <= Q(1, 36):
            return (1 + root_upper(1 - 30 / product)) / 10
        return root_upper(elementary)

    @cached_property
    def u(self):
        return (1 + self.h) / 2

    @cached_property
    def v(self):
        return 2 * self.u**2

    @cached_property
    def rho(self):
        for limit, rho in ((6, "0.25"), (Q("6.9"), "0.30"),
                           (Q("7.2"), "0.26"), (8, "0.22")):
            if self.lower < limit:
                return Q(rho)
        return Q(0)

    @cached_property
    def total(self):
        return 1 + 6 / (self.upper - 5)

    @cached_property
    def loss_budget(self):
        return self.lower * min(
            1 - self.e, (1 - self.h - SWITCH) / (1 - SWITCH / (1 - self.e))
        )

    def valid(self):
        return (
            0 < self.e < self.h <= Q("0.24")
            and upper_correction(self.e, SWITCH, Q(1, 3)) <= self.e
            and 0 < self.loss_budget <= self.lower * (1 - self.h)
            and 1 - self.h >= (1 + self.u) * SWITCH
            and (self.total >= 3 or self.rho == 0)
        )

    def split(self, q, weight):
        """Maximize the deduction bound on its bilinear rectangles."""
        return max(
            x + y - weight * (y * max(0, x - self.h) + x * max(0, y - self.h))
            / self.h
            for x in (0, self.h, q) for y in (0, self.h, q)
        )

    def direct(self, count, cost):
        """Conservative direct share and the applicable loss budget."""
        if 2 + cost > self.loss_budget:
            return None
        return (1 - (2 + cost) / (self.lower * (1 - self.e))) / count


def least_mass(polynomials):
    """Find the smallest dyadic mass satisfying every exact quadratic.

    In the grid variable n, each constraint is A*n² - B*n - C <= 0.
    Rewrite it as (2*A*n-B)² <= B²+4*A*C. Taking the integer
    square root gives both endpoints of the admissible integer range.
    """
    least = 0
    intervals = []
    for constant, linear in polynomials:
        denominator = lcm(constant.denominator, linear.denominator)
        a = denominator
        b = int(linear * denominator) * GRID
        c = int(constant * denominator) * GRID**2
        discriminant = b**2 + 4 * a * c
        if discriminant < 0:
            return None
        radius = isqrt(discriminant)
        least = max(least, -((radius - b) // (2 * a)))
        intervals.append((a, b, c))
    if any((a * least - b) * least > c for a, b, c in intervals):
        return None
    return Q(least, GRID)


@dataclass(frozen=True)
class Load:
    mass: Q
    moment: Q


class Role:
    """One position and one loss allocation, with exact corner polynomials."""

    def __init__(self, p, count, gamma, share=0):
        self.rows = []
        m = 4 - count
        allocation = p.rho * max(0, p.total - m) / 2
        # The epsilon bound may be sharpened separately on each coarse piece.
        pieces = sorted({Q(k, 16) for k in range(17)} | {SWITCH, SHIFT})
        for left, right in zip(pieces, pieces[1:]):
            eta = p.e if left >= SWITCH else min(p.h, max(
                p.e,
                upper_correction(p.e, left, Q(1, 3)),
                upper_correction(p.e, left, p.u),
            ))
            cap = eta if share > 0 else min(eta, p.e / (1 - p.h))
            cuts = sorted({left, right} | {
                point for point in (1 - eta, 1 - cap) if left < point < right
            })
            for low, high in zip(cuts, cuts[1:]):
                length = min(p.u, 1 / (2 - high))
                if low > 0:
                    length = min(length, p.h / low, p.e / low**2)
                beta = min(1, share / length)
                corners = []
                for z in (low, high):
                    correction = min(1 - z, eta)
                    covered = min(1 - z, cap)
                    bracket = (
                        gamma * (1 - z - correction) - z - (1 - beta) * covered
                        + allocation * max(0, z - SHIFT)
                    )
                    for scale in (p.lower, p.upper):
                        corners.append((z, scale * bracket, scale * z - 1, scale))
                self.rows.append((length, corners))

    def solve(self, constant=0, slope=0, debit=0):
        """Add r*(constant+slope*z)-L*debit*z to the position's V."""
        mass = moment = Q(0)
        for length, corners in self.rows:
            trial = least_mass(
                (base - scale * debit * z, linear + constant + slope * z)
                for z, base, linear, scale in corners
            )
            if trial is None:
                return None
            mass = max(mass, trial)
            moment = max(moment, trial * length)
        return Load(mass, moment)


def side_p(p, count):
    b = Q(7, 5)
    site = Role(p, count, b).solve()
    if site is None:
        return False
    slack = p.lower - 1 - count * site.mass
    cost = b * (b + count * site.moment)
    return (
        slack >= 0 and b <= p.lower
        and (count == 1 or site.mass**2 <= p.lower)
        and cost <= Q(3, 5) * p.loss_budget
        and b * (p.lower - 1) - cost / (1 - p.e)
        >= p.upper * p.split(p.u, slack / p.lower)
    )


def both_outer(p):
    cost = Q("0.78")
    share = p.direct(2, cost)
    if share is None or share < 0 or p.lower < 2:
        return None
    outer = Role(p, 2, 1, share)

    def verify(left, right):
        other = min(p.u, p.v - left)
        smaller = min(right, p.v - left)
        first = outer.solve(1 - other, right, right)
        second = outer.solve(1 - right, smaller, smaller)
        return (
            first is not None and second is not None
            and max(first.moment, second.moment) <= cost
            and first.mass + second.mass <= p.lower
            and first.mass * second.mass <= p.lower
            and first.moment + p.upper * p.h <= p.lower - 2
        )

    return cover(p.u, verify)


def one_outer(p, with_middle):
    cost = Q("1.15")
    share = p.direct(1, cost)
    if share is None or share < 0 or p.lower < 2:
        return None
    count = 2 if with_middle else 1
    outer = Role(p, count, 1, share)
    middle = Role(p, count, 2) if with_middle else None
    no_middle = Load(Q(0), Q(0))

    def verify(left, right, hint=Q(1)):
        other = min(p.u, p.v - left)
        resistance = left + max(0, left - p.h) / p.h
        candidates = sorted((Q(k, 20) for k in range(21)), key=lambda b: abs(b-hint))
        for b in candidates:
            first = outer.solve(1 - (1 - b) * other, right - b, right)
            if first is None or first.mass + b > p.lower:
                continue
            second = (
                middle.solve(-(1 - b) * other - right, 1 - b)
                if with_middle else no_middle
            )
            if second is None:
                continue
            mass = first.mass + second.mass
            moment = first.moment + second.moment
            budget = p.lower - 2 - (1 - b) * moment
            price = b * (b + right + mass)
            gain = b * p.lower - price / (1 - p.e)
            if (
                mass + b <= p.lower
                and first.mass * second.mass <= p.lower
                and second.moment + b * p.u <= cost
                and budget >= 0 and price <= p.loss_budget
                and gain >= 0
                and gain + p.u * (b * (1 + mass) + budget * resistance - p.upper) >= 0
            ):
                return b
        return None

    return cover(p.u, verify, Q(1))


def middle_only(p):
    share = p.direct(1, p.u)
    if share is None or share < 0 or p.lower < 2:
        return False
    middle = Role(p, 1, 2, share)
    threshold = p.h * (1 + p.upper / (p.lower - Q(5, 2))) / (1 + p.h)
    if threshold <= p.u:
        # The large-X branch spends half a unit of the coefficient of R.
        resistance = threshold + (threshold - p.h) / p.h
        if threshold < p.h or (p.lower - Q(5, 2)) * resistance < p.upper:
            return False
        large = middle.solve(threshold - p.v)
        if large is None:
            return False
        price = 1 + p.u + large.mass
        gain = p.lower - price / (1 - p.e)
        if not (
            large.mass + 1 <= p.lower and large.moment <= Q(1, 2)
            and price <= p.loss_budget and gain >= 0
            and gain + p.u * (1 + large.mass - p.upper) >= 0
        ):
            return False
    q = min(threshold, p.u)
    split = p.split(q, 1 - 2 / p.lower)
    for k in range(50, 34, -1):
        b = Q(k, 50)
        small = middle.solve(-(2 - b) * q, 1 - b)
        if small is None:
            continue
        price = 1 + q + (2 - b) * small.mass
        gain = p.lower - price / (1 - p.e)
        coefficient = (p.upper - (1 + b * small.mass) / 2) * split
        if (
            small.mass + 1 <= p.lower and price <= p.loss_budget
            and gain >= coefficient > 0
        ):
            return True
    return False


def cover(upper, verify, hint=None):
    """Cover a full interval with certified children of unsuccessful trials."""
    pending = [(Q(0), upper, 0)]
    accepted = 0
    while pending:
        left, right, depth = pending.pop()
        result = verify(left, right) if hint is None else verify(left, right, hint)
        if result is not None and result is not False:
            accepted += 1
            if hint is not None:
                hint = result
            continue
        if depth == 10:
            return None
        center = (left + right) / 2
        pending.extend(((center, right, depth + 1), (left, center, depth + 1)))
    return accepted


def verify():
    cases = {
        "common bounds": Parameters.valid,
        "P single": lambda p: side_p(p, 1),
        "P pair": lambda p: side_p(p, 2),
        "Q two outer": both_outer,
        "Q one outer": lambda p: one_outer(p, False),
        "Q outer and middle": lambda p: one_outer(p, True),
        "Q middle only": middle_only,
    }
    counts = dict.fromkeys(cases, 0)
    # Keep both the rho breakpoints and the two regimes of the square-root bound
    # inside the interval logic. The latter bound stays monotone across its switch.
    for index in range(500, 1100):
        p = Parameters(Q(index, 100), Q(index + 1, 100))
        for name, check in cases.items():
            result = check(p)
            if not result:
                raise RuntimeError(f"{name} failed on [{p.lower}, {p.upper}]")
            counts[name] += result
    for name, count in counts.items():
        print(f"049 short {name}: {count} certified intervals")


if __name__ == "__main__":
    verify()
