"""Independent exact verifier for certificates 023, 035 and 040."""

import gzip
from dataclasses import dataclass
from fractions import Fraction as Q
from pathlib import Path


DATA = Path(__file__).resolve().parents[1] / "data"
HALF = Q(1, 2)
S_MIN, S_MAX = Q(".01"), Q(".28")
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijk"
MASS = {letter: Q(23 + 3 * i, 100) for i, letter in enumerate(ALPHABET)}


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


class Tree:
    def __init__(self, stream, label):
        self.lines = enumerate(stream, 1)
        self.label = label
        self.line = 0

    def read(self):
        item = next(self.lines, None)
        require(item is not None, f"{self.label}: premature end of certificate")
        self.line, value = item
        return value.split()

    def verify(self, condition, detail):
        require(condition, f"{self.label} line {self.line}: {detail}")

    def end(self):
        self.verify(next(self.lines, None) is None, "surplus rows")


@dataclass(frozen=True)
class Interval:
    lo: Q
    hi: Q

    @property
    def width(self):
        return self.hi - self.lo

    def split(self):
        mid = (self.lo + self.hi) / 2
        return Interval(self.lo, mid), Interval(mid, self.hi)

    def clip(self, lo, hi):
        return Interval(max(self.lo, lo), min(self.hi, hi))


@dataclass(frozen=True)
class Diameter:
    L: Q
    H: Q
    U: Q
    minimum: Q
    maximum: Q
    mass_bound: Q
    outside: Q
    cap: Q


def excess(s, mass):
    square = s * s
    return ((mass + 1) * square + 1 / (4 * mass)) / (1 - square)


def best_excess(s):
    return excess(s, max(Q(2), 1 / (2 * s)))


def diameter_interval(t, k, interval, z, tree):
    a, b = interval.lo, interval.hi
    L = 3 + Q(4, t - 1)
    H = b / (1 - b)
    U = (1 + H) / 2
    pivot = max(a, min(b, 1 / (2 * L)))
    m_over_k = 2 + Q(1, k)
    outside = Q(t - 2 * k - 1, k) * (excess(pivot, L) - best_excess(pivot))
    cap = z / (z - 2) * (max(m_over_k * excess(s, z) - 2 * excess(s, L) for s in (a, b)) - outside)
    tree.verify(0 < H <= Q(2, 5) and outside >= 0, "invalid diameter bounds")
    return Diameter(L, H, U, excess(a, L), excess(b, L), best_excess(b), outside, cap)


def diameter_sections(tree, t, k, partitions):
    L = 3 + Q(4, t - 1)
    target = 1 / (L * (L + 1))
    tree.verify(S_MIN < target and Q(1, 8) - S_MAX**2 < target, "diameter exclusion endpoints")
    span = (S_MAX - S_MIN) / partitions
    pending = [Interval(S_MIN + i * span, S_MIN + (i + 1) * span) for i in reversed(range(partitions))]
    while pending:
        interval = pending.pop()
        tokens = tree.read()
        if tokens == ["s"]:
            pending.extend(reversed(interval.split()))
            continue
        tree.verify(len(tokens) == 2 and tokens[0] == "z" and Q(tokens[1]) > 2, "expected diameter split or mass")
        section = diameter_interval(t, k, interval, Q(tokens[1]), tree)
        if section.cap >= 0:
            yield section


def quadratic_maximum(upper, B, c, origin=0):
    """Maximum of B*x-c*(x-origin)^2 for x between zero and upper."""
    x = upper if not c else min(upper, origin + B / (2 * c))
    return B * x - c * (x - origin)**2


