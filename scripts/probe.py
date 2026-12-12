"""Optional four-position Euclidean sensitivity test (requires NumPy).
No numerical output is used in the proof. A tested mass gives an upper estimate
for the normalized score of that candidate, never for the full optimization.
"""
from itertools import combinations, product
from math import sqrt
import numpy as np

def mass(d):
    # For each possible positive support solve the stationarity equations.
    # A boundary maximum has smaller support. Including every nonnegative
    # candidate also handles stationary points that are not maxima.
    best = 0.
    for k in range(2, 5):
        for subset in combinations(range(4), k):
            block = d[np.ix_(subset, subset)]
            system = np.ones((k+1, k+1))
            system[:k, :k] = block
            system[k, k] = 0.
            p = np.linalg.solve(system, np.eye(k+1)[-1])[:k]
            if min(p) >= -1e-10:
                p = np.maximum(0., p)
                p /= p.sum()
                best = max(best, 2 * p @ block @ p)
    return best

classes = list(map(int, "012221120200100"))
points = np.array([[-4/9,0.,0.], [0.,sqrt(20)/9,0.], [4/9,0.,0.]])
edges = [set(e) for i in range(5) for e in
         [(i,(i+1)%5), (5+i,5+(i+2)%5), (i,5+i)]]
pairs = [(i,j) for i,j in combinations(range(15),2) if edges[i] & edges[j]]
assert len(pairs) == 30
profiles = {}
for lab in range(15):
    c = classes.copy()
    c[lab] = 3
    counts = np.zeros((4,4))
    for i,j in pairs:
        u,v = sorted([c[i], c[j]])
        counts[u,v] += 1
    profiles[lab] = counts

tested = 0
above = 0
best = (0.,)
for origin in range(3):
    for direction in product([-1,0,1],repeat=3):
        if not any(direction):
            continue
        unit = np.asarray(direction)/np.linalg.norm(direction)
        for radius in (1/1024, 1/256, 1/64, 1/16, 1/4, 1/2, 1., 2.):
            a = np.vstack([points, points[origin] + radius*unit])
            d = np.linalg.norm(a[:, None] - a[None, :], axis=2)
            norm = mass(d)
            assert norm >= 1-1e-10
            for lab, counts in profiles.items():
                if classes[lab] != origin:
                    continue
                value = float(np.sum(d*counts)/norm)
                tested += 1
                above += int(value > 64/3+1e-9)
                if value > best[0]:
                    best = (value, lab, direction, radius)
assert tested == 3120
print(f"{tested} perturbations. Above 64/3 + 1e-9: {above}.")
print("Largest value, lab, direction, radius:", best)
