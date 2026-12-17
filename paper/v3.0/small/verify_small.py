"""Check 3-colour obstructions by exact propagation on the explicit triangles."""

from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import json
import sys


if not __debug__:
    raise RuntimeError("Run without -O.")

COLOURS = tuple(permutations(range(3)))
EXPECTED_COUNTS = {3: 0, 4: 1, 5: 1, 6: 5, 7: 10, 8: 44, 9: 175, 10: 1073, 11: 6588}


def colourable(triangles, assignment=None):
    if assignment is None:
        first, *rest = triangles
        return colourable(rest, dict(zip(first, range(3))))

    if not triangles:
        return True
    chosen = max(triangles, key=lambda t: sum(v in assignment for v in t))
    remaining = [t for t in triangles if t != chosen]
    for colours in COLOURS:
        values = dict(zip(chosen, colours))
        if all(v not in assignment or assignment[v] == c for v, c in values.items()):
            if colourable(remaining, assignment | values):
                return True
    return False


def verify(triangles):
    n = len(triangles)
    sizes = Counter(v for triangle in triangles for v in triangle)
    assert sorted(sizes) == list(range(len(sizes)))
    assert all(len(set(triangle)) == 3 for triangle in triangles)
    assert all(sum(sizes[v] > 1 for v in triangle) >= 2 for triangle in triangles)
    assert all(len(set(a) & set(b)) <= 1 for a, b in combinations(triangles, 2))
    assert not colourable(triangles)
    for i, triangle in enumerate(triangles):
        assert colourable(triangles[:i] + triangles[i + 1:])
        for j, v in enumerate(triangle):
            if sizes[v] > 1:
                split = triangle[:j] + [len(sizes)] + triangle[j + 1:]
                assert colourable(triangles[:i] + [split] + triangles[i + 1:])


for arg in sys.argv[1:]:
    path = Path(__file__).with_name(f"small{arg}.json")
    obstructions = json.loads(path.read_text())
    assert len(obstructions) == EXPECTED_COUNTS[int(arg)]
    for triangles in obstructions:
        assert len(triangles) == int(arg)
        verify(triangles)
    print(f"{arg}: all {len(obstructions)} representatives verified")
