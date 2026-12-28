"""Independent rational checks for Appendices B and D (odd lengths >= 7)."""

from fractions import Fraction as Q
from itertools import product
from math import isqrt


def require(label, **margins):
    for name, margin in margins.items():
        if margin < 0:
            raise ValueError(f"{label}: {name} has margin {margin}")


def sqrt_upper(value, scale=10**9):
    scaled = value * scale**2
    root = isqrt(scaled.numerator // scaled.denominator)
    return Q(root + (root * root < scaled), scale)


def seven_squared(length):
    return Q(1, 24) - Q(3, 4) / (length * (length + 1))


def seven_H(length):
    squared = seven_squared(length)
    if squared <= Q(1, 36):
        s = (1 + sqrt_upper(1 - 30 / (length * (length + 1)))) / 10
    else:
        s = sqrt_upper(squared)
    return s / (1 - s)


def rim_function(h, lam, left, right):
    low_left, low_right = min(left, h / 2), min(right, h / 2)
    return max(0, left + right + low_left + low_right
               - 2 * lam * (left * right - low_left * low_right) / h)


def rim_caps(h, lam):
    grid = (Q(0), h / 2, Q(1, 2))
    edges = {(a, b): rim_function(h, lam, a, b) for a, b in product(grid, repeat=2)}
    pair = max(edges.values())
    triangle = max(edges[a, b] + edges[b, c] + edges[c, a]
                   for a, b, c in product(grid, repeat=3))
    require(("rim caps", h, lam), small_edges=triangle - 6 * h,
            large_edge=triangle - 2 * pair - edges[grid[-1], grid[-1]])
    return pair, triangle


def loss_constants(length, h):
    if length >= Q("5.6"):
        return 1 - h, h / (1 - h)
    eta = Q(9, 2) * (h / (1 + h))**2
    return min(1 - eta, 1 - h / (1 - 5 * h / 2)), eta / (1 - eta)


def cover(length, h, zeta, y_values):
    tau = Q("1.58")
    u = (1 + h) / 2
    pair, triangle = rim_caps(h, 1 - 2 / length)
    rho, theta = loss_constants(length, h)
    require(("cover monotonicity", length), mass_slope=rho, gain_slope=tau - Q(1, 2))
    for y, q in product(y_values, (Q(0), u)):
        v = tau * (2 * (1 - y) * pair + y * triangle)
        w = tau * y * (q + u)
        half_mass = (v + w) / 2
        d = 1 - y + half_mass
        intercept = length - 2 - zeta * y - half_mass - theta * d
        slope = y + (v - w) / 2
        require(("cover", length, h, zeta, y, q), total_mass=length - v,
                site_mass=2 - 2 * tau * u, intercept=intercept,
                loss=length * rho - 2 * tau * u * d,
                gain=tau * (intercept + q * slope) - length / 2)


def intervals(start, stop, count):
    span = (stop - start) / count
    return ((start + i * span, start + (i + 1) * span) for i in range(count))


def check_014():
    mean_h = Q(2, 3) * (Q(4, 31) + Q(1, 12))
    high_s = Q(38, 1056)
    high_mean_h = Q(2, 3) * (4 * high_s / (1 - high_s) + Q(1, 12))
    require("014 monochromatic edges", regular=Q(2, 3) - (1 + mean_h)**2 / 2,
            exceptional=Q("0.669") - (1 + high_mean_h)**2 / 2,
            total=12 - (6 * Q(31, 32) + Q("0.007") + Q("6.05")))
    for left, right in intervals(Q(5), Q("6.2"), 240):
        cover(left, seven_H(right), 0, (0, 1))
    for left, right in intervals(Q("6.2"), Q(7), 16):
        s = sqrt_upper(seven_squared(right))
        cover(left, s / (1 - s), 0, (0, 1))
    cover(Q(7), Q(1, 4), 0, (0, 1))


def check_016():
    h, u = Q(1, 6), Q(7, 12)
    grid = (Q(0), h / 2, Q(1, 2))
    for lam, interior in ((Q(2, 3), Q(17, 36)), (Q(5, 7), Q(19, 42))):
        expected = ((0, h, u), (h, 2 * h, interior), (u, interior, 0))
        for i, j in product(range(3), repeat=2):
            discrepancy = rim_function(h, lam, grid[i], grid[j]) - expected[i][j]
            require(("016 matrix", lam, i, j), entry=-abs(discrepancy))
        require(("016 matrix maximum", lam), pair=-abs(rim_caps(h, lam)[0] - u))
    require("016 triangle maximum", triangle=-abs(rim_caps(h, Q(5, 7))[1] - Q(26, 21)))
    cover(Q(7), h, 1, (0, 1))
    for length in (Q(7), Q(8)):
        require(("016 external longer path", length),
                unassigned=length - 2 - Q(1, 5) - length * u,
                assigned_energy=Q("0.8") * (length - Q("1.8")) - length * u,
                assigned_loss=2 * length / 3 - 4 - Q(".64"))
    b = Q("1.12")
    for r in (Q(0), Q(2)):
        length = 7 + 4 * r
        require(("016 short path", r), reserve=length - 2 * (r + b),
                rim_cost=length - 1 - 2 * r - 2 * length / 3,
                loss=5 * length / 6 - b * (2 * r + b),
                gain=b * (length - 1 - Q(6, 5) * (2 * r + b)) - length * u,
                assigned=Q(8, 3) + 5 * r / 3 - max(2, b * (2 * r + b)),
                feasibility=length - 2 - 2 * r - b)


def bernstein_rectangle(function, bounds, depth=0):
    """Certify a biquadratic by Bernstein coefficients and subdivision."""
    a, b, c, d = bounds
    m, n = (a + b) / 2, (c + d) / 2

    def coefficients(lo, mid, hi):
        return lo, 2 * mid - (lo + hi) / 2, hi

    rows = [coefficients(*(function(x, y) for y in (c, n, d))) for x in (a, m, b)]
    if min(value for column in zip(*rows) for value in coefficients(*column)) >= 0:
        return
    if depth >= 7:
        raise ValueError(f"017 short-gain: uncertified rectangle {bounds}")
    for left, right in ((a, m), (m, b)):
        for lower, upper in ((c, n), (n, d)):
            bernstein_rectangle(function, (left, right, lower, upper), depth + 1)


def check_short_gain(length, h, a, b, d):
    u = (1 + h) / 2
    require("017 denominator", a=a, b=b, h=h)

    def polynomial(g, z):
        small_g, small_z = min(g, h / 2), min(z, h / 2)
        x, y = g + small_g, z + small_z
        distance_bound = 2 * (g * z - small_g * small_z)
        x_den, y_den = a + b * x, a + b * y
        return (1 + d * distance_bound / (h * (a + b * u))) * x_den * y_den - (
            length * (x * y_den + y * x_den)
        )

    segments = ((Q(0), h / 2), (h / 2, Q(1, 2)))
    for (lo, hi), (lower, upper) in product(segments, repeat=2):
        bernstein_rectangle(polynomial, (lo, hi, lower, upper))


def each_short_box(r0, r1):
    l0, l1 = 5 + 3 * r0, 5 + 3 * r1
    s2 = seven_squared(l1)
    s = sqrt_upper(s2)
    h = s / (1 - s)
    u = (1 + h) / 2
    e = 4 * s2
    b0 = Q(3, 2)
    aq = b0 * (l0 - 1 - (b0 + 2 * r0) / (1 - h))
    bq = b0 + 2 * r0
    require(("017 box", r0, r1), h=Q(1, 4) - h,
            reserve=l0 - 2 * (r1 + b0),
            loss=l0 * (1 - h) - max(4, b0 * (b0 + 2 * r1)),
            transfer_slope=3 - 2 / (1 - h))
    check_short_gain(l1, h, 2 * (4 + r0 - 2 / (1 - h)), Q(2), 4 + r0)
    check_short_gain(l1, h, aq, bq, l0 - 1)

    def certify_z(z0, z1):
        cap = min(u, 1 / (2 - z1))
        if z0:
            cap = min(cap, h / z0)
        eta = e
        if cap >= Q(1, 3):
            eta = max(eta, *((9 * s2 / (1 - s2) + (1 - 3 * z0) * l) / (2 + l)
                             for l in (Q(1, 3), cap)))
        eta = min(h, 1 - z0, eta)
        eta0 = min(eta, e / (1 - h))
        base = l0 * (1 - eta - eta0) - 2 * (1 + r1)
        if base >= 2 * z1:
            for t in (Q(j, 10) for j in range(16)):
                intercept = base + r0 - t * (2 * r1 + t)
                slope = t * (l0 - 1) - aq - max(0, bq - r0 - t) * u - 2
                if min(intercept + slope * z for z in (z0, z1)) >= 0:
                    return
        if z1 - z0 <= Q(1, 4096):
            raise ValueError(f"017 assigned: uncertified r,z boxes {(r0, r1), (z0, z1)}")
        middle = (z0 + z1) / 2
        certify_z(z0, middle)
        certify_z(middle, z1)

    certify_z(Q(0), Q(1))


def check_017():
    for t in range(2, 6):
        r = Q(2, t - 1)
        each_short_box(r, r)
    for r0, r1 in intervals(Q(0), Q(2, 5), 16):
        each_short_box(r0, r1)


def longer_path_box(l0, l1, r0, r1, y_values, zeta, b1, external):
    h = seven_H(l1)
    cover(l0, h, zeta, y_values)
    b = Q(11, 10)
    a0 = (1 + zeta) / 2
    u = (1 + h) / 2

    def slack(y):
        gamma = 2 * a0 * (1 + a0 * y)
        return l0 * (1 - 2 * h) - gamma - (1 - zeta) * (2 + r1) - max(
            0, (1 - zeta) * (r1 + b) - 2 * (2 * a0 - a0**2) * y
        )

    s = min(map(slack, y_values))
    label = ("018 box", l0, l1, r0, r1, y_values, zeta)
    require(label, endpoint_surplus=s)
    if external:
        lam = 1 - (1 + 2 * r1) / l0
        q = min(Q(1, 2), h / 2 + h / lam)
        big_u = max(rim_function(h, lam, x, y) for x, y in product((0, h / 2, q), repeat=2))
        a_unassigned = b * (l0 - 1 - (2 * r1 + b) / (1 - h))
        a_assigned = b1 * (l0 - 1 - 2 * r1 - b1) + s + r0
        require(label, mass=l0 - 2 - 2 * r1 - b, loss=l0 * (1 - h) - b * (2 * r1 + b),
                neighbour_mass=b1 - max(big_u, u), mass_order=b - b1,
                neighbours=min(a_unassigned, a_assigned) - l0 * big_u,
                unassigned=a_unassigned - (l0 - b) * u,
                assigned=a_assigned - (l0 - b1 - r0) * u,
                assigned_t=s + 1 - zeta + r0 - b1 * (2 * r1 + b1))


def check_018():
    for k in (1, 2, 3):
        y = (Q(1, k),)
        for j in range(300):
            if j == 0:
                zeta = Q(1)
            elif k == 1:
                zeta = {1: Q(1, 2), 2: Q(1, 3), 3: Q(1, 5)}.get(j, Q(0))
            else:
                zeta = Q(3, 4) if j == 1 else Q(7, 20)
            length = 5 + Q(6, 2 * k + j)
            r = (1 - zeta) / j if j else Q(0)
            longer_path_box(length, length, r, r, y, zeta, Q("0.7" if j <= 2 else "0.8"), j > 0)
        zeta = Q(0) if k == 1 else Q(7, 20)
        longer_path_box(Q(5), 5 + Q(6, 2 * k + 300), Q(0), (1 - zeta) / 300,
                        y, zeta, Q("0.8"), True)
    for l0, l1 in intervals(Q(5), Q("5.75"), 75):
        longer_path_box(l0, l1, Q(0), Q(0), (Q(0), Q(1, 4)), Q(1), Q("0.8"), True)


def packing_box(l0, l1):
    if l1 is None:
        s = Q(1, 7)
    else:
        s = (1 + sqrt_upper(1 - 56 / (l1 * (l1 + 1)))) / 14
    h, e = s / (1 - s), 4 * s**2
    u = (1 + h) / 2
    v = 2 * u**2
    w = u
    if l1 is not None:
        m = ((l1 + 1) * s**2 + 1 / (4 * l0)) / (1 - s**2)
        w = min(w, (m + (1 + u) * h) / (1 - h))
    q = Q("0.24") + Q("0.06") * (l0 - 7)
    r, big_r, a, b = map(Q, ("1.8", "2.3", "1.6", "1.2"))
    loss_costs = (a * (a + 2 * r * w), b * (b + 2 * r + q), 1 + 2 * r + u)
    label = ("047", l0, l1)
    require(label, h=Q(1, 6) - h, q=q - h, u=u - q,
            z_bound=Q(1, 4) - 12 * s*s,
            p_mass=l0 + 1 - 2 - 2 * r, q_mass=l0 - max(2 * r + b, r + big_r, a),
            pair_cost=l0 - max(r * (r + b), big_r * r),
            losses=l0 * (1 - h) - max(loss_costs),
            gain_a=a * (l0 - 1 - (a + 2 * r * w) / (1 - h)) - l0 * u,
            gain_b=b * (l0 - (b + 2 * r + q) / (1 - h)) - l0 * q,
            gain_1=l0 - (1 + 2 * r + u) / (1 - h) - (l0 - 1 - 2 * r) * u,
            spill_p=(l0 - 1 - 2 * r) * (u - h) - l0 * h,
            spill_q=(l0 - 1 - 2 * r * w) * (q - h) - l0 * h,
            spill_assigned=(l0 - 1 - r * w) * q - big_r * w,
            spill_unassigned=(l0 - 1) * q - 2 * r * w,
            spill_p_slope=u - 2 * h, spill_q_slope=q - 2 * h,
            gain_slope=min(a - u, b - q, 1 - u))
    for eta, zmax in ((e, Q(1)), (h, Q(1, 2))):
        eta0 = min(eta, e / (1 - h))
        for z in (Q(0), zmax):
            slope = 1 - eta - eta0 + (r - 2) * z
            slope_large = 1 - eta - eta0 + (big_r - 2) * z
            small = l0 * slope - r * (1 + r)
            large = l0 * slope_large - big_r * (1 + big_r)
            require(label + (eta, z), v_r=small - r * h,
                    v_r_both=small + r * (z - max(v, 2 * q)),
                    v_big_large=large + big_r * (1 - h) - (l0 - big_r) * u * z,
                    v_big_small=large + big_r * (1 - q) - l0 * q * z,
                    slopes=min(slope, slope_large - max(u, q) * z))


def check_047():
    for l0, l1 in intervals(Q(7), Q(10), 300):
        packing_box(l0, l1)
    packing_box(Q(10), None)


def main():
    from long_049 import check_049_long

    for check in (check_014, check_016, check_017, check_018, check_047):
        check()
        print(f"{check.__name__[6:]} OK", flush=True)

    check_049_long(intervals, sqrt_upper, seven_squared, require)
    print("049 single cycle, rim and longer path OK", flush=True)


if __name__ == "__main__":
    main()
