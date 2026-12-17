# The sharp limiting Ptolemaic gap for cubic line graphs

Research draft for review, 17 December 2026. The PDF and LaTeX file have the same base name. The proof of Proposition 3 uses the two certificate files in this directory.

## Reproduction

Run in this directory with Python 3.10 or later. No installations or network access are required. Leave Python assertions enabled.

```sh
python3 verify.py
python3 crosscheck.py
```

The expected transcripts are in `verification.txt` and `crosscheck.txt`. On systems with GNU coreutils, the command `sha256sum --check SHA256SUMS` checks the distribution. A normal TeX Live installation can build the paper by running `pdflatex CubicThreshold.tex` three times.

## What to check

1. Section 2 uses Lemma 2 in [Grenfell v1](https://hexagonmath.org/2612.03155v1) as an input. The geometric lower bounds for the two resistance regimes depend on that coordinate lemma and the new local argument. They do not depend on the matching estimates in Section 3.
2. The main verifier expands each local bound at 27 corners, reconstructs the complete initial patch list from colour slots, checks every expansion, finds each claimed recolouring by exhaustive search and compares integer coefficients in all 2,017 identities. It does not trust an LP optimum. The compressed file holds proof trees, not a list of graphs up to some order.
3. The second program checks the same identities from scalar evaluations, including the zero vector, the unit vectors and all their pairwise sums with repetition. This set determines every polynomial of degree at most two. The program shares the patch expansion routine with the first verifier. It also checks the two explicit scores on iterated triangle expansions of Petersen through 200 vertices. Those examples supplement the proof for arbitrary order.
4. The arguments outside the finite reduction are mathematical prose. In particular, review the boundary argument for five bad vertices, why open stubs of identical endpoint and colour can be permuted without inherited height conditions, and how the exterior budget in (9) is used. Section 3 uses the matching estimates in [Grenfell, Section 6](https://hexagonmath.org/pdf/2612.03155v1). The cited inputs are not reverified here.
5. The conditional statement about the tensor exponent uses [Tomar v5](https://hexagonmath.org/2612.00226v5), not the hypothesis numbering of v4. No formal proof in Lean or external peer review is claimed.

## Data layout

Each root in `patches.json.gz` is a list of a target flag (0 for 6 and 1 for 13/2), the initial number of bad stars, an ordered edge list, and a tree. Each edge has two endpoints and a colour numbered from 0. A second endpoint of −1 denotes a stub. A growth node records a stub index and all branches indexed by the set of old stubs that meet the new vertex. A repair leaf is the string "repair". A polynomial leaf stores the multiplier N and the nonzero terms in (10). The file `local.json` contains 72 local rows in the order described in Section 6. The verifier defines the precise indexing.

The certificate search used numerical linear programming and reconstruction over the rationals. The certificate files suffice to replay the proof without rerunning that search. The experimental search code is not required or included.

