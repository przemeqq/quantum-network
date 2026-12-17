"""Check limiting equality cases by integer addition of nonnegative forms.

Run with Python 3.10+ and assertions enabled. First replay the base proof.
Each entry (a,b) means a >= 0 and a = 0 implies b = 0. For b = 1
the form is strictly positive. Variables are represented by integer indices.
"""

import collections, gzip, itertools, json, sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O.")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "iteration-3" / "cubic-threshold"))
import verify as v


def walk(n, E, t):
    if t == "repair":
        return
    if isinstance(t, dict):
        p = dict(v.extensions(n, E, t["stub"]))
        for ids, child in t["branches"]:
            yield from walk(n + 1, p[tuple(ids)], child)
    else:
        yield n, E, t[1]


def problems():
    for f, k, E, t in json.load(gzip.open(v.HERE / "patches.json.gz")):
        if f:
            continue
        if k == 2 and all(
            len(set(c for a, b, c in E if i in (a, b))) > 1 for i in range(2)
        ):
            continue
        for n, H, r in walk(k, tuple(map(tuple, E)), t):
            yield k, n, H, r


def forms(k, n, E, r):
    # L[-1] = 6 - S = 0. Every positively weighted summand in the
    # corresponding base certificate vanishes separately.
    L, Q = v.polynomials(n, E, False)
    y = len(E) + 1
    W = y + n
    groups = collections.defaultdict(list)
    one = {0: 1}
    A = []
    B = []

    def add(a, b=None):
        A.append(a)
        B.append(b or {})

    for a in L:
        add(a)
    for i, j, w in r:
        if i == 0 or i == j:
            add(v.scale(-1, L[j]))
    for j, (a, b, c) in enumerate(E, 1):
        if b == -1:
            groups["a", a].append(j)
            groups["c", c].append(j)
        if b == -1 or b >= k:
            add({0: 1, j: -1}, one)
    # The exterior budget applies to full groups. At equality every
    # exterior endpoint in that group has Y=x and consequently Y=0.
    for group in groups.values():
        add({W: 1, **{j: -1 for j in group}}, {W: 1})
    for i in range(n):
        inc = [j for j, (a, b, c) in enumerate(E, 1) if i in (a, b)]
        for j in inc:
            a, b, c = E[j - 1]
            if b == -1 or b >= k:
                if i < k:
                    add({y + i: 1, 0: -1}, one)
                add({y + i: 1, j: -1}, {y + i: 1})
                for l in inc:
                    if j != l:
                        add({y + i: 1, j: -2, l: 1}, {l: 1})
    for i, j, w in r:
        if i <= 0:
            continue
        for a, b in [(L[i], L[j]), (L[j], L[i])]:
            if a in [t for t, u in zip(A, B) if u == one] or a in [
                {l: 1} for l in range(y, y + k)
            ]:
                add(v.scale(-1, b))
    # Lift pair products of heights to distinct formal slots.
    keys = sorted(set(p for q in Q for p, vv in q.items() if p[0] and vv))
    idx = {p: W + j + 1 for j, p in enumerate(keys)}
    for i, j in keys:
        m = idx[i, j]
        add({m: 1})
        for h, l in [(i, j), (j, i)]:
            b = E[l - 1][1]
            add({h: 1, m: -1}, {h: 1} if b == -1 or b >= k else {})
        add(
            {0: 1, i: -1, j: -1, m: 1},
            one if all(E[h - 1][1] not in range(k) for h in (i, j)) else {},
        )
    for qi, q in enumerate(Q):
        row = {(j if i == 0 else idx[i, j]): z for (i, j), z in q.items() if z}
        add(row)
        if any(i == -1 and j == qi for i, j, w in r):
            add(v.scale(-1, row))
    W += len(keys)
    # p[j,c] is 3(1-u_c) at edge j. Pair loss = 3(1-d/K).
    p = {}
    for j, (a, b, c) in enumerate(E, 1):
        u, z = [l for l in range(3) if l != c]
        W += 1
        p[j, c] = {0: 3, j: -2}
        p[j, u] = {W: 1}
        p[j, z] = {j: 2, W: -1}
        for l in (u, z):
            add(p[j, l])
            add(v.total(p[j, c], v.scale(-1, p[j, l])))
    for i in range(n):
        inc = [j for j, (a, b, c) in enumerate(E, 1) if i in (a, b)]
        loss = {y + i: 1}
        for j, l in itertools.combinations(inc, 2):
            W += 1
            add({W: 1})
            loss[W] = -1
            for h, m in [(j, l), (l, j)]:
                add(v.total({W: 1, h: 2}, v.scale(-1, p[m, E[h - 1][2]])))
        add(loss)
    # W plus the sum of minima of the three pair products must
    # be positive for k>=3, by independent colour sampling.
    if k >= 3:
        q = {y + n: 1}
        for i in range(n):
            inc = [j for j, (a, b, c) in enumerate(E, 1) if i in (a, b)]
            W += 1
            q[W] = 1
            for a, b in itertools.combinations(inc, 2):
                add({idx[a, b]: 1, W: -1})
        add(q, one)
    # add universal strict positive
    add(one, one)
    return A, B


