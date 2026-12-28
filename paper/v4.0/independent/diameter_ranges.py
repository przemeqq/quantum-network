"""Independent checks of the triangle and polyhedron diameter certificates."""

import ast
from fractions import Fraction as Q
from math import isqrt

from diameter_geometry import Polynomial, fits, integer_points, maximum, quarter, triangle_cover, vertices


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def perimeter(z, s):
    return ((z + 1) * s**2 + 1 / (4 * z)) / (1 - s**2)


def neighbours(s, upper, extended):
    h = s / (1 - s)
    c = 4 * s**2 / (1 - s**2)
    cuts = [Q(i, 20) for i in range(7)] + [Q(1, 3)]
    if extended:
        cuts += [Q(i, 50) for i in range(18, 25)] + [Q(i, 20) for i in range(10, 15)]
    else:
        cuts += [Q(2, 5), Q(1, 2), Q(3, 5)]
    cuts.append(upper)
    require(all(a < b for a, b in zip(cuts, cuts[1:])), "unordered neighbour layers")
    result = []
    for lo, hi in zip(cuts, cuts[1:]):
        e = 4 * s**2 if hi <= Q(1, 3) else h
        points = vertices([
            (-1, 0, 0, 0), (1, 0, 0, h), (0, -1, 0, 0), (0, 0, -1, 0),
            (-upper, 0, 1, 0), (-1, -1, 0, -lo), (1, 1, 0, hi),
            (1, 2, 0, 1), (1, -1, 0, 4 * s**2), (hi, 1, -1 - hi, hi * c),
            (-e, 1 - e, -1, 0),
        ])
        if points:
            result.append((hi, integer_points(points)))
    require(result and (0, 0, 0, 1) in result[0][1], "missing inactive side")
    return result


def positive_part(poly, values):
    if min(values) >= 0:
        return poly
    require(max(values) <= 0, "triangle straddles a break line")
    return Polynomial()


def side_terms(z, scale, x, y, r, q, weight, penalty):
    xi = scale * (z - r * (1 + weight * q)) - penalty
    transfer = scale * r
    cross = (1 - (1 - weight) * q) * y
    return xi, xi * x - transfer * (z - r - q - cross), transfer * (r + weight * q + cross)


def check_high():
    points = integer_points(vertices([
        (-1, 0, 0, 0), (1, 0, 0, Q(1, 3)), (0, -1, 0, 0), (0, 0, -1, 0),
        (Q(-2, 3), 0, 1, 0), (1, Q(3, 2), Q(-5, 2), Q(4, 15)),
        (-1, 3, -4, 0), (0, 1, Q(-25, 11), Q(1, 45)),
    ]))
    cells = triangle_cover(Q(2, 3), Q(1, 3), Q(3, 4))
    require(len(points) == 9 and len(cells) == 10, "unexpected 051 cover")
    for tri in cells:
        x_vals, y_vals = zip(*tri)
        X, Y = Polynomial.linear(x_vals), Polynomial.linear(y_vals)
        tau = Q(3, 2) if max(a + b for a, b in tri) <= Q(3, 4) else Q(13, 10)
        scale = 1 + Y / 2
        right = Y * positive_part(X + Y - Q(1, 3), [a + b - Q(1, 3) for a, b in tri])
        sides = []
        for x, y, samples, penalty in ((X, Y, x_vals, 0), (Y, X, y_vals, X - Y)):
            T, A, B = side_terms(2, scale, x, y, tau * x, tau * y, Q(1, 2), penalty)
            # The manuscript gives an analytic lower bound on T.
            require(all(tau * sample <= 1 for sample in samples), "051 transfer exceeds one")
            slope = positive_part(1 - 2 * x, [1 - 2 * sample for sample in samples])
            sides.append((A, B - T * slope, -2 * scale))
        for cap, *row in zip(*(p.coefficients(4) for p in (right, *sides[0], *sides[1])), strict=True):
            require(cap >= maximum(row[:3], points) + maximum(row[3:], points),
                    f"051 inequality fails on {tri}")
    print("051: 10 triangles, 9 neighbour vertices, 15 coefficients")


