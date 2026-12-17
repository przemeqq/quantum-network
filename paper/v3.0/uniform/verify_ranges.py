#!/usr/bin/env python3
"""Verify the examples and numerical bounds for cross-distance ranges."""

from fractions import Fraction
from itertools import permutations
from math import prod


SCALE = 100_000
TARGET = Fraction(11, 20)
POSITIONS = range(6)

# Triangle count, sides of R, two side lengths of Q (e,f,f), columns
# of cross-distances (U,U,V), then the expected scaled budget and range.
EXAMPLES = (
    (7, (74316, 79242, 66203), (71218, 71218),
     (56281, 47020, 50137), (56281, 47020, 50137), 54994, 9261),
    (8, (74338, 78266, 68562), (71020, 71020),
     (54894, 48088, 50629), (54894, 48088, 50629), 54990, 6806),
    (9, (74316, 77037, 70784), (70798, 70798),
     (53508, 49165, 50965), (53508, 49165, 50965), 54996, 4343),
    (7, (74797, 76558, 67779), (68693, 72899),
     (48533, 52934, 54180), (61201, 45599, 46672), 54991, 15602),
    (8, (74564, 76379, 70074), (69818, 71744),
     (50801, 51239, 52486), (56921, 47893, 49058), 54997, 9028),
    (9, (74204, 76474, 71348), (69305, 71655),
     (52499, 48980, 50478), (54279, 50640, 52190), 54999, 5299),
)

