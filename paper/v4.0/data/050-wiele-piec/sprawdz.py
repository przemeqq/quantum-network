"""Dokładne rachunki z 050. Wystarczy biblioteka standardowa."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

if not __debug__:
    raise SystemExit("Uruchom bez -O.")

# Różnica stron jest wielomianem stopnia do 2 osobno w k oraz w z.
# Sprawdzenie na iloczynie 3 x 3 wyznacza wszystkie współczynniki.
for k, z in product((1, 2, 3), repeat=2):
    m = 2*k + 1
    u = k*z - k - 1
    assert 3*k+2+2*u == k*(2*z+1)
    assert (k+1)*m + u*(3*k+2) + u*u == k*k*z*(z+1)
    assert k+1+u == k*z
assert (4*F(1, 8)+F(1, 12))/F(7, 8) == F(2, 3)


def edges(cycle):
    return {tuple(sorted(pair)) for pair in zip(cycle, cycle[1:] + cycle[:1])}


for k in range(1, 32):
    m = 2*k + 1
    rim = tuple(range(m))
    counted = Counter()
    for i in rim:
        row = rim[i:]+rim[:i]
        pairs = [(row[0], row[1]), (row[0], row[-1])]
        pairs.extend(zip(row[2:-1:2], row[3:-1:2], strict=True))
        assert sorted(v for pair in pairs for v in pair if v != i) == sorted(set(rim)-{i})
        counted.update(tuple(sorted(pair)) for pair in pairs)
    assert counted == Counter({pair: k+1 for pair in edges(rim)})


def compatible(cycles):
    # Wzór po cyklicznym obrocie ma postać S A B A B albo S B A B A.
    def patterns(cycle):
        for i in range(5):
            for a, b in (("A", "B"), ("B", "A")):
                yield dict(zip(cycle[i:]+cycle[:i], ("S", a, b, a, b), strict=True))

    for first, second, third in product(*(patterns(c) for c in cycles)):
        assignment = first | second | third
        if all(assignment[v] == color for row in (first, second, third) for v, color in row.items()):
            return True
    return False


examples = [
    ((0, 1, 2, 3, 4), (0, 3, 5, 1, 6), (1, 4, 6, 3, 7)),
    ((0, 1, 2, 3, 4), (0, 5, 1, 6, 2), (0, 3, 7, 8, 6)),
    ((0, 1, 2, 3, 4), (0, 5, 2, 6, 7), (0, 8, 3, 6, 9)),
]
for number, cycles in enumerate(examples):
    graph = set.union(*(edges(c) for c in cycles))
    vertices = sorted(set.union(*(set(c) for c in cycles)))
    assert len(graph) == 15 and not compatible(cycles)
    if number == 0:
        assert set(combinations((0, 1, 3, 4, 6), 2)) - {(1, 3)} <= graph
    elif number == 1:
        clique = set(combinations((0, 1, 2, 6), 2))
        assert clique <= graph and edges((0, 3, 4)) <= graph-clique
        assert all(len(set(combinations(v, 2)) & graph) < 9 for v in combinations(vertices, 5))
    else:
        assert sum(edges(c) <= graph for c in combinations(vertices, 3)) == 1
        covered = set(edges((2, 3, 6)))
        for i, private in ((2, (1, 5)), (3, (4, 8)), (6, (7, 9))):
            for x in private:
                covered.update({(0, x), tuple(sorted((i, x)))})
        assert graph == covered

# §4. Rozwinięcie testu mas i sumy trzech nierówności dla par.
for r, z in product((1, 2, 3), repeat=2):
    assert (z-r)*(2*r+1)+(z-r)**2 == z*(z+1)-r*(r+1)
for a, u, v, w, x, rim in product((0, 1), repeat=6):
    total = rim + a + u + v + x + w
    gap = x + a - F(rim, 2) + 2*(3-u) - 2*v + w
    assert total - gap == F(3*rim, 2)+3*(u+v)-6
# §5. Odległości opisuje pojedynczy parametr q.
positions = "ASBABS SBBB".replace(" ", "")
for cycle in examples[-1]:
    pairs = [set((positions[i], positions[j])) for i, j in edges(cycle)]
    assert pairs.count({"A", "S"}) == 1
    assert sum(p in ({"A", "B"}, {"B", "S"}) for p in pairs) == 4
q = F(1, 4)
D = 1-q/4
M3 = (4*(1-D)+F(1, 12))/D
assert D == F(15, 16) and 3*q > 2*M3 == F(32, 45)
assert D*(12+3*q) == 12-3*q*q/4 < 12

# §§6–7. Profil osiągający maksimum i oba składniki testu mas.
positions = "BSABASSAAA"
rows = []
for cycle in examples[-1]:
    def profile(pairs):
        return Counter("".join(sorted((positions[i], positions[j]))) for i, j in pairs)

    edges_count = profile(edges(cycle))
    all_count = profile(combinations(cycle, 2))
    assert set(edges_count) == {"AB", "AS", "BS"}
    three = next(pair for pair, number in edges_count.items() if number == 3)
    rows.append(three)
    for h, v in product((F(0), F(1)), repeat=2):
        distances = {"AB": 1, "AS": 1-v, "BS": h+v}
        perimeter = sum(distances.get(pair, 0)*count for pair, count in edges_count.items())
        all_pairs = sum(distances.get(pair, 0)*count for pair, count in all_count.items())
        e = perimeter-4
        g = h*sum(positions[i] == "S" for i in cycle)-e
        phi = all_pairs-2*perimeter+2
        assert (e, g, phi) == ((h, 0, 0) if three == "AB" else (h-2*v, h+2*v, 2*v))
assert Counter(rows) == {"AB": 2, "AS": 1}
assert all(len(set(a) & set(b)) <= 3 for a, b in combinations(examples[-1], 2))

# Kwadraty i parabole. Różnice mają stopień co najwyżej trzy.
for q in map(F, range(4)):
    assert (1-2*q)**2*(1+15*q)-(1+3*q)**2 == 5*q*(1-q)*(1-12*q)
    assert (F(7, 6)+3*q)**2-(1+15*q) == 9*q*q-8*q+F(13, 36)
    assert (q-1)**2/4 == (q/12-F(7, 36))*(3*q+1)+F(4, 9)
for y in map(F, range(3)):
    assert 11-7*(y*y-1)/15+y == 12+F(1, 420)-F(7, 15)*(y-F(15, 14))**2
for s in (F(1, 7), F(1, 6)):
    assert 2*s-10*s*s > F(1, 420)
for q in (F(1, 12), F(1, 8)):
    assert 4*q-12*q*q > F(1, 6)
assert F(1, 420) < F(1, 28) < F(3, 56) < F(1, 18)

# Wspólny parametr dla t = 12 i ν = 1.
L = F(37, 11)
y = F(87, 64)
q = (y*y-1)/15
D = 1-q
h = q*(1+4/y)/D
v = (1-h-1/y)/2
b, c = 1-v, h+v
assert (q, b, c) == (F(3473, 61440), F(4832, 4901), F(3680, 14703))
assert 0 < c <= b <= 1 <= b+c and h*h == 4*q*b*c
assert 0 < q <= F(1, 16) and q > (3*q+1/(L*(L+1)))**2
total = D*(7+5*b+3*c)
assert total == 11-7*q+y
assert total-12*D-2*((L+1)*q+1/(4*L)) == F(899, 25006080)
q = F(1, 8)
assert 4*q == 3*((4*q+F(1, 12))/(1-q)-4*q)
print("OK. 050 · obręcze, profile, oba kontrprzykłady oraz próg dla trzech pozycji.")
