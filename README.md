# A Ptolemaic gap for the line graph of the Petersen graph

[Read the paper](paper/petersen.pdf) · [LaTeX source](paper/petersen.tex) · [Main theorem in Lean](QuantumNetwork.lean) · [Opis po polsku](OMOWIENIE.md)

**Research draft, 12 December 2026.** The line graph of Petersen has fifteen vertices and thirty links. For its normalized Ptolemaic edge-sum problem we prove

$$
\frac{64}{3}\leq \kappa_{\mathrm P}(\Lambda(P))\leq \frac{1241}{56}=22.1607142857\ldots
$$

[Tomar v4, Theorem 8.23 and p. 43](https://hexagonmath.org/pdf/2612.00226v4#page=43) gives the general estimate $9t/4-1/(200t^2)$ for this class. At $t=10$ the upper endpoint decreases from 22.49995 to 22.160714…, a **1.51% decrease**. Keeping the known lower endpoint 64/3 fixed, the **interval width decreases by 29.08%** to 139/168. The exact geometric optimum remains open here.

[Local build transcript and input hashes](verification/build.txt) · [GitHub Actions runs](https://github.com/przemeqq/quantum-network/actions) · [Verification workflow](.github/workflows/lean.yml)

## Scope of verification

| Claim | Evidence |
| --- | --- |
| The explicit objective is the sum over the line graph | Lean checks the edge list, its cardinality, lack of duplicates, incidence and equality to the objective. |
| Upper and lower geometric bounds in Theorem 1 | Lean checks both for the supremum over all real pseudometrics satisfying Ptolemy and the all-weights inequality. |
| The initial target of 355/16 | Lean derives it as a weaker corollary, `originalBound`. |
| General gap 1/8 for non-three-colourable graphs with a triangle partition | Lean proves [uniformBound](QuantumNetwork/Gap.lean) for arbitrary finite vertex types. The additive gap 1/8 is 125,000 times the uniform constant in [Tomar v4, Proposition 8.25](https://hexagonmath.org/pdf/2612.00226v4#page=41). |
| GHZ cost for fifteen laboratories under exact SLOCC | Conditional Corollary 6. The upper bound uses Tomar's H1, H5, H6 and H14. The lower bound uses H13. These external results are not imported into the Lean proof. |

Unconditionally, the tensor exponent obeys $20\le\tau\le10\omega$. The maximum cut is 20 and the network decomposes into ten matrix multiplication tensors. Thus $\tau\ge64/3$ would imply $\omega\ge32/15>2$. No converse follows from this argument. H13 is the full rectangular input. The geometric witness does not give a tensor lower bound by itself.

The success probability may be arbitrarily small. The result gives no deterministic protocol, expected completion time or guaranteed single-shot saving. The graph here is the **line graph** of Petersen. [Bronder's result](https://arxiv.org/abs/2612.10117) concerns Petersen itself.

## Proof in brief

Normalize the quadratic mass of a pseudometric to at most one. For each of the ten star triangles, measure its perimeter deficit from 9/4. The key local estimate bounds the total distance needed to match two adjacent triangles while fixing their shared point. Transport three labels around a pentagon. A nonidentity return costs at least 19/112 in deficits. Every possible assignment of the fifteen local matches has two vertex-disjoint such pentagons in the underlying graph, so the total deficit is at least 19/56.

## Scope of the comparison

The two cycles use all ten triangles, but ignore constraints from other cycles and from large supports. The Ptolemy–Zhou relaxation of [Wang et al. v1](https://arxiv.org/abs/2611.37796v1) is the same objective for unit weights. Their Theorem 23 on this packing gives 22.5. Theorem 30 requires at most two deletions to achieve bipartiteness, while this graph needs ten. See §6 of the paper for the calculation and a limited floating-point sensitivity study. Run **python3 scripts/probe.py** with NumPy to repeat the optional 3,120 perturbations.

## Reproduce the proof

Install [elan](https://github.com/leanprover/elan) and Git. Run these commands from the repository root. Lean 4.24.0 and the Mathlib revision are pinned in the project.

```sh
lake exe cache get Mathlib.Data.Real.Archimedean Mathlib.Tactic.Linarith Mathlib.Tactic.Ring Mathlib.Tactic.NormNum Mathlib.Algebra.BigOperators.Ring.Finset Mathlib.Data.Fintype.BigOperators Mathlib.Data.Finset.Max Mathlib.Data.Finset.Powerset Mathlib.Algebra.Order.BigOperators.Group.Finset Mathlib.Logic.Equiv.Basic
lake build
lake env lean QuantumNetwork.lean
```

The cache command is optional. The first run requires network access to obtain dependencies. The main entry point prints theorem dependencies. The finite obstruction is checked by `decide +kernel` with no axioms. The main theorem uses only `propext`, `Classical.choice` and `Quot.sound`. There are no proof placeholders or project-specific axioms.

For additional checks, install Python 3.10+ and Node.js 18+. Neither requires third-party packages.

```sh
python3 scripts/verify.py
```

This checks generated sources against the committed versions, reconstructs Petersen independently as KG(5,2), compares all 30 links, evaluates all 32,768 transports, enumerates 4,782,969 three-block assignments with the first colour fixed, checks all cuts up to complementation, builds the Lean project and audits theorem dependencies. The Lean build itself needs none of these scripts.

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
| [Mass](QuantumNetwork/Mass.lean) | Reduction from all nonnegative weights on any finite vertex set to five-slot tests |
| [Transport](QuantumNetwork/Transport.lean) | Alignment and cost of a return permutation on triples |
| [Uniform](QuantumNetwork/Uniform.lean) | Extending a consistent colouring and handling disconnected components |
| [Gap](QuantumNetwork/Gap.lean) | Supremum bound for graphs presented by triangle partitions |
| [Witness](QuantumNetwork/Witness.lean) | Three-class metric, sum-of-squares certificate and exact witness value |
| [QuantumNetwork](QuantumNetwork.lean) | Supremum bounds and axiom reports |

The paper gives the references, the exact conversion model and an AI assistance disclosure. This is a draft for independent review. The date and comparison refer to the cited versions and do not establish priority.