def replay(problem, proof):
    A, B = forms(*problem)
    used = set()
    for step, row in enumerate(proof, 1):
        assert row
        parts = []
        for i, w in row:
            assert type(i) is type(w) is int and 0 <= i < len(A) and w > 0
            parts.append(v.scale(w, A[i]))
        assert not v.total(*parts)
        # All forms in this positive combination are now zero.
        for i, _ in row:
            if not B[i] or i in used:
                continue
            if B[i] == {0: 1}:
                assert step == len(proof)
                return step
            used.add(i)
            A.append(v.scale(-1, B[i]))
            B.append({})
    raise AssertionError("Certificate did not reach a strict inequality.")


def pair_bound():
    """3Y+x+y >= 5 when the first two colours agree. Rows in lexicographic order."""
    weights = [
        [0, 12, 0, 12, 0, 0, 9, 3, 0],
        [5, 7, 0, 12, 0, 0, 4, 8, 0],
        [3, 9, 0, 6, 0, 6, 6, 4, 2],
        [3, 9, 0, 6, 0, 6, 6, 0, 6],
        [7, 2, 0, 0, 9, 0, 0, 9, 0],
        [9, 0, 0, 1, 5, 3, 1, 5, 3],
        [0, 1, 0, 1, 0, 0, 0, 1, 0],
        [0, 1, 0, 1, 0, 0, 0, 1, 0],
        [3, 9, 0, 6, 0, 6, 8, 4, 0],
        [9, 27, 0, 18, 0, 18, 20, 0, 16],
        [5, 7, 0, 4, 8, 0, 0, 12, 0],
        [27, 9, 0, 0, 20, 16, 0, 18, 18],
    ]
    orders = list(itertools.permutations(range(3)))
    corners = ((0, 6, 6), (3, 3, 6), (4, 4, 4))
    pairs = list(itertools.combinations(range(3), 2))
    for (p, q), w in zip(itertools.product(orders[:2], orders), weights, strict=True):
        den = sum(w[:3])
        assert min(w) >= 0 and den == sum(w[3:6]) == sum(w[6:]) and den > 0
        for r, s, t in itertools.product(corners, repeat=3):
            values = (
                r,
                tuple(s[p.index(i)] for i in range(3)),
                tuple(t[q.index(i)] for i in range(3)),
            )
            z = sum(
                w[3 * i + j]
                * (values[a][c] * values[b][d] + values[a][d] * values[b][c])
                for i, (a, b) in enumerate(pairs)
                for j, (c, d) in enumerate(pairs)
            )
            # z/(36*den) bounds the normalized perimeter. x=r[0]/4, y=s[0]/4.
            assert z <= (88 + r[0] + s[0]) * den
    print("Resistance: 324 integer corner checks. PASS")


def main():
    pair_bound()
    v.main()
    with gzip.open(HERE / "rigidity.json.gz", "rt") as f:
        proofs = json.load(f)
    counts = collections.Counter()
    steps = 0
    for problem, proof in zip(problems(), proofs, strict=True):
        steps += replay(problem, proof)
        counts[problem[0]] += 1
    assert dict(counts) == {2: 88, 3: 653, 4: 663}
    print("Rigidity:", dict(counts), "leaves,", steps, "integer identities. PASS")


if __name__ == "__main__":
    main()
