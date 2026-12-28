"""Finite range transitions and algebraic checks for the packing theorem."""

from fractions import Fraction as Q
from itertools import pairwise

from diameter_geometry import Polynomial
from diameter_ranges import perimeter, require


def check_transitions(verified, excess_bound):
    early = [(Q(".250"), Q(".277"), Q(2)), (Q(".277"), Q(".2831"), Q("2.05")),
             (Q(".2831"), Q(".287"), Q("2.10")), *verified["065"]]
    between = [(max(lo, Q(".327")), hi, z) for lo, hi, z in verified["058"] if Q(".327") < hi <= Q(".360")]
    for k, ranges, start, end in ((3, early, Q(".250"), Q(".327")), (5, between, Q(".327"), Q(".360"))):
        previous = start
        for lo, hi, z in ranges:
            require(previous == lo < hi and z >= 2, f"067: missing interval for k={k}")
            previous = hi
            if lo != Q(1, 4):
                require(perimeter(z, lo) < excess_bound(k, lo), f"067: nonstrict transition for k={k} at {lo}")
            else:
                require(z == 2, "067: expected M_2 on the first interval")
        require(previous == end, f"067: incomplete transition for k={k}")
    s = Q(".382")
    require(6 * (2 * s - Q(1, 2))**2 > (3 * s - Q(1, 2))**2 and 30 * s > 9,
            "066: seven-cycle end bound")
    require(excess_bound(4, Q(".402")) > 1 and excess_bound(5, Q(".389")) > 1,
            "066: nine-cycle or path end bound")


def check_three_sites():
    s = Polynomial.linear((1, 0, 0))
    h, x, y = (Polynomial.linear(values) for values in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))

    def identity(difference):
        # Compare actual monomial coefficients, including all lower degrees.
        require(all(coefficient == 0 for coefficient in difference.terms.values()), "067: three-site identity")


    # Substitute a=1/(2s), U=1/(2(1-s)); cancel 1-s before clearing denominators.
    identity((1 - s * s) + 2 * s * (1 + s) - (1 + s) * (1 + s))
    identity((1 + s) * (1 - s) - (1 - s * s))
    # Multiply the Ptolemy slack formula by H to clear its denominator.
    identity(2 * h - (1 + x) * (h - y) - (1 + y) * (h - x)
             - ((1 - h) * (x + y) + 2 * x * y))


def check_profiles():
    count = 0
    for number in range(1, 18):
        for start in range(14):
            lengths = [4 + 2 * ((start + i) % 14) for i in range(number)]
            total = sum(lengths)
            for nu in range(number // 2 + 1):
                colours = {"AB": 0, "AS": 0, "BS": 0}
                paths = []
                for i, length in enumerate(lengths):
                    if i < 2 * nu:
                        if i % 2 == 0:
                            # Two paths of odd length from A to B.
                            paths.extend("AB" * ((n + 1) // 2) for n in (1, length - 1))
                        else:
                            # The first internal site of each even path is S.
                            paths.extend("AS" + "BA" * ((n - 2) // 2) + "B" for n in (2, length - 2))
                    else:
                        paths.append("AB" * (length // 2) + "A")
                for path in paths:
                    for a, b in pairwise(path):
                        colours["".join(sorted((a, b)))] += 1
                b = 2 * nu
                s = Q(b, 2 * (total - 2 * b))
                require(total >= 4 * b and (colours["AB"], colours["AS"], colours["BS"]) == (total - 2 * b, b, b),
                        "067: unexpected counts in mixed even-length construction")
                value = colours["AB"] * (1 - s**2) + (colours["AS"] + colours["BS"]) * (1 + s) / 2
                require(value == total - b + Q(b * b, 4 * (total - 2 * b)), "067: mixed even-length objective")
                count += 1
    return count


def check_packing(verified, excess_bound):
    check_transitions(verified, excess_bound)
    check_three_sites()
    count = check_profiles()
    print(f"067: exact range transitions, three-site identities, {count} mixed profiles")
