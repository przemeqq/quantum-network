"""Exact bounds used in the small-parameter triple argument."""

from fractions import Fraction as Q
from itertools import combinations, product


def check(label, actual, bound, *, strict=False):
    if actual > bound or (strict and actual == bound):
        raise ValueError(f"{label}: bound {bound} fails at value {actual}")


def quadratic_min(a, b, c, left, right):
    stationary = min(right, max(left, -b / (2 * a)))
    return (a * stationary + b) * stationary + c


def rectangle_max(xs, ys, function):
    return max(function(x, y) for x, y in product(xs, ys))


def verify_small():
    q = Q(1, 7)
    a = q / 2
    H, U = Q("0.1"), Q("0.55")
    E, G = 2 * q**2, Q("1.52") * q
    diameter = 1 - E / 4
    eta = Q(3, 4)
    B0 = (1 - 3 * q) / 2
    v = Q(1, 2) - Q(21, 8) * q - 4 * q**2

    check("site height bound", a + 5*a**2, H * diameter)
    check("sum of g_C bounds divided by q", 1 + a, Q("1.52") * (1 - 2*q) * diameter)
    check("outside neighbor length", G, Q(1, 3) - U*H, strict=True)
    check("middle site length", G + H, 2*(1 - H) / 3, strict=True)
    check("monochromatic edge", G, 2*Q("0.45")*Q("0.35"), strict=True)
    check("blocked endpoint contribution", 0, v, strict=True)
    cap = Q(1, 2) + U/2
    check("unassigned correction", cap*E, Q("0.05")*(1 - E), strict=True)

    # After bounding q by 1/7, check the two lower quadratics on
    # the entire interval of d', including their stationary points.
    check("assigned correction, t_J coefficient", 0,
          quadratic_min(Q(6, 35), -Q(1, 28), Q("0.035"), 0, U), strict=True)
    check("assigned correction, h_J coefficient", 0,
          quadratic_min(Q("0.3"), -Q("0.2") - 3*q/4, Q("0.10"), 0, U),
          strict=True)
    check("assigned correction, lower coefficient", Q("0.15"), v + q*eta)
    check("assigned correction, endpoint lower bound", Q("0.035"),
          v + q*eta + B0 - Q("0.4"))
    theta_min = Q("0.8") - Q("0.6")*U
    check("assigned correction, xi coefficient", Q("0.2"),
          min(theta_min/2, q*eta + theta_min*B0))

    def pair_cost(c, d):
        return c*max(0, d-H) + d*max(0, c-H)

    small = (0, H, 3*H)
    check("side choice, two short sides", rectangle_max(
        small, small, lambda c, d: Q("0.8")*c + Q("1.5")*d - Q("0.45")
        - 5*pair_cost(c, d)), 0)
    # Split the positive-part requirement into both affine branches.
    for gain in (lambda c, d: 0, lambda c, d: Q("0.8")*c + d/2 - Q("0.45")):
        check("side choice, one long side", rectangle_max(
            (3*H, U), small + (U,),
            lambda c, d: d + gain(c, d) - 5*pair_cost(c, d)), 0)

    check("length-three path coefficient", Q(21, 8)*q + 6*q**2, Q(1, 2))
    check("triangle total length coefficient", 1/(1-H) + Q(1, 4), Q("1.37"),
          strict=True)
    check("path total length coefficient", 1/(1-H) + Q(1, 2), Q("1.62"),
          strict=True)
    for count in (2, 3):
        # The cost is separately affine between 0, H and 1. Symmetry
        # lets us use only sorted vertices of the product grid.
        bound = max(
            sum(lengths) - sum(
                (x*y - min(x, H)*min(y, H)) / (1 - H)
                for x, y in combinations(lengths, 2)
            )
            for lengths in product((0, H, 1), repeat=count)
            if tuple(sorted(lengths)) == lengths
        )
        check(f"projected length bound for {count} sites", bound, 1)

    check("triangle correction coefficient", 2*q*cap, Q("0.3"))
    check("path correction coefficient", Q("0.586"),
          Q("1.5") - Q("0.625")*U - Q("0.375")*Q("1.52"))
    check("path correction denominator", Q("0.57")*q, Q("0.096"))
    check("path main-site contribution", Q("0.335")*q, Q("0.05"))
    check("path mass lower bound", Q("0.565"), 1 - 2*G)
    check("path remaining correction", (Q("0.57")/Q("0.565") - B0)*U,
          1 - Q("0.57"), strict=True)
    check("path affine bound, constant", Q("0.8125")*U, Q("0.45"))
    check("path affine bound, slope", Q("0.8125")*Q("1.62"), Q("2.5"))
    limit = max(sum(lengths) - Q("2.5")*sum(pair_cost(x, y)
                for x, y in combinations(lengths, 2))
                for lengths in product((0, H, Q(1, 2)), repeat=3)
                if tuple(sorted(lengths)) == lengths)
    check("triangle correction bound", limit, Q(1, 2))
    check("triangle with a long side", Q("0.575") + Q("1.37")*G, Q("0.88"),
          strict=True)
    print("085: rational bounds and corner calculations")


if __name__ == "__main__":
    verify_small()