# Triangle count, bound on 6(h+1/2), masses q and k, proposed range bound.
BOUNDS = (
    (7, "6.106", "0.7388", "0.22", "0.105"),
    (8, "6.095", "0.58415", "0.14", "0.078"),
    (9, "6.087", "0.48228", "0.09", "0.051"),
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def determinant(matrix, size):
    """Evaluate the leading principal determinant by the Leibniz formula."""
    total = 0
    for order in permutations(range(size)):
        inversions = sum(order[i] > order[j] for i in range(size) for j in range(i + 1, size))
        total += (-1)**inversions * prod(matrix[i][j] for i, j in enumerate(order))
    return total


def verify_example(t, sides_r, sides_q, u, v, expected_budget, expected_range):
    a, b, c = sides_r
    e, f = sides_q
    d = (
        (0, a, b, u[0], u[0], v[0]),
        (a, 0, c, u[1], u[1], v[1]),
        (b, c, 0, u[2], u[2], v[2]),
        (u[0], u[1], u[2], 0, e, f),
        (u[0], u[1], u[2], e, 0, f),
        (v[0], v[1], v[2], f, f, 0),
    )
    columns = 3 if u == v else 2
    context = f"t={t}, {columns} identical columns"
    require(all(d[i][i] == 0 for i in POSITIONS), f"{context}: nonzero diagonal")
    require(all(0 < d[i][j] < SCALE and d[i][j] == d[j][i]
                for i, j in permutations(POSITIONS, 2)), f"{context}: invalid distances")
    require(all(d[i][j] + d[j][k] > d[i][k]
                for i, j, k in permutations(POSITIONS, 3)), f"{context}: triangle inequality")
    require(all(d[i][k] * d[j][l] + d[i][l] * d[j][k] > d[i][j] * d[k][l]
                for i, j, k, l in permutations(POSITIONS, 4)), f"{context}: Ptolemy inequality")

    # Positive definiteness of the scaled matrix (1 - 2*d) implies the weight inequality.
    gram = [[SCALE - 2 * entry for entry in row] for row in d]
    require(all(determinant(gram, k) > 0 for k in range(1, 7)),
            f"{context}: weight matrix is not positive definite")
    s = Fraction(9, 4) - Fraction(a + b + c, SCALE)
    y = Fraction(9, 4) - Fraction(e + 2 * f, SCALE)
    budget = (t - 3) * s + 3 * y
    spread = Fraction(max(u + v) - min(u + v), SCALE)
    require(0 < s <= y and budget < TARGET, f"{context}: deficit conditions failed")
    require(budget * SCALE == expected_budget and spread * SCALE == expected_range,
            f"{context}: wrong budget or range")

    if columns == 3:
        # These intervals are preserved by mixing rows of R and ensure
        # Ptolemy for every quadruple with three positions in R.
        require(e == f, f"{context}: the interpolation uses equal sides in Q")
        require(all(66 * SCALE <= 100 * side <= 80 * SCALE for side in sides_r),
                f"{context}: a side falls outside the interpolation interval")
        require(all(47 * SCALE <= 100 * entry <= 57 * SCALE for entry in u),
                f"{context}: a cross-distance falls outside the interpolation interval")
    print(f"{context}: verified range {spread}, budget {budget}")


def verify_upper_bounds():
    lower_b = Fraction("0.6888")
    lower_h = Fraction("0.508")
    upper_h = Fraction("0.518")
    total_deficit = TARGET / 3
    require(Fraction(3, 4) - total_deficit / 3 > lower_b, "lower bound on b failed")
    require(Fraction(27, 16) - 3 * total_deficit / 4 == Fraction("1.55")
            and Fraction("1.55") > 6 * lower_h**2, "lower bound on h failed")
    require(Fraction(8, 3) * lower_h >= Fraction("1.35")
            and Fraction(8, 9) <= Fraction("0.89"), "lower bound on 2*x0/b failed")
    require(2 * upper_h**2 / lower_b < Fraction("0.78")
            and 2 * upper_h / (3 * lower_b) < Fraction("0.51")
            and Fraction(4, 9) / lower_b > Fraction("0.64"), "upper bound on a+- failed")
    require(80 * 57 < 2 * 66 * 47, "interpolation bounds do not imply Ptolemy")

    for t, d_bound, q, k, threshold in BOUNDS:
        g = t - 3
        d_bound, q, k, threshold = map(Fraction, (d_bound, q, k, threshold))
        context = f"t={t}, upper range bound"
        # 6(h+1/2) <= 6 + (2*TARGET/3)/sqrt(3*g).
        require(d_bound > 6 and (d_bound - 6)**2 * 3 * g >= (2 * TARGET / 3)**2
                and d_bound < 6 * (upper_h + Fraction(1, 2)), f"{context}: bound on h failed")
        require(q > 0 and 0 < k < 1 and threshold > 0, f"{context}: invalid weights or range")
        a = 9 * q / d_bound
        require(a * lower_b > k, f"{context}: slack coefficient is not positive")
        m = max((1 + 3 * a / 4) / g, (q * q + 3 * a / 4) / 3)
        quadratic = a / 2 - Fraction("0.89") * k + Fraction("0.64") * k**2
        linear = (3 * q + Fraction("1.35")) * k - Fraction("0.51") * k**2
        constant = 3 * a / 16 - Fraction("0.78") * k**2 - TARGET * m
        value = (quadratic * threshold + linear) * threshold + constant
        require(quadratic > 0 and linear > 0 and value > 0,
                f"{context}: polynomial does not exclude the proposed range")
        print(f"{context}: verified range < {threshold}, polynomial value {value}")

    # The quadratic form in sqrt(s),sqrt(y) used to exclude t >= 10.
    scale = Fraction(5, 44)
    diagonal_s = 7 * scale - Fraction(1, 4)
    diagonal_y = 3 * scale - Fraction(1, 4)
    determinant_ten = diagonal_s * diagonal_y - Fraction(2, 9)**2
    require(diagonal_s == Fraction(6, 11) and diagonal_y == Fraction(1, 11)
            and determinant_ten == Fraction(2, 9801) and scale * TARGET == Fraction(1, 16),
            "the t >= 10 exclusion constants failed")
    print("t>=10, three identical columns: verified the exclusion constants")


def main():
    for example in EXAMPLES:
        verify_example(*example)
    verify_upper_bounds()


if __name__ == "__main__":
    main()
