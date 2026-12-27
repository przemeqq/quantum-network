"""Sprawdza drzewa przedziałów oraz wymierne kombinacje nierówności z 036."""

from fractions import Fraction as F
from functools import lru_cache
import gzip, json
from pathlib import Path

class V(dict):
    """Forma liniowa. Ostatnia współrzędna odpowiada stałej 1."""

    def __neg__(self):
        return V(((i, -x) for i, x in self.items()))

    def __add__(self, b):
        if b == 0:
            return self
        y = V(self)
        for i, t in b.items():
            y[i] = y.get(i, 0) + t
        return y
    __radd__ = __add__

    def __sub__(self, b):
        return self + -b

    def __mul__(self, r):
        return V(((i, t * r) for i, t in self.items()))
    __rmul__ = __mul__

    def __truediv__(self, r):
        return self * (F(1) / r)

def q(n):
    return F(n, 1000)
half = F(1, 2)

@lru_cache(None)
def width(z, H, base, top, opt):
    """Dolna granica z §2 po podziale położenia m_a co 1/1000."""
    out = 10
    beta = (z - 2) * (1 - H)
    for j in range(int(base * 1000), int(top * 1000)):
        a = q(j + 1)
        gap = half - a
        alpha = min(beta, (z - 2) * max(0, 2 * q(j) - (H if opt else 0)))
        b = min(a, max(0, gap - alpha / 2))
        y = max(0, gap - b - beta / 2)
        out = min(out, max(0, gap - b - y) ** 2 + alpha * b + beta * y)
    return out