def trial_triangle(tri, z, lower, upper, layers, params, degree, endpoint=None):
    """Use the final inequality in the manuscript, coefficient by coefficient."""
    alt, sharp, p, o, weight, gamma, mode = params
    if not (alt in (0, 1) and sharp in (0, 1, 2) and mode in (0, 1) and
            0 <= gamma <= z - 1 and 0 <= weight <= 1 and min(p, o) >= 0):
        return False
    if any(p * a + o * b > z or weight * p * a > 1 or (1 - weight) * o * b > 1
           for a, b in tri):
        return False
    legacy = degree == 4
    if legacy and any(p * a > 1 or o * b > 1 for a, b in tri):
        return False
    H = upper / (1 - upper)
    U = (1 + H) / 2
    C = 4 * upper**2 / (1 - upper**2)
    initial = perimeter(z, lower)
    final = perimeter(z, upper)
    x_vals, y_vals = zip(*tri)
    X, Y = Polynomial.linear(x_vals), Polynomial.linear(y_vals)
    r, q = p * X, o * Y
    scale = Polynomial(1) if alt else 1 + Y / z
    delta = X if alt else X - Y
    base = X - H if alt else positive_part(X + Y - final, [a + b - final for a, b in tri])
    right = (z - 1) * Y * base

    def adjusted_terms(x, y, samples, others, own_mass, other_mass, lam, penalty):
        T, A, B = side_terms(z, scale, x, y, own_mass, other_mass, lam, penalty)
        repair = Polynomial()
        if sharp == 0:
            slope = positive_part(1 - 2 * x, [1 - 2 * a for a in samples])
        elif sharp == 1:
            A0 = initial - y + y * (x + y - initial) / (1 + U)
            K0 = x * (1 - y / (1 + U))
            slope = 1 - 2 * x + A0 - K0 * H
            repair = T * K0
        else:
            edge_upper, h_sum = endpoint
            a, b = min(samples), max(others)
            loss = edge_upper - initial
            h_lower = max(0, h_sum - b, (a * (1 - C) - (1 + a) * loss) / (1 - a))
            slope = 1 - 2 * x + h_lower
        return T, A, B - T * slope, repair

    T_a, A_a, B_a, adjustment_a = adjusted_terms(X, Y, x_vals, y_vals, r, q, weight, 0)
    T_b, A_b, B_b, adjustment_b = adjusted_terms(Y, X, y_vals, x_vals, q, r, 1 - weight, (z - 1) * delta)
    if min((*T_a.coefficients(degree), *T_b.coefficients(degree))) < 0:
        return False
    if gamma:
        lower_h = initial - Y + Y * (X + Y - initial) / (1 + U) if mode else 2 * X - 1
        right += gamma * scale * (z * lower_h - 2 * X - Y + initial - gamma * X)
        if mode:
            A_a += gamma * scale * z * X * (1 - Y / (1 + U))
        B_a -= gamma * scale * r
        A_b += gamma * scale * q
    polynomials = (right, A_a, B_a, adjustment_a, A_b, B_b, adjustment_b,
                   -z * scale, scale, scale * r, scale * q, scale * (Y + gamma * X))
    budgets = []
    for cap, a_h, a_t, a_layer, b_h, b_t, b_layer, beta, n, nr, nq, cost in zip(
        *(poly.coefficients(degree) for poly in polynomials), strict=True,
    ):
        biggest = max(maximum((b_h, b_t - b_layer * max(0, H - u), beta), group) for u, group in layers)
        budgets.append((cap - biggest, a_h, a_t, a_layer, beta, n, nr, nq, cost))

    trial_masses = [Q(0), Q(1, 20), Q(1, 10), Q(1, 5)]
    if not legacy:
        trial_masses += [Q(3, 10), Q(2, 5)]
    for u, group in layers:
        for alpha in trial_masses:
            if alpha:
                if legacy:
                    permitted = u <= Q(1, 3) and all(2 * alpha + o * b <= p * a for a, b in tri)
                else:
                    permitted = alpha + gamma <= z - 1 and all(
                        z - 1 - alpha - o * b >= 0 and
                        (z - 1 - alpha - o * b) * max(0, 1 / u - 2) >= 1 + alpha - p * a
                        for a, b in tri
                    )
                if not permitted:
                    break
            base_mass = 1 if legacy else z - 1
            for cap, h, t, adjust, beta, n, nr, nq, cost in budgets:
                change = alpha * ((n * (base_mass - alpha) - nq) / u + nr)
                if not fits((h, t - adjust * max(0, H - u) - change, beta + change),
                            cap - 2 * alpha * cost, group):
                    break
            else:
                break
        else:
            return False
        if alpha and not permitted:
            return False
    return True


def check_further():
    for ratio in (Q(1, 15), Q(9, 100)):
        cut = (17 + 25 * ratio) / 24
        require((1 + (9 * ratio + 1 - cut) / 4)**2 / 2 < cut, "054 monochromatic bound")
    candidates = ((130, 140, 2), (120, 120, 1), (110, 140, 2), (110, 105, 1), (140, 140, 0),
                  (110, 120, 1), (120, 140, 2), (110, 105, 2), (140, 160, 0))
    for v, end, expected in (("2", ".277", 42), ("2.05", ".2831", 45), ("2.1", ".287", 39)):
        z, s = Q(v), Q(end)
        require(s**2 / (1 - s**2) <= Q(9, 100), "054 upper ratio exceeds monochromatic check")
        upper = 1 / (2 * (1 - s))
        layers = neighbours(s, upper, extended=False)
        cells = triangle_cover(upper, perimeter(z, s))
        require(len(cells) == 6, "054 unexpected initial triangle count")
        pending = [(tri, 0) for tri in cells]
        leaves = 0
        while pending:
            tri, depth = pending.pop()
            if any(trial_triangle(tri, z, Q(1, 4), s, layers, (0, 0, Q(p, 100), Q(o, 100), Q(lam, 2), 0, 0), 4)
                   for p, o, lam in candidates):
                leaves += 1
            else:
                require(depth < 2, f"054 failed on a second-level triangle at {end}")
                pending.extend((child, depth + 1) for child in quarter(tri))
        require(leaves == expected, f"054 unexpected leaf count at {end}: {leaves}")
        print(f"054 z={v}, s up to {end}: {leaves} triangles")


