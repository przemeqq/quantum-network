
"""Independent interval checks for the single-cycle and longer 049 branches."""

from fractions import Fraction as Q
from itertools import product


def positive(value):
    return max(0, value)


def common_checks(lo, hi, h, e, rho, require):
    u = (1 + h) / 2
    v = 2 * u**2
    z_cut = Q("0.34")
    prefactor = min(1 - e, (1 - h - z_cut) / (1 - z_cut / (1 - e)))
    loss = lo * prefactor
    s2 = e / 4
    local_eta = (9 * s2 / (1 - s2) + (1 - 3 * z_cut) / 3) / (2 + Q(1, 3))
    lam = 1 - (1 + rho) / lo
    q = h * (1 + 1 / lam)
    external_q = h * (1 + 1 / (1 - 1 / lo))
    a = 1 + u + 2 * rho
    gain = lo - a / (1 - e)
    require(("049 common", lo, hi), h=Q("0.24") - h, e=h - e,
            eta=e - local_eta, loss=loss, threshold=u - q,
            side_p=Q("0.35") * lo - 1 - rho,
            side_q=Q("0.35") * (lo + 1) - 1 - v - rho,
            single_loss=loss - a, single_gain=gain - max(hi * q, (hi - 1) * u),
            external_threshold=u - external_q, external_loss=loss - 1,
            external_gain=lo - 1 - 1 / (1 - e) - hi * u)
    return u, v, loss, external_q


def mass_bound(lo, hi, y, c, u, v, h, e, w, loss, path, side_p):
    d1, d2 = (2, u) if side_p else (u, 2)
    v1 = v if path else (1 + y / 2) * v
    for a in (Q(i, 50) for i in range(40, 81)):
        g = a * w
        lam = 1 - ((2 + 2 * c + 2 * g) if path else (1 + y + c + g)) / lo
        if lam * (u - h) < h or a + c > lo or 2 + 2 * y + c > lo + 1:
            continue
        p0 = 2 * u + 2 * y * positive(2 * h - lam * (u - h))
        b = a / 2
        n = 1 + v1 + b + d2 * c
        energy = lo + 1 - b - n / (1 - e)
        if energy <= 0:
            continue
        rmax = hi * u / (2 * (energy + b * u))
        total = hi * p0 / (2 * (energy + b * p0 / (4 + 2 * y)))
        if rmax <= 1 and 2 * rmax * n <= loss and total <= a:
            return g + d1 * c
    return None


def clip(value):
    return min(1, max(0, value))


def endpoints(lo, hi, y, capacity, u, h, e, q):
    def eta_bound(z):
        if z >= Q("0.34"):
            return e
        s2 = e / 4
        return min(h, max(e, *((9*s2/(1-s2) + (1-3*z)*l)/(2+l)
                                for l in (Q(1, 3), u))))

    def certify_interval(z0, z1):
        eta = eta_bound(z0)
        eta0 = min(eta, e / (1 - h))
        zm = (z0 + z1) / 2
        lm = (lo + hi) / 2
        derivative = lm * zm - 1 - capacity
        a = clip(derivative / (2 * y)) if y else Q(derivative > 0)

        def surplus(l, z):
            return l * (1 - eta - eta0 + (2 * a - 2) * z) - 2 * a * (1 + capacity + y * a)

        def help_gain(b, l, z):
            return b * (l - 1) * z - b*b - max(l*q, (l-b)*u) * z

        trials = (0, 1, clip((lm-1)*zm/2), clip((lm-1+u)*zm/2), clip(lm*(u-q)/u))
        b = max(trials, key=lambda x: help_gain(x, lm, zm))
        for l, z in product((lo, hi), (z0, z1)):
            v = surplus(l, z)
            if min(v, v + help_gain(b, l, z)) < 0:
                if z1 - z0 <= Q(1, 16384):
                    return False
                return certify_interval(z0, zm) and certify_interval(zm, z1)
        return True

    return certify_interval(Q(0), Q("0.34")) and certify_interval(Q("0.34"), Q(1))


def check_049_long(intervals, sqrt_upper, seven_squared, require):
    # For larger distances the bound on the mean h only decreases.
    for s2, threshold in ((Q(1, 32), Q(2, 3)), (Q(38, 1056), Q("0.669"))):
        mean_h = (4 * s2 / (1 - s2) + (1 - threshold) / 4) / Q(3, 2)
        require(("049 monochromatic edge", s2),
                distance=threshold - (1 + mean_h)**2 / 2)
    require("049 multiple monochromatic edges", diameter=Q(1, 32) - seven_squared(Q(8)),
            maximum=Q(38, 1056) - seven_squared(Q(11)),
            perimeter=Q("0.007") - (4 + 3 * Q("0.669") - 6),
            reserve=5 * (Q(1, 32) - Q(1, 96)) - Q("0.007"))

    rho_ranges = ((5, 6, "0.25"), (6, Q("6.9"), "0.30"), (Q("6.9"), Q("7.2"), "0.26"),
                  (Q("7.2"), 8, "0.22"), (8, 11, "0"))
    for left, right, rho_text in rho_ranges:
        rho = Q(rho_text)
        for lo, hi in intervals(Q(left), Q(right), int((right - left) * 100)):
            s2 = seven_squared(hi)
            if s2 <= Q(1, 36):
                s = (1 + sqrt_upper(1 - 30 / (hi * (hi + 1)))) / 10
                s2 = s*s
            else:
                s = sqrt_upper(s2)
            h, e = s / (1 - s), 4 * s2
            u, v, loss, external_q = common_checks(lo, hi, h, e, rho, require)
            t = 1 + 6 / (hi - 5)
            w = min(u, (1 + u)*h/(1-e), e*((1+u)/(1-e))**2)
            y_ranges = ((1, 1), (Q(1, 2), Q(1, 2)), (Q(1, 3), Q(1, 3)),
                        (Q(1, 5), Q(1, 4)), (Q(1, 10), Q(1, 6)), (0, Q(1, 10)))
            for path, side_p in product((False, True), repeat=2):
                j = 2 if path else 0
                for y0, y1 in y_ranges:
                    c = rho * positive(1 - y0 * (t - j - 1) / 2)
                    label = ("049 path" if path else "049 rim", "P" if side_p else "Q",
                             lo, hi, y0, y1)
                    if c:
                        v1 = v if path else (1 + y1 / 2) * v
                        margin = (Q("0.35") * lo - 1 - c - (0 if path else y1) if side_p
                                  else Q("0.35") * (lo + 1) - 1 - v1 - c)
                        require(label, site_x=margin, shift_monotonicity=t - j - 1)
                    if path:
                        require(label, outer_edges=lo - 4*y1,
                                inner_edges=2 - 4*y1 if y1 < 1 else 0)
                    capacity = mass_bound(lo, hi, y1, c, u, v, h, e, w, loss, path, side_p)
                    if capacity is None:
                        raise ValueError(f"{label}: no feasible mass bound")
                    if path and not endpoints(lo, hi, y1, capacity, u, h, e, external_q):
                        raise ValueError(f"{label}: no feasible endpoint masses")
