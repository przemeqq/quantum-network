"""Weryfikacja 24 drzew dla t=9. Korzysta z modelu 043 dla t=10 i 11."""
from fractions import Fraction as F
import gzip
import json
from pathlib import Path

from sprawdz import Model, half, q


class Model9(Model):
    def cuts(self):
        rows = super().cuts()
        if self.mode not in ('dj', 'dy1'):
            return rows

        # Krawędź 01 i oba jej punkty sąsiednie po stronie przeciwnej.
        _, _, R, xi, xj, li, hi, lj, hj = self.edges[0]
        _, _, R12, x1, _, l1, h1, _, _ = self.edges[1]
        points = [(xi, li, hi, 1), (xj, lj, hj, 0)]
        if self.mode == 'dy1':
            points.append((x1, l1, h1, 0))

        h, l = self.h, self.l
        s = F(3, 2)
        for z in [F(3), self.L]:
            for w in map(q, [100, 150, 200]):
                gap = (z + half) ** 2 * self.k + q(250) * self.U - z * (h[0] + h[1]) + R
                gap += -w * (self.U - 2 * (l[0] + l[1]) + h[0] + h[1]) + w * w * self.U
                for r in map(q, [650, 1050]):
                    A = r * ((z + w) * h[2] - (1 + 2 * w + r) * l[2] - R12)
                    for x, y, g, b in points:
                        B = s * ((z - w - self.maxs[b] + self.H) * g + x + (2 * w - s - self.H) * y)
                        rows.append(A + B - r * s * self.maxs[2] * y - gap)
        return rows


def main():
    with gzip.open(Path(__file__).with_name('wagi9.json.gz'), 'rt', encoding='utf8') as f:
        proofs = json.load(f)
    total = 0
    for mode in ('dd', 'dj', 'dy', 'dy1'):
        for H in map(q, [226, 330]):
            for a, b in [(0, 300), (300, 340), (340, 500)]:
                key = f'{mode}_9_{a}_{int(H * 1000)}'
                d = Model9(9, q(a), q(b), H, mode)
                try:
                    total += d.run(proofs[key])
                except ValueError as ex:
                    raise ValueError(key) from ex
                d.parts.cache_clear()
                d.thirds.cache_clear()
                d.extra_parts.cache_clear()
    print(f'043. Dla t=9 potwierdzono {total} liści w {len(proofs)} drzewach.')


if __name__ == '__main__':
    main()