def witnesses(path):
    """Read only the two literal certificate tables, with no executable evaluation."""
    result = {}
    for node in ast.parse(path.read_text(encoding="utf-8-sig")).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            key = getattr(node.targets[0], "id", None)
            if key in {"ROWS", "PARAMS"}:
                require(key not in result, f"duplicate certificate table {key}")
                result[key] = ast.literal_eval(node.value)
    return result["ROWS"], result["PARAMS"]


def check_extended(data, monochrome_bound):
    verified = {}
    for label, name, endpoint in (("058", "058-srednica-ogolna", ".381"),
                                  ("065", "065-dodatkowe-przedzialy", ".327")):
        intervals, parameters = witnesses(data / name / "sprawdz.py")
        expected = (
            ("2.5", ".310"), ("2.82", ".325"), ("2.93", ".335"), ("3.25", ".345"),
            ("3.48", ".360"), ("3.85", ".370"), ("3.96", ".374"), ("4", ".381"),
        ) if label == "058" else (
            ("2.294", ".300"), ("2.396", ".310"), ("2.473", ".320"), ("2.55", ".325"),
            ("2.588", ".326"), ("2.596", ".327"),
        )
        expected = tuple((Q(z), Q(s)) for z, s in expected)
        start, previous_z = Q(".287"), Q("2.1")
        reported = []
        leaves_by_row = []
        for i, (v, s_hi, s_lo, encoding) in enumerate(intervals):
            z, hi, lo = map(Q, (v, s_hi, s_lo))
            require(z >= previous_z and start == lo < hi <= Q(endpoint), f"{label}: interval gap or order")
            if i + 1 == len(intervals) or z != Q(intervals[i + 1][0]):
                reported.append((z, hi))
            start, previous_z = hi, z
            for s in (lo, hi):
                ratio = s**2 / (1 - s**2)
                cut = (2 + perimeter(z, s)) / 3
                require(0 < cut < 1 and monochrome_bound(ratio, cut) < cut,
                        f"{label}: monochromatic bound on {s}")
            upper = 1 / (2 * (1 - hi))
            initial, final = perimeter(z, lo), perimeter(z, hi)
            ratio = hi**2 / (1 - hi**2)
            # Solve (constant - p)^2 = 18*p for its smaller root.
            # Rounding its square root down gives an upper bound on p.
            constant = 4 + Q(25, 4) * ratio
            precision = 10**12
            discriminant = 81 + 18 * constant
            root_lower = Q(isqrt(int(discriminant * precision**2)), precision)
            above = constant + 9 - root_lower
            require(initial <= above <= 1 and monochrome_bound(ratio, above) <= above,
                    f"{label}: invalid upper bound on edge ab")
            sqrt_lower = Q(isqrt(int(2 * initial * 10**14)), 10**7)
            require(sqrt_lower**2 <= 2 * initial, f"{label}: invalid lower bound on h_a+h_b")
            layers = neighbours(hi, upper, extended=True)
            pending = list(reversed(triangle_cover(upper, final)))
            leaves = 0
            for tag in encoding:
                require(pending, f"{label}: surplus triangle tag at {s_hi}")
                tri = pending.pop()
                if tag == "-":
                    pending.extend(reversed(quarter(tri)))
                    continue
                if tag == ".":
                    passed = all(a + b <= initial for a, b in tri)
                else:
                    alt, sharp, p, o, weight, gamma, mode = parameters[tag]
                    require(label != "065" or (sharp in (0, 1) and gamma == 0), "065: unexpected transfer mode")
                    passed = trial_triangle(tri, z, lo, hi, layers,
                                            (alt, sharp, Q(p, 100), Q(o, 100), Q(weight, 2), Q(gamma, 10), mode),
                                            5, (above, 2 * sqrt_lower - 2))
                require(passed, f"{label}: invalid leaf {leaves + 1} ({tag}) at {s_hi}")
                leaves += 1
            require(not pending, f"{label}: incomplete triangle tree at {s_hi}")
            leaves_by_row.append(leaves)
            verified.setdefault(label, []).append((lo, hi, z))
        require(tuple(reported) == expected, f"{label}: ranges do not match the manuscript")
        if label == "065":
            require(leaves_by_row == [15, 18, 62, 50, 29, 32], "065: unexpected leaf counts")
        print(f"{label}: {len(intervals)} intervals, {sum(leaves_by_row)} leaves")
    return verified
