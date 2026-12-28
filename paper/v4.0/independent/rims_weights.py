"""Independent checks of the weights table for large pentagon families."""

from fractions import Fraction as Q
from itertools import product


U, H, A, COST = map(Q, (".632", ".264", ".394", "5.56"))


def forms(point):
    lj, hj, lk, hk, ly, hy, bj, bk, rho = point
    neighbours = ((lj, hj, bj), (lk, hk, bk))
    growth = tuple(h - A * l for l, h in ((lj, hj), (lk, hk), (ly, hy)))
    boundary = tuple((1 - H) * l - h - loss
                     for length, excess, loss in neighbours
                     for l, h in ((length, excess), (ly, hy)))
    triangle = tuple(l - h - U * hy - loss for l, h, loss in neighbours)
    comparison = tuple(rho - 2 * l for l, _, _ in neighbours)
    special = (hy - ly, *(l - h + Q(".36") * ly - Q(".68") * hy - loss for l, h, loss in neighbours))
    return growth + boundary + triangle + comparison + special


def three_sites(point, L, X, Y, masses):
    lj, hj, lk, hk, ly, hy, bj, bk, rho = point
    u, v, w = masses
    if u + v > L or w > L - 1:
        raise ValueError("023: negative base mass")
    # Compute L*F directly from the energy inequality with xi and R eliminated.
    slack = w * ((L - u - v) * hy + (u + v - 1 - w) * ly) - u * v * rho
    for mass, x, other, l, h, loss in ((u, X, Y, lj, hj, bj), (v, Y, X, lk, hk, bk)):
        remaining = L - mass - (L - 1 - w) * other
        if remaining < 0:
            raise ValueError("023: negative coefficient in elimination of xi")
        slack += (mass * (L - 1 - w) - x * remaining) * h
        slack += mass * (w - mass) * l + (L - mass * w) * loss
    return slack / L


def check(path):
    bases = [tuple(int(axis == j) for j in range(9)) for axis in range(9)]
    specs = {
        1: ((Q(3, 4), Q(1, 4), Q(3, 4)), 18, lambda point: point[1]),
        2: ((Q(1, 2),) * 3, 18, lambda point: point[5]),
        3: ((Q(3, 4),) * 3, 20, lambda point: point[1] + point[3] - point[8]),
    }
    corners = {"0": Q(0), "U": U}
    expected = {(target, x, "U") for target, x in product(specs, corners)} | {(1, "U", "0")}
    for row in path.read_text(encoding="ascii").splitlines():
        label, x, y, *raw_weights = row.split()
        target = int(label)
        if (target, x, y) not in expected:
            raise ValueError(f"023: unexpected or duplicate row {target}, {x}, {y}")
        expected.remove((target, x, y))
        masses, cost, fee = specs[target]
        weights = tuple(Q(int(value), 100) for value in raw_weights)
        if (len(weights) != 14 or min(weights) < 0 or COST * sum(weights[:3]) > cost
                or (target != 3 and any(weights[-2:]))):
            raise ValueError(f"023: inadmissible weights in row {target}, {x}, {y}")
        for axis, point in enumerate(bases):
            witness = sum(weight * form for weight, form in zip(weights, forms(point), strict=True))
            for L in (Q(3), Q("3.086")):
                if witness + three_sites(point, L, corners[x], corners[y], masses) < fee(point):
                    raise ValueError(f"023: row {target}, {x}, {y}, L={L}, coefficient {axis + 1}")
    if expected:
        raise ValueError(f"023: missing corners {sorted(expected)}")
    print("023: 7 rows, 14 endpoint comparisons", flush=True)
