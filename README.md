# A Ptolemaic gap for the line graph of the Petersen graph

[Read the six-page paper](paper/petersen.pdf) · [LaTeX source](paper/petersen.tex) · [Main theorem in Lean](QuantumNetwork.lean) · [Opis po polsku](OMOWIENIE.md)

**Research draft, 12 December 2026.** The line graph of Petersen has fifteen vertices and thirty links. For its normalized Ptolemaic edge-sum problem we prove

$$
\frac{64}{3}\leq \kappa_{\mathrm P}(\Lambda(P))\leq \frac{1241}{56}=22.1607142857\ldots
$$

[Tomar v4, Theorem 8.23 and §10.2](https://hexagonmath.org/2612.00226v4) gives an upper bound of 22.49995. The remaining width is 139/168, a reduction of 29.08%. The lower value 64/3 was already present in Tomar. The exact optimum remains undetermined by this argument.

## Scope of verification

| Claim | Evidence |
| --- | --- |
| The explicit objective is the sum over the line graph | Lean checks the edge list, its cardinality, lack of duplicates, incidence and equality to the objective. |
| Upper and lower geometric bounds in Theorem 1 | Lean checks both for the supremum over all real pseudometrics satisfying Ptolemy and the all-weights inequality. |
| The initial target of 355/16 | Lean derives it as a weaker corollary, `originalBound`. |
| General gap 1/8 for non-three-colourable graphs with a triangle partition | Separate mathematical proof in Proposition 5, outside the formalization. |
| GHZ cost for fifteen laboratories under exact SLOCC | Conditional Corollary 6. The upper bound uses Tomar's H1, H5, H6 and H14. The lower bound uses H13. These external results are not imported into the Lean proof. |

The success probability may be arbitrarily small. The result gives no deterministic protocol, expected completion time or guaranteed single-shot saving. The graph here is the **line graph** of Petersen. [Bronder's result](https://arxiv.org/abs/2612.10117) concerns Petersen itself.

## Proof in brief

Normalize the quadratic mass of a pseudometric to at most one. For each of the ten star triangles, measure its perimeter deficit from 9/4. The key local estimate bounds the total distance needed to match two adjacent triangles while fixing their shared point. Transport three labels around a pentagon. A nonidentity return costs at least 19/112 in deficits. Every possible assignment of the fifteen local matches has two vertex-disjoint such pentagons in the underlying graph, so the total deficit is at least 19/56.

## Reproduce the proof

Install [elan](https://github.com/leanprover/elan) and Git. Run these commands from the repository root. Lean 4.24.0 and the Mathlib revision are pinned in the project.

```sh
lake exe cache get Mathlib.Data.Real.Archimedean Mathlib.Tactic.Linarith Mathlib.Tactic.Ring Mathlib.Tactic.NormNum Mathlib.Algebra.BigOperators.Ring.Finset Mathlib.Data.Fintype.BigOperators
lake build
lake env lean QuantumNetwork.lean
```

The cache command is optional. The first run requires network access to obtain dependencies. The main entry point prints theorem dependencies. The finite obstruction is checked by `decide +kernel` with no axioms. The main theorem uses only `propext`, `Classical.choice` and `Quot.sound`. There are no proof placeholders or project-specific axioms.

For additional checks, install Python 3.10+ and Node.js 18+. Neither requires third-party packages.

```sh
python3 scripts/verify.py
```

This checks generated sources against the committed versions, reconstructs Petersen independently as KG(5,2), compares all 30 links, evaluates all 32,768 transports, enumerates 4,782,969 three-block assignments with the first colour fixed, builds the Lean project and audits theorem dependencies. The Lean build itself needs none of these scripts.

To regenerate the two repetitive modules run `python3 scripts/generate.py`. The generator cannot grant a theorem to Lean. The core objective is independently identified with the line graph in [Graph.lean](QuantumNetwork/Graph.lean).

To typeset the draft with a standard TeX Live installation run `cd paper` followed by `pdflatex petersen.tex` twice, or until references stabilize.

## Proof map

| File | Main content |
| --- | --- |
| [Geometry](QuantumNetwork/Geometry.lean) | Five-point tests at arbitrary scale, side bounds and matching inequalities |
| [Pentagon](QuantumNetwork/Pentagon.lean) | Transport on three slots, nonidentity returns and the 19/112 loss |
| [Obstruction](QuantumNetwork/Obstruction.lean) | Kernel proof of the Boolean obstruction for six complementary pairs |
| [Petersen](QuantumNetwork/Petersen.lean) | Applying the local choices to the explicit thirty-term score |
| [Graph](QuantumNetwork/Graph.lean) | Incidence in the generalized Petersen graph G(5,2) |
| [Mass](QuantumNetwork/Mass.lean) | Reduction from all nonnegative weights on fifteen points to five-slot tests |
| [Witness](QuantumNetwork/Witness.lean) | Three-class metric, sum-of-squares certificate and exact witness value |
| [QuantumNetwork](QuantumNetwork.lean) | Supremum bounds and axiom reports |

The paper gives the references, the exact conversion model and an AI assistance disclosure. This is a draft for independent review. The date and comparison refer to the cited versions and do not establish priority.
