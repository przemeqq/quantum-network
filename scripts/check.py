"""Independent checks using the Kneser graph KG(5,2). No project imports."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError("Run without -O so assertions are active.")

# The ten two-subsets, with adjacency defined by disjointness.
V = list(combinations(range(5), 2))
E = [(a, b) for a, b in combinations(V, 2) if set(a).isdisjoint(b)]
star = {v: [idx for idx, e in enumerate(E) if v in e] for v in V}
assert len(E) == 15 and all(len(s) == 3 for s in star.values())
L = {pair for v in V for pair in combinations(star[v], 2)}
assert len(L) == 30

# Explicit isomorphism to the outer/inner labeling used for the Lean score.
def vertex(i):
    return tuple(sorted((i, (i+2) % 5) if i < 5 else ((i+3) % 5, (i+4) % 5)))


def number(i):
    j, k = divmod(i, 3)
    a, b = [(j, (j+1) % 5), (j+5, 5+(j+2) % 5), (j, j+5)][k]
    return E.index(tuple(sorted((vertex(a), vertex(b)))))


assert {number(i) for i in range(15)} == set(range(15))
code = (Path(__file__).resolve().parents[1] / 'QuantumNetwork' / 'Petersen.lean').read_text()
pairs = [(int(i), int(j)) for i, j in re.findall(r'd \(f (\d+)\) \(f (\d+)\)', code)]
assert len(pairs) == 30 and {tuple(sorted((number(i), number(j)))) for i, j in pairs} == L

# A 5-subset inducing degree two at every vertex is a pentagon.
cycles = {}
for five in combinations(V, 5):
    nbr = {v: [u for u in five if set(v).isdisjoint(u)] for v in five}
    if all(len(ns) == 2 for ns in nbr.values()):
        p = [five[0], nbr[five[0]][0]]
        while len(p) < 5:
            p.append(next(u for u in nbr[p[-1]] if u != p[-2]))
        assert len(set(p)) == 5 and p[0] in nbr[p[-1]]
        cycles[frozenset(five)] = p

complements = [(a, b) for a, b in combinations(cycles, 2) if not a & b]
assert (len(cycles), len(complements)) == (12, 6)

# Construct both transports as actual maps of edge indices in both directions.
maps = {}
for i, (a, b) in enumerate(E):
    src, dst = ([j for j in star[v] if j != i] for v in (a, b))
    for bit in (0, 1):
        m = {i: i, **dict(zip(src, dst[::-1] if bit else dst))}
        maps[a, b, bit] = m
        maps[b, a, bit] = {right: left for left, right in m.items()}


def truth_table(p):
    path = [(u, v, E.index(tuple(sorted((u, v))))) for u, v in zip(p, p[1:]+p[:1])]
    table = {}
    for signs in range(32):
        key = sum(((signs >> j) & 1) << i for j, (_, _, i) in enumerate(path))
        targets = star[p[0]]
        for j, (u, v, _) in enumerate(path):
            targets = [maps[u, v, (signs >> j) & 1][e] for e in targets]
        assert sorted(targets) == star[p[0]]
        table[key] = targets != star[p[0]]
    assert len(table) == 32 and sum(table.values()) == 27
    return max(table), table


tables = {key: truth_table(p) for key, p in cycles.items()}
hist = Counter()
for mask in range(1 << 15):
    bad = {k: table[mask & support] for k, (support, table) in tables.items()}
    hist[sum(bad[a] and bad[b] for a, b in complements)] += 1
assert hist == {1: 12, 2: 1920, 3: 5800, 4: 11640, 5: 8220, 6: 5176}
print("KG(5,2): 15 labs, 30 links, 12 pentagons, 6 complementary pairs.")
print("Disjoint bad pairs -> number of assignments:", dict(sorted(hist.items())))

colour = {number(i): c for i, c in enumerate("012221120200100")}
profile = Counter(''.join(sorted((colour[i], colour[j]))) for i, j in L)
assert (profile['01'], profile['02'], profile['12']) == (8, 12, 8)
assert sum(profile[c+c] for c in '012') == 2
assert 16*F(2, 3) + 12*F(8, 9) == F(64, 3)
assert F(19, 14) - 15*F(19, 224) > 0
assert F(45, 2) - 2*F(19, 112) == F(1241, 56) < F(355, 16)
# A triangle contributes at most two cut edges. This cut attains all ten maxima.
cut = "000001001011101"
assert sum(cut[i] != cut[j] for i, j in pairs) == 20
assert max(sum(((m >> i) ^ (m >> j)) & 1 for i, j in pairs)
           for m in range(0, 1 << 15, 2)) == 20
baseline = F(45, 2) - F(1, 20000)
assert F(45, 2) - 2*F(41, 200) == F(2209, 100) < F(1241, 56)
cap = F(2209, 100)
width = cap - F(64, 3)
old = baseline - F(64, 3)
assert width == F(227, 300) < F(139, 168)
print("Maximum cut 20 with witness", cut)
print(f"Upper endpoint decreases by {100*float(1-cap/baseline):.4f}%.")
print(f"Grouping profile (8,12,8), width {width}, width decreases by {100*float(1-width/old):.4f}%.")