@dataclass(frozen=True)
class Local:
    section: Diameter
    k: int
    u: Q
    v: Interval
    r: Q = Q(0)

    @property
    def slope(self):
        return self.section.L + 1 - self.u + self.v.hi

    def edge(self, span, rim):
        a, b = span.lo, span.hi
        w0 = max(HALF, a, 1 - b)
        w1 = min(1, 1 + self.section.H - a)
        margin = self.u - 2 * b / self.k
        A = self.section.L - self.u - self.r + 2 * a / self.k
        E = max(0, (2 - self.u + self.v.lo) * a - self.u + min(w0 * margin, w1 * margin))
        W = 2 - self.u + self.v.hi + (Q(1, self.k) if rim else 0)
        return w0, w1, A, E, W


def mass_limit(k, w0, w1, W, p, n, tree):
    tree.verify(n > 0 and w1 >= w0 > 0 and W > w0 / k, "invalid local transfer denominators")
    limit = min(p / w1, (k - p * n) / (n * (k * W - w0)))
    tree.verify(limit >= 0, "negative mass transfer")
    return limit


def ordinary(local, edge, p, upper, B, c, P, tree):
    w0, w1, A, E, W = edge
    H, L = local.section.H, local.section.L
    bound = mass_limit(local.k, w0, w1, W, p, upper, tree)
    damping = 1 / (2 * L * H * upper)
    base, slope, square = p * A, p * local.slope, p * p
    q_at_H = min(bound, (1 - H) * damping)
    F = B - c * upper
    for y in (Q(0), H):
        Z = (upper + y) / (1 + w0)
        denom = F + P * y / upper
        tree.verify(Z <= 1 and denom > 0, "invalid ordinary boundary")
        first = base - slope * y + q_at_H * E - 1 + w0 * y / upper
        second = base - slope * Z + min(bound, (1 - Z) * damping) * E
        tree.verify(min(first, second) * denom >= square, "ordinary local inequality")


def local_checks(local, B, c, P, ordinary_word, tree, assigned_word=None, end=None, R=None, X=None, nu=None):
    U, H, L = local.section.U, local.section.H, local.section.L
    tree.verify(ordinary_word and all(letter in MASS for letter in ordinary_word), "invalid ordinary word")
    tree.verify(0 < H < 1 and 0 <= local.v.lo <= local.v.hi <= 2 * local.u < 4 and
                local.slope > 0, "invalid local bounds")
    rim = assigned_word is None
    if not rim:
        tree.verify(len(assigned_word) == len(ordinary_word) and all(letter in MASS for letter in assigned_word)
                    and end in MASS and local.slope >= 2 and R > 0 and 0 < X < 1,
                    "invalid assigned data")
        p = MASS[end]
        A = L - local.u - local.r
        Z = X / (1 - H * X)
        tree.verify(A > 0 and Z <= 1 and p * X <= local.k, "invalid end transfer")
        tree.verify(min(p * A - 1, p * (A + nu * X / local.k - local.slope * Z)) * R >= p * p,
                    "end position inequality")
    step = U / len(ordinary_word)
    for i, letter in enumerate(ordinary_word):
        span = Interval(i * step, (i + 1) * step)
        edge = local.edge(span, rim)
        p = MASS[letter]
        tree.verify(edge[2] > 0, "nonpositive A")
        ordinary(local, edge, p, span.hi, B, c, P, tree)
        if rim:
            continue
        w0, w1, A, E, W = edge
        p1 = MASS[assigned_word[i]]
        n = span.hi + X
        tree.verify(p1 * n >= p * span.hi, "nonmonotone assigned mass")
        Z = n / (1 + w0 - H * X)
        tree.verify(Z <= 1, "assigned z exceeds one")
        cap = mass_limit(local.k, w0, w1, W, p1, n, tree)
        damping = 1 / (2 * L * H * n)
        first = p1 * A + min(cap, damping) * E - 1
        second = p1 * (A + nu * X / local.k - local.slope * Z) + min(cap, (1 - Z) * damping) * E
        for l in (span.lo, span.hi):
            fee = l * (B - c * l) + R * X
            tree.verify(fee > 0 and min(first, second) * fee >= p1 * p1 * (l + X),
                        "assigned interior inequality")