class Model:

    def __init__(self, count, base, top, H, mode):
        self.mode = mode
        self.lo = base
        self.H = H
        L = self.L = F(3 * count + 1, count - 1)
        self.n = 35
        V0 = [V({i: F(1)}) for i in range(self.n)]
        # W kodzie D oznacza stratę delta, a U stałą 1.
        D, k, U = self.D, self.k, self.U = V0[-3:]
        self.h = h = V0[:4]
        self.l = l = V0[4:8]
        self.t = t = [a - b for a, b in zip(l, h)]
        self.M = M = (L + 1 + 1 / (4 * L)) * k + U / (4 * L)
        self.b = []
        add = self.b.append
        self.true_c = -2 * M - (count - 3) * D
        self.mins = [F(0)] * 4
        self.maxs = [(1 + H) / 2] * 4
        add(count * D - M)
        add(k - q(61) * U)
        add(M - q(351) * U)
        add(M - H * U if H < q(313) else q(226) * U - M)
        add(h[1] - h[0])
        if mode == 'dd':
            add(h[2] - h[1])
            add(h[2] - h[3])
        self.edges = []
        self.Z = list(map(F, ['2.6', '2.9', '3.2', L, '3.6', 4, '4.5', 5, 6, 7, 9]))
        self.anchors = []  # Górne granice na T_i z §2.
        for z in self.Z:
            dz = D + (z + 1 + 1 / (4 * z)) * k + U / (4 * z) - M
            add(-dz)
            if base * 2 > H:
                r = min(3 * (z - 2) * (2 * base - H) / 8, (z - 2) * (1 - H) / 4)
                T = [(1 + r) * a - z * b + (z / r + 8 / (3 * (z - 2))) * dz for a, b in zip(l, h)]
                self.anchors.append(T)
                for a in T:
                    add(-a)
            if top < half:
                for bound in [True, False]:
                    m0 = width(z, H, base, top, bound)
                    add(m0 * U - z * dz - (0 if bound else (z - 2) * (q(410) if H == q(313) else H * 7 / 6) / 8 * (M + 2 * D)))

        def vertex(t, h):
            l = t + h
            add(-t)
            add(2 * t + h - U)
            add(h - H * U)
            for z in self.Z:
                dz = D + (z + 1 + 1 / (4 * z)) * k + U / (4 * z) - M
                add(h - M - dz + D)
                for c in [F(1, 4), half, F(3, 4), 1]:
                    r = (z - 2) / 2 * c
                    add(r * (h - (1 + r) / z * l) - dz)
        for i in range(4):
            vertex(t[i], h[i])
        # Kolejne pary (0,1), (1,2), a w dd również (2,3).
        for i in range(3 if mode == 'dd' else 2):
            j = i + 1
            R, xi, xj, li, hi, lj, hj = V0[8 + i * 7:15 + i * 7]
            if mode == 'dy1' and i == 0:
                # Zmienne nieujemne przechowują xi + l. Tu odzyskujemy xi.
                xi -= li
                xj -= lj
                self.inter = [(hi, li, V0[22]), (hj, lj, V0[23])]
                self.y = 2
                for g, a, b in self.inter:
                    add((1 - H) * a - g - b)
                    add((1 - H) * l[2] - h[2] - b)
                    add(a - g - (1 + H) / 2 * h[2] - b)
                    add(t[2] - (1 + H) / 2 * g - b)
            self.edges.append((i, j, R, xi, xj, li, hi, lj, hj))
            S = h[i] + h[j]
            W = l[i] + l[j]
            e = S - R + xi + xj
            if mode == 'dy1' and i == 0:
                e -= V0[22] + V0[23]
            add(V0[-4 - i] + D - M)
            add(V0[-4 - i] - e)
            self.true_c += V0[-4 - i]
            add(R - 2 * l[i])
            add(R - 2 * l[j])
            add(xi - t[i])
            add(xj - t[j])
            for x, g, y in [(xi, hi, li), (xj, hj, lj)]:
                vertex(y - g, g)
                add(x - (1 + H) / 2 * g)
                if mode != 'dy1' or i > 0:
                    add(x - (1 + H) / 2 * g - g + (1 - H) * y)
            for z in self.Z[:9]:
                gap = (z + half) ** 2 * k + q(250) * U - z * S + R
                for w in map(q, [-200, -100, 0, 100, 200, 300, 400]):
                    gg = gap - w * (U - 2 * W + S) + w * w * U
                    add(-gg)
            for g, y, x in [(hi, li, xi), (hj, lj, xj)]:
                for r in map(q, [600, 1100, 1600]):
                    for w in map(q, [0, 150, 300]):
                        gap = (L + half) ** 2 * k + q(250) * U - L * S + R - w * (U - 2 * W + S) + w * w * U
                        add(r * ((L - 1 - w) * g + x + (2 * w - r) * y) - gap)
        if mode == 'dy1':
            self.true_c += M - D
            self.free = [0, 31]
        elif mode != 'dd':
            self.j, self.y = J, Y = (3, 2) if mode == 'dy' else (2, 3)
            Hk, Lk, Bj, Bk, rr = V0[22:27]
            vertex(Lk - Hk, Hk)
            rr = 2 * rr
            self.inter = [(h[J], l[J], Bj), (Hk, Lk, Bk)]
            EE = V0[29]
            add(EE + D - M)
            self.true_c += EE
            for g, a, b in self.inter:
                add(rr - 2 * a)
                add((1 - H) * a - g - b)
                add((1 - H) * l[Y] - h[Y] - b)
                add(a - g - (1 + H) / 2 * h[Y] - b)
                add(t[Y] - (1 + H) / 2 * g - b)
            H0 = Hk + h[J]
            L0 = Lk + l[J]
            BB = Bj + Bk
            U0 = (1 + H) / 2
            for g in [h[Y] + (1 - U0) * H0 + BB, h[Y] / 2 + (1 - U0) * L0, (1 - H) * l[Y] + (1 - U0) * H0]:
                add((L - 2) * g + L * (EE - M))
            for abc in [
                (0, 0, 0), (1600, 400, 700), (800, 300, 800), (500, 300, 400),
                (1000, 300, 1000), (1500, 400, 1200), (1250, 0, 800),
                (300, 300, 1000), (400, 400, 1500), (700, 700, 500),
                (900, 600, 1400), (1500, 0, 0), (1000, 0, 0), (750, 0, 500),
            ]:
                u, v, w = map(q, abc)
                expr = (w - w * (u + v) / L) * h[Y] + w * (u + v - 1 - w) / L * l[Y] - u * v / L * rr
                for (g, a, b), r in zip(self.inter, [u, v]):
                    expr += (r - r * (1 + w) / L - U0 * (1 - r / L)) * g + r * (w - r) / L * a + (1 - r * w / L) * b
                add(expr + EE - M)
            self.free = [0, 29, 31]
        else:
            self.free = [0, 3, 29, 31]
        self.parts = lru_cache(None)(self.part)

    def part(self, i, lo, up, bl, bh):
        """Nierówności zależne od przedziałów [lo, up], [bl, bh] dla jednej pary."""
        h, t, l = (self.h, self.t, self.l)
        cuts = []
        _, j, R, xi, xj, li, hi, lj, hj = self.edges[i]
        Uj = self.D * 2 / (self.L - 2)
        for ad in [
            lo * t[j] + max(0, bl - self.H) * (l[i] - lo * self.U),
            lo * t[j] + bl / 2 * (l[i] - lo * self.U) - (up - lo) * Uj,
            up * t[j] - bh * (up * self.U - l[i]),
        ]:
            for bd in [
                bl * t[i] + max(0, lo - self.H) * (l[j] - bl * self.U),
                bl * t[i] + lo / 2 * (l[j] - bl * self.U) - (bh - bl) * Uj,
                bh * t[i] - up * (bh * self.U - l[j]),
            ]:
                cuts.append(ad + bd - R)
        for a, b, x, g, y in [(i, j, xi, hi, li), (j, i, xj, hj, lj)]:
            z = self.L
            for w in map(q, [0, 150, 300]):
                gap = z * (self.M - h[i] - h[j]) + R - w * (self.U - 2 * (l[i] + l[j]) + h[i] + h[j]) + w * w * self.U
                for r in map(q, [1350, 1650]):
                    cuts.append(r * ((z - w - bh + self.H) * g + x + (2 * w - r - self.H) * y) - gap)
            cuts.append(x - up * g + max(0, 1 - 2 * up) * (y - g))
            if self.mode != 'dy1' or i > 0:
                cuts.append(x - up * g + max(0, 1 - 2 * up) * (y - g) + (1 - self.H) * y - g)
            for T in self.anchors:
                cuts.append(lo * (2 * l[b] - T[b]) - bh * T[a] - (1 - self.lo + self.H / 2) * R)
            lo, up, bl, bh = (bl, bh, lo, up)
        return cuts

    def cuts(self):
        out = []
        for i in range(len(self.edges)):
            out.extend(self.parts(i, self.mins[i], self.maxs[i], self.mins[i + 1], self.maxs[i + 1]))
        if self.mode != 'dd':
            Y = self.y
            h, t = (self.h, self.t)
            for g, a, b in self.inter:
                up = self.maxs[Y]
                out.append(t[Y] - up * g + max(0, 1 - 2 * up) * (a - g) - b)
            if self.mode != 'dy1':
                J = self.j
                up = self.maxs[J]
                out.append(t[J] - up * h[Y] + max(0, 1 - 2 * up) * t[Y] - self.inter[0][2])
        for i in range(4):
            out.extend([self.l[i] - self.maxs[i] * self.U, self.mins[i] * self.U - self.l[i]])
        return out

    def verify(self, rows, weights):
        """Odejmij kombinację od celu. Sprawdź resztę na [0,2], także po zamianie x na M−x."""
        N = 10 ** 11
        a = self.true_c * N
        for i, w in weights:
            if type(w) != int or w <= 0 or type(i) != int or (not 0 <= i < len(rows)):
                raise ValueError('Błędna waga lub indeks')
            a -= w * rows[i]
        if a.get(self.n - 1, 0) + sum((2 * max(0, a.get(i, 0)) for i in range(self.n - 1))) <= 0:
            return True
        for i in self.free:
            a += a.get(i, 0) * self.M
            a[i] = -a.get(i, 0)
        return a.get(self.n - 1, 0) + sum((2 * max(0, a.get(i, 0)) for i in range(self.n - 1))) <= 0

    def run(self, proof):
        a = proof[0]
        if type(a) != int:
            raise ValueError('Błędny indeks')
        if a == -1:
            if not self.verify(self.b + self.cuts(), proof[1]):
                raise ValueError('Brak certyfikatu')
            return 1
        if not 0 <= a < 4:
            raise ValueError('Błędna oś')
        lo, up = (self.mins[a], self.maxs[a])
        p = (lo + up) / 2
        self.maxs[a] = p
        left = self.run(proof[1])
        self.maxs[a] = up
        self.mins[a] = p
        right = self.run(proof[2])
        self.mins[a] = lo
        return left + right

def main():
    with gzip.open(Path(__file__).with_name('wagi.json.gz'), 'rt', encoding='utf8') as f:
        proofs = json.load(f)
    total = 0
    for count in range(12, 27):
        for mode in ('dd', 'dj', 'dy', 'dy1'):
            for H in map(q, [226, 313]):
                for a, b in [(0, 300), (300, 340), (340, 500)]:
                    key = f'{mode}_{count}_{a}_{int(H * 1000)}'
                    d = Model(count, q(a), q(b), H, mode)
                    try:
                        total += d.run(proofs[key])
                    except ValueError as ex:
                        raise ValueError(key) from ex
                    d.parts.cache_clear()
    print(f'036. Potwierdzono {total} liści w {len(proofs)} drzewach dla t od 12 do 26.')
if __name__ == '__main__':
    main()
