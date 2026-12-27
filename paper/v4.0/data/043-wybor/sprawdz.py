"""Sprawdza dodatkowe nierówności i drzewa wyboru zachłannego z 043."""

from fractions import Fraction as F
from functools import lru_cache
import gzip, json
from pathlib import Path
from importlib.util import module_from_spec, spec_from_file_location

# Z 036 korzystamy też z metod run (podziały) i verify (kontrola wag).
spec = spec_from_file_location('wybor036', Path(__file__).resolve().parents[1] / '036-dlugie-greedy' / 'sprawdz.py')
base036 = module_from_spec(spec)
spec.loader.exec_module(base036)
V, q, half, width = (base036.V, base036.q, base036.half, base036.width)


def cost(z, r):
    """Współczynnik przy długości w równoczesnym przenoszeniu dwóch mas."""
    return r * (1 + r + (1 - 2 * (1 + r) / z) ** 2 / 8)


class Model(base036.Model):

    def __init__(self, count, base, top, H, mode):
        self.mode = mode
        self.extra = []
        self.lo = base
        self.H = H
        L = self.L = F(3 * count + 1, count - 1)
        self.n = 35
        V0 = [V({i: F(1)}) for i in range(self.n)]
        # Jak w 036, D oznacza stratę delta, a U stałą 1.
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
        add(k - q(66) * U)
        add(M - q(372) * U)
        add(M - H * U if H < q(330) else q(226) * U - M)
        add(h[1] - h[0])
        if mode == 'dd':
            add(h[2] - h[1])
            add(h[2] - h[3])
        self.edges = []
        self.Z = list(map(F, ['2.6', '2.9', '3.2', L, '3.6', 4, '4.5', 5, 6, 7, 9]))
        self.anchors = []
        for z in self.Z:
            dz = D + (z + 1 + 1 / (4 * z)) * k + U / (4 * z) - M
            add(-dz)
            if base * 2 > H:
                r = min(3 * (z - 2) * (2 * base - H) / 8, (z - 2) * (1 - H) / 4)
                T = [(1 + r) * a - z * b + (z / r + 8 / (3 * (z - 2))) * dz for a, b in zip(l, h)]
                self.anchors.append(T)
                self.extra.append((z, r, (z / r + 8 / (3 * (z - 2))) * dz))
                for a in T:
                    add(-a)
            if top < half:
                for bound in [True, False]:
                    m0 = width(z, H, base, top, bound)
                    add(m0 * U - z * dz - (0 if bound else (z - 2) * (q(455) if H == q(330) else H * 11 / 9) / 8 * (M + 2 * D)))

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
        for i in range(3 if mode == 'dd' else 2):
            j = i + 1
            R, xi, xj, li, hi, lj, hj = V0[8 + i * 7:15 + i * 7]
            if mode == 'dy1' and i == 0:
                xi -= li
                xj -= lj
                self.inter = [(hi, li, V0[22]), (hj, lj, V0[23])]
                self.y = 2
                for g, a, b in self.inter:
                    add((1 - H) * a - g - b)
                    add((1 - H) * l[2] - h[2] - b)
                    add(a - g - (1 + H) / 2 * h[2] - b)
                    add(t[2] - (1 + H) / 2 * g - b)
            if i > 0 and mode != 'dy1':
                # Jeden wspólny punkt przy dwóch kolejnych krawędziach.
                xi, li, hi = (V0[8 + (i - 1) * 7 + 2], V0[8 + (i - 1) * 7 + 5], V0[8 + (i - 1) * 7 + 6])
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
            for z in self.Z:
                dz = D + (z + 1 + 1 / (4 * z)) * k + U / (4 * z) - M
                for f in [F(1, 4), half, F(3, 4)]:
                    r = (z - 2) / 2 * f
                    ss = (z - 2) / 2 - r
                    loss = cost(z, r) * l[i] + cost(z, ss) * l[j] + r * ss * R
                    add(r * h[i] + ss * h[j] - loss / z - dz)
            for A in map(q, [1000, 1100, 900, 700, 1300]):
                for K in map(q, [3000, 3500, 4000, 4500]):
                    B = 2 - A
                    for u0 in map(q, [150, 250, 350, 450, 550, 650]):
                        gg = K * K * k + u0 * u0 * U - (K - u0) * (A * h[i] + B * h[j]) + A * B * R - A * (2 * u0 - A) * l[i] - B * (2 * u0 - B) * l[j]
                        add(-gg)
            for z in self.Z[:9]:
                gap = (z + half) ** 2 * k + q(250) * U - z * S + R
                for w in map(q, [-200, -100, 0, 100, 200, 300, 400]):
                    gg = gap - w * (U - 2 * W + S) + w * w * U
                    add(-gg)
            helpers = [(hi, li, xi), (hj, lj, xj)]
            if mode == 'dy1' and i == 0:
                helpers.append((V0[19], V0[18], V0[16]))
            for g, y, x in helpers:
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
                for (g, a, b), r in zip(self.inter, [u, v]):
                    expr += min(r, U0 * (L - 1 - w), L - r) / L * (g - H * (a - g))
                add(expr + EE - M)
            self.free = [0, 29, 31]
        else:
            self.free = [0, 3, 29, 31]
        self.parts = lru_cache(None)(self.part)
        self.thirds = lru_cache(None)(self.third)
        self.extra_parts = lru_cache(None)(self.extra_part)

    def part(self, i, lo, up, bl, bh):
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
            for z in [F(3), self.L]:
                for w in map(q, [0, 150, 300]):
                    gap = (z + half) ** 2 * self.k + q(250) * self.U - z * (h[i] + h[j]) + R - w * (self.U - 2 * (l[i] + l[j]) + h[i] + h[j]) + w * w * self.U
                    for r in map(q, [1350, 1650]):
                        cuts.append(r * ((z - w - bh + self.H) * g + x + (2 * w - r - self.H) * y) - gap)
            cuts.append(x - up * g + max(0, 1 - 2 * up) * (y - g))
            if self.mode != 'dy1' or i > 0:
                cuts.append(x - up * g + max(0, 1 - 2 * up) * (y - g) + (1 - self.H) * y - g)
            for T in self.anchors:
                cuts.append(lo * (2 * l[b] - T[b]) - bh * T[a] - (1 - self.lo + self.H / 2) * R)
            lo, up, bl, bh = (bl, bh, lo, up)
        return cuts

    def third(self, i, o, diff, ratio):
        """Ten sam test w DD zależy od przedziałów tylko przez dwa współczynniki."""
        _, j, R, *_ = self.edges[i]
        h, l = self.h, self.l
        out = []
        for z in [F(3), F(7, 2)]:
            for w in [F(0), q(150)]:
                gap = (z + half) ** 2 * self.k + q(250) * self.U - z * (h[i] + h[j]) + R
                gap += -w * (self.U - 2 * (l[i] + l[j]) + h[i] + h[j]) + w * w * self.U
                for r in map(q, [200, 450]):
                    gain = (z + w) * h[o] + (1 - 2 * w - r) * l[o] - (l[i] + l[j])
                    out.append(r * (gain - diff * self.U - ratio * R) - gap)
        return out

    def cuts(self):
        out = []
        for i in range(len(self.edges)):
            out.extend(self.parts(i, self.mins[i], self.maxs[i], self.mins[i + 1], self.maxs[i + 1]))
        if self.mode == 'dd':
            for i, j, R, *_ in self.edges:
                lo, up = (self.mins[i], self.maxs[i])
                bl, bh = (self.mins[j], self.maxs[j])
                if max(lo, bl) > 0:
                    for o in range(4):
                        if o in [i, j]:
                            continue
                        out.extend(self.thirds(i, o, max(up - bl, bh - lo), self.maxs[o] / max(lo, bl)))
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
        if self.extra:
            for i, j, *_ in self.edges:
                out.extend(self.extra_parts(i, self.mins[i], self.mins[j], self.maxs[i] + self.maxs[j]))
        return out

    def extra_part(self, i, lo, bl, upper_sum):
        out = []
        _, j, R, *_ = self.edges[i]
        lower = lo * self.h[j] + bl * self.h[i]
        for z, r, E in self.extra:
            out.append((z - r) * lower - upper_sum * E - (1 - self.lo + self.H / 2 + r) * R)
        return out

def main():
    with gzip.open(Path(__file__).with_name('wagi.json.gz'), 'rt', encoding='utf8') as f:
        proofs = json.load(f)
    total = 0
    for count in range(10, 12):
        for mode in ('dd', 'dj', 'dy', 'dy1'):
            for H in map(q, [226, 330]):
                for a, b in [(0, 300), (300, 340), (340, 500)]:
                    key = f'{mode}_{count}_{a}_{int(H * 1000)}'
                    d = Model(count, q(a), q(b), H, mode)
                    try:
                        total += d.run(proofs[key])
                    except ValueError as ex:
                        raise ValueError(key) from ex
                    d.parts.cache_clear()
                    d.thirds.cache_clear()
                    d.extra_parts.cache_clear()
    print(f'043. Potwierdzono {total} liści w {len(proofs)} drzewach.')
if __name__ == '__main__':
    main()