def rim_boxes(tree, section, k):
    L, H, U, M0, M1, M2, O, G = (section.L, section.H, section.U, section.minimum,
                                    section.maximum, section.mass_bound, section.outside, section.cap)
    beta = (1 + Q(1, k)) / 2
    rate = 1 - 2 * beta / L
    pending = [(Interval(Q(0), G), Interval(Q(0), M1 + beta * G / L))]
    leaves = 0
    while pending:
        R, v = pending.pop()
        v = v.clip(M0 + (R.lo + O - (G - R.lo) * U / (1 - U)) / 2,
                   min(M1 + beta * R.hi / L, M2 + beta * R.hi / 2))
        if v.width < 0:
            continue
        u = HALF + v.hi / 2 + R.hi / (1 - H)
        Y = G - R.lo - (1 - U) / U * (max(rate * R.lo, 2 * (M0 - v.hi) + R.lo) + O)
        d = L * (M1 - v.lo) + beta * R.hi
        if min(Y, d) < 0:
            continue
        tree.verify(d > 0, "nonpositive rim slack bound")
        row = tree.read()
        if row == ["-"]:
            if 2 * R.width > v.width:
                left, right = R.split()
                pending.extend(((right, v), (left, v)))
            else:
                left, right = v.split()
                pending.extend(((R, left), (R, right)))
            continue
        tree.verify(len(row) == 4, "invalid rim terminal row")
        B, c, P = map(Q, row[:3])
        tree.verify(min(B, c, P) >= 0, "negative rim constant")
        m = 2 + Q(1, k)
        first = quadratic_maximum(u, B, c, v.hi / 2) - c * (v.lo**2 / (4 * m) - R.hi)
        second = quadratic_maximum(u, B, c / m)
        tree.verify(min(first, second) + P * Y <= 1 / L + (rate * R.lo + O) / (2 * d),
                    "global rim inequality")
        local_checks(Local(section, k, u, v), B, c, P, row[3], tree)
        leaves += 1
    return leaves


def path_global(tree, section, V, v, r, u, d, Y, rate, rho, B, c, P, R):
    L, H, O = section.L, section.H, section.outside
    C = rate * V.lo + rho * r.lo + O
    lower = 1 / L + C / (2 * d)
    derivatives = (rate / (2 * d), L * C / (2 * d**2), rho / (2 * d))
    # Both tangents are upper bounds. Maximise each affine gap by a corner.
    x = min(u, v.hi / 2 + B / (2 * c)) if c else u
    y = min(u, B / c) if c else u
    first_grad = B - 2 * c * (x - v.hi / 2)
    second_grad = B - c * y
    tree.verify(min(first_grad, second_grad) >= 0, "negative tangent gradient in u")
    candidates = (
        (B * x - c * ((x - v.hi / 2)**2 + v.lo**2 / 8 - V.hi),
         (first_grad / (1 - H) + c, B / 2, R)),
        (B * y - c * y**2 / 2, (second_grad / (1 - H), second_grad / 2, R)),
    )
    widths = (V.width, v.width, r.width)
    upper = min(value + P * Y + R * r.hi - lower + sum(
        max(-upper_slope, -lower_slope) * width
        for upper_slope, lower_slope, width in zip(slopes, derivatives, widths, strict=True)
    ) for value, slopes in candidates)
    tree.verify(upper <= 0, "global path inequality")


def path_boxes(tree, section, k):
    L, H, U, M0, M1, M2, O, G = (section.L, section.H, section.U, section.minimum,
                                    section.maximum, section.mass_bound, section.outside, section.cap)
    rate, eta = 1 - 2 / L, 1 + Q(1, k)
    rho = 1 - 2 * eta / L
    tree.verify(G > 0 and min(rate, rho) > 0, "nonpositive path bounds")
    span_r = min(2 * U / k, G / min(1, 2 * (1 - U) / U))
    pending = [(Interval(Q(0), G), Interval(Q(0), M1 + G / L), Interval(Q(0), span_r))]
    a0, a1 = 2 - 1 / U, (1 - U) / U
    leaves = 0
    while pending:
        V, v, r = pending.pop()
        v = v.clip(M0 + (V.lo + O - (G - V.lo - a0 * (1 - H) * r.lo) / a1) / 2,
                   min(M1 + V.hi / L, M2 + V.hi / 2))
        row = tree.read()
        if row == ["x"] and v.width < 0:
            continue
        u = HALF + v.hi / 2 + V.hi / (1 - H)
        q = min(1, (1 - U) / min(U, k * r.hi))
        omega = 2 * (M0 - v.hi) + V.lo + O
        h0 = max(0, (2 * q * r.lo - G + V.lo) / (2 * q - 1) if 2 * q > 1 else 0,
                 (2 * (1 - H) * r.lo + U * (V.lo - G) + (1 - U) * omega) / (3 - 2 * U))
        h1 = M1 - v.lo + (V.hi + eta * r.hi) / L
        Y0 = min(G - V.lo - min(1, 2 * q) * r.lo, G - V.lo - a0 * (1 - H) * r.lo - a1 * omega)
        d = L * (M1 - v.lo) + V.hi + min(0, eta * r.hi - L * h0)
        if row == ["x"]:
            tree.verify(h0 > r.hi or Y0 < 0 or d < 0, "unjustified path exclusion")
            continue
        tree.verify(d > 0 and v.width >= 0, "invalid path slack or interval")
        Y = min(Y0, G - V.lo - a1 * omega - 2 * (1 - H) * r.lo / U + (3 - 2 * U) * h1 / U,
                G - V.lo - 2 * q * r.lo + max(0, 2 * q - 1) * h1)
        if len(row) == 1 and row[0] in "012" and len(row[0]) == 1:
            axis = int(row[0])
            box = (V, v, r)
            pending.extend(box[:axis] + (half,) + box[axis + 1:] for half in reversed(box[axis].split()))
            continue
        tree.verify(len(row) == 8 and row[0] in {"1", "2"}, "invalid path terminal row")
        nu = int(row[0])
        tree.verify(nu == 1 or L * h0 >= eta * r.hi, "stronger assigned bound unjustified")
        B, c, P, R = map(Q, row[1:5])
        tree.verify(min(B, c, P, R) >= 0, "negative path constant")
        path_global(tree, section, V, v, r, u, d, Y, rate, rho, B, c, P, R)
        X = min(U, k * r.hi, H + k * (r.hi - h0))
        local_checks(Local(section, k, u, v, r.hi), B, c, P, row[5], tree,
                     assigned_word=row[6], end=row[7], R=R, X=X, nu=nu)
        leaves += 1
    return leaves


def walk_file(stream, label, t_range, partitions, box_check, expected):
    tree = Tree(stream, label)
    pairs = leaves = 0
    for t in t_range:
        for k in range(2, (t + 1) // 2):
            tree.verify(tree.read() == ["para", str(t), str(k)], f"expected pair ({t}, {k})")
            pairs += 1
            for section in diameter_sections(tree, t, k, partitions):
                leaves += box_check(tree, section, k)
    tree.end()
    require((pairs, leaves) == expected, f"{label}: unexpected pair or leaf count")
    print(f"{label}: {pairs} pairs, {leaves} terminal boxes", flush=True)


def main():
    from rims_weights import check as check_weights

    check_weights(DATA / "023-koszty" / "weights.txt")
    with (DATA / "035-obrecz-pelna" / "certyfikat.txt").open(encoding="ascii") as stream:
        walk_file(stream, "035", range(5, 27), 1, rim_boxes, (132, 9981))
    with gzip.open(DATA / "040-sciezka-wewnetrzna" / "certyfikat.txt.gz", "rt", encoding="ascii") as stream:
        walk_file(stream, "040", range(6, 10), 16, path_boxes, (8, 16748))


if __name__ == "__main__":
    main()
