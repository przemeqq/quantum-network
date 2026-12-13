# Ptolemaic bounds for graphs with a triangle decomposition

## Research branch · The uniform gap and the seven-vertex optimum

[New five-page draft](paper/clique.pdf) · [LaTeX source](paper/clique.tex) · [Previous draft including Petersen](paper/sharpened.pdf) · [Rational certificates](certificates)

This branch extends [v1.0](https://github.com/przemeqq/quantum-network/tree/v1.0). The archived papers below retain their original statements. The results apply to the normalized geometric problem.

| Quantity | v1.0 | Research branch | Lean result |
| --- | --- | --- | --- |
| Best universal gap $c_*$ for non-three-colourable graphs with a triangle partition | $[5/32,7/6]$ | $[3/16,11/20]$ | [uniformThreeSixteenths](QuantumNetwork/Gap.lean) and [Example.ceiling](QuantumNetwork/Seven.lean) |
| Seven-vertex example $\kappa_{\mathrm P}$ | upper bound $283/32$ | **exactly $169/20$** | [Example.exactSeven](QuantumNetwork/Seven.lean) |
| Petersen line graph $\kappa_{\mathrm P}(\Lambda(P))$ | $[64/3,1241/56]$ | $[64/3,2209/100]$ | [improvedBounds](QuantumNetwork.lean) |

The guaranteed uniform gap increases by **20%** over v1.0 and **3.125%** over the previous draft's $2/11$. The interval for $c_*$ narrows by **64.12%** relative to v1.0. The exact universal gap and Petersen optimum remain open here.

### Where a smaller deficit could occur

The seven-vertex example attains deficit $11/20$. Each of the following restrictions forces a deficit at least that large for every admissible pseudometric on a non-three-colourable graph with a triangle partition.

- **A four-clique in the graph.** The partition must contain one of the two configurations in [Core7](QuantumNetwork/Core7.lean) or [Core10](QuantumNetwork/Core10.lean). Lean checks both inequalities for arbitrary placements, including repeated points.
- **At most six partition triangles.** An exhaustive check visits 89,105 incidence patterns on six labelled triangle positions, including padded smaller cases. The 4,440 non-three-colourable patterns without a four-clique each contain one of five certified configurations.
- **At most five metric points after identifying zero distances.** The proof first treats zero-length edges in a minimal non-three-colourable subpartition. It then checks all minimal obstructions on five labels, allowing repeated triples.

Any improvement on the example therefore requires a graph without a four-clique, at least seven partition triangles and at least six distinct metric points. The reductions are proved in the [draft](paper/clique.pdf). The finite enumerations and polynomial identities are checked with exact arithmetic by [certificates.py](scripts/certificates.py). The earlier [three-point theorem](QuantumNetwork/ThreeClass.lean) also has a Lean proof.

Run `python3 scripts/verify.py` to check the generated sources, rational calculations, Lean proofs and theorem axioms. The largest kernel reduction can take several minutes. An OpenAI model developed the extensions, produced the verification files and wrote the drafts.

## Archived preprints · v1.0

[Uniform gap (PDF)](paper/uniform.pdf) · [Petersen line graph (PDF)](paper/petersen.pdf) · [Lean theorems](QuantumNetwork.lean) · [Opis po polsku](OMOWIENIE.md)

**Przemysław Lepiarz · [Preprints v1.0](https://github.com/przemeqq/quantum-network/tree/v1.0) · 13 December 2026**

**Citation for both preprints and the Lean proofs**

Lepiarz, P. (2026). *Ptolemaic bounds for graphs with a triangle decomposition* (Version 1.0). [Zenodo](https://zenodo.org/records/25150237). <https://doi.org/10.5281/zenodo.25150237>

### A uniform gap of 5/32 in v1.0

[*A uniform Ptolemaic gap for graphs with a triangle decomposition*](paper/uniform.pdf) was submitted to Hexagon on 13 December 2026 as `hexagon:2612.01641`.

Let the edges of a finite simple graph $G$ partition into $t$ triangles. If $G$ has no proper three-colouring, the normalized Ptolemaic edge sum satisfies

$$
\kappa_{\mathrm P}(G) \leq \frac{9t}{4}-\frac{5}{32}.
$$

We maximize the sum of edge lengths over Ptolemaic pseudometrics $d$ with $C(d)\le1$, where $C(d)=2\max_p\sum_{u,v}p_u p_v\,d(u,v)$ and $p$ ranges over probability vectors. The sum in $C(d)$ counts **ordered pairs**. The objective counts each edge once, and $\kappa_{\mathrm P}(G)$ is its supremum. Scaling any nonzero $d$ by $1/C(d)$ gives exactly [Tomar's normalization, §8.1](https://hexagonmath.org/pdf/2612.00226v4#page=24).

[Tomar v4, Theorem 8.23](https://hexagonmath.org/pdf/2612.00226v4#page=40) characterizes equality at $9t/4$ by three-colourability. In the other case the following estimates give a lower bound on the additive gap $9t/4-\kappa_{\mathrm P}(G)$.

| Source | Guaranteed gap |
| --- | ---: |
| [Tomar v4, Theorem 8.23](https://hexagonmath.org/pdf/2612.00226v4#page=40) | $1/(200t^2)$ |
| [Tomar v4, Proposition 8.25](https://hexagonmath.org/pdf/2612.00226v4#page=41) | $10^{-6}$ |
| [Earlier transport estimate, §4 remark](paper/petersen.pdf) | $1/8$ |
| [Uniform gap, Theorem 1](paper/uniform.pdf) · [Lean proof](QuantumNetwork/Gap.lean) | $5/32$ |

The bound $5/32$ improves both estimates of Tomar for every $t\ge1$. For adjacent triangles with combined perimeter deficit $\Delta\le5/32$, a second mass test with weight $5/2$ at the shared vertex lowers the matching bound from $4\Delta$ to $3\Delta$. A cycle that permutes the colours then forces the stated total deficit.

Let $c_*$ be the infimum of $9t/4-\kappa_{\mathrm P}(G)$ over all graphs satisfying the theorem’s hypotheses. The theorem and the [Petersen witness](QuantumNetwork/Witness.lean) give

$$
\frac{5}{32}\le c_* \le \frac{45}{2}-\frac{64}{3}=\frac{7}{6}.
$$

The upper bound uses one graph with $t=10$. The related problem in [Tomar v4, §10.2](https://hexagonmath.org/pdf/2612.00226v4#page=51) concerns the tensor exponent for line graphs of class-two cubic graphs. [Equation (18) on p. 22](https://hexagonmath.org/pdf/2612.00226v4#page=22) expresses the exponent as the maximum sum of edge prices over spectral points. Under H1, H5, H6 and H14, [Proposition 8.4 on p. 24](https://hexagonmath.org/pdf/2612.00226v4#page=24) and Theorem 8.23 give $\tau(G)\le\kappa(G)\le\kappa_{\mathrm P}(G)$. H14 alone gives $\tau(G)\le\kappa_m(G)$ over all pseudometrics.

[Uniform proof in LaTeX](paper/uniform.tex) · [Colouring argument in Lean](QuantumNetwork/Uniform.lean) · [Seven-vertex example](QuantumNetwork/Example.lean)

### Petersen line graph in v1.0

The line graph of Petersen has fifteen vertices and thirty links. For its normalized Ptolemaic edge-sum problem we prove

$$
\frac{64}{3}\leq \kappa_{\mathrm P}(\Lambda(P))\leq \frac{1241}{56}=22.1607142857\ldots
$$

With the lower endpoint fixed at $64/3$, using two disjoint pentagons **narrows the interval by 18.1%** relative to the uniform gap theorem. The exact geometric optimum remains open.

| Estimate for ten triangles | Upper endpoint | Interval width |
| --- | ---: | ---: |
| [Tomar v4, Theorem 8.23, p. 43](https://hexagonmath.org/pdf/2612.00226v4#page=43) | $45/2-1/20000$ | $7/6-1/20000$ |
| [Uniform gap, Theorem 1](paper/uniform.pdf) | $715/32$ | $97/96$ |
| [Petersen, Theorem 1](paper/petersen.pdf) | $1241/56$ | $139/168$ |

The relative reduction is $1-(139/168)/(97/96)=123/679$. Relative to Tomar's estimate the upper endpoint falls by 1.51% and the width by 29.08%.

[Petersen proof in LaTeX](paper/petersen.tex) · [Verification workflow](.github/workflows/lean.yml)

## Scope of verification

| Claim | Evidence |
| --- | --- |
| The explicit objective is the sum over the line graph | Lean checks the edge list, its cardinality, lack of duplicates, incidence and equality to the objective. |
| Upper and lower geometric bounds for the Petersen line graph | Lean checks both for the supremum over all real pseudometrics satisfying Ptolemy and the all-weights inequality. |
| The initial target of 355/16 | Lean derives it as a weaker corollary, `originalBound`. |
| General gaps 5/32 and 1/8 | Lean proves [uniformBound and uniformEighth](QuantumNetwork/Gap.lean) for the supremum on any finite vertex type. The union of the triangle edges represents the graph. The triples are injective and meet pairwise in at most one vertex. |
| GHZ cost for fifteen laboratories under exact SLOCC | Conditional Corollary 5. The upper bound uses Tomar's H1, H5, H6 and H14. The lower bound uses H13. These external results are not imported into the Lean proof. |

Unconditionally, the tensor exponent obeys $20\le\tau\le10\omega$. The maximum cut is 20 and the network decomposes into ten matrix multiplication tensors. Thus $\tau\ge64/3$ would imply $\omega\ge32/15>2$. No converse follows from this argument. H13 is the full rectangular input. The geometric witness does not give a tensor lower bound by itself.

The success probability may be arbitrarily small. The result gives no deterministic protocol, expected completion time or guaranteed single-shot saving. The graph here is the **line graph** of Petersen. [Bronder's result](https://arxiv.org/abs/2612.10117) concerns Petersen itself.

## Petersen proof in brief

Normalize the quadratic mass of a pseudometric to at most one. For each of the ten star triangles, measure its perimeter deficit from 9/4. The key local estimate bounds the total distance needed to match two adjacent triangles while fixing their shared point. Transport three labels around a pentagon. A nonidentity return costs at least 19/112 in deficits. Every possible assignment of the fifteen local matches has two vertex-disjoint such pentagons in the underlying graph, so the total deficit is at least 19/56.

## Scope of the comparison

The two cycles use all ten triangles, but ignore constraints from other cycles and from large supports. The Ptolemy–Zhou relaxation of [Wang et al. v1](https://arxiv.org/abs/2611.37796v1) is the same objective for unit weights. Their Theorem 23 on this packing gives 22.5. Theorem 30 requires at most two deletions to achieve bipartiteness, while this graph needs ten. See §6 of the Petersen paper for the calculation and a limited floating-point sensitivity study. Run **python3 scripts/probe.py** with NumPy to repeat the optional 3,120 perturbations.

## Reproduce the proof

All Lean sources in v1.0 are byte-for-byte identical to those at [proof revision 2c686b2](https://github.com/przemeqq/quantum-network/tree/2c686b272331cb1ab305bff98df5694bcd5cd6cc). Its [GitHub Actions run 49031883833](https://github.com/przemeqq/quantum-network/actions/runs/49031883833) passed. The [local build transcript](https://github.com/przemeqq/quantum-network/blob/2c686b272331cb1ab305bff98df5694bcd5cd6cc/verification/build.txt) records SHA-256 checksums of the Lean sources, build configuration, dependency manifest and verification scripts. The [current workflow runs](https://github.com/przemeqq/quantum-network/actions) track later revisions.

Install [elan](https://github.com/leanprover/elan) and Git. Run these commands from the repository root. Lean 4.24.0 and the Mathlib revision are pinned in the project.

```sh
lake exe cache get Mathlib.Data.Real.Archimedean Mathlib.Tactic.Linarith Mathlib.Tactic.Ring Mathlib.Tactic.NormNum Mathlib.Algebra.BigOperators.Ring.Finset Mathlib.Data.Fintype.BigOperators Mathlib.Data.Finset.Max Mathlib.Data.Finset.Powerset Mathlib.Algebra.Order.BigOperators.Group.Finset Mathlib.Logic.Equiv.Basic
lake build
lake env lean QuantumNetwork.lean
```

The cache command is optional. The first run requires network access to obtain dependencies. The main entry point prints theorem dependencies. The finite obstruction is checked by `decide +kernel` with no axioms. The geometric bounds use only `propext`, `Classical.choice` and `Quot.sound`. There are no proof placeholders or project-specific axioms.

For additional checks, install Python 3.10+ and Node.js 18+. Neither requires third-party packages.

```sh
python3 scripts/verify.py
```

This checks the five local estimates, both cycle estimates and the seven-vertex witness with exact arithmetic, checks generated sources against the committed versions, reconstructs Petersen independently as KG(5,2), compares all 30 links, evaluates all 32,768 transports, enumerates 4,782,969 three-block assignments with the first colour fixed, checks all cuts up to complementation, builds the Lean project and audits theorem dependencies. The Lean build itself needs none of these scripts.

To regenerate the two repetitive modules run `python3 scripts/generate.py`. The generator cannot grant a theorem to Lean. The core objective is independently identified with the line graph in [Graph.lean](QuantumNetwork/Graph.lean).

To build the research note, run `pdflatex sharpened.tex` in `paper` until references stabilize. To typeset the preprints with TeX Live, run `cd paper` and then `pdflatex uniform.tex` and `pdflatex petersen.tex` twice each, or until references stabilize.

## Proof map

| File | Main content |
| --- | --- |
| [Geometry](QuantumNetwork/Geometry.lean) | Five-point tests at arbitrary scale, side bounds and matching inequalities |
| [Pentagon](QuantumNetwork/Pentagon.lean) | Transport on three slots, nonidentity returns and the 41/200 loss |
| [Obstruction](QuantumNetwork/Obstruction.lean) | Kernel proof of the Boolean obstruction for six complementary pairs |
| [Petersen](QuantumNetwork/Petersen.lean) | Applying the local choices to the explicit thirty-term score |
| [Graph](QuantumNetwork/Graph.lean) | Incidence in the generalized Petersen graph G(5,2) |
| [Mass](QuantumNetwork/Mass.lean) | Reduction from all nonnegative weights on any finite vertex set to five-slot tests |
| [Transport](QuantumNetwork/Transport.lean) | Alignment and cost of a return permutation on triples |
| [Uniform](QuantumNetwork/Uniform.lean) | Extending a consistent colouring and handling disconnected components |
| [Gap](QuantumNetwork/Gap.lean) | Supremum bound for graphs presented by triangle partitions |
| [Example](QuantumNetwork/Example.lean) | The seven-vertex graph in §3 of the uniform paper, including its non-colourability and the bound 283/32 |
| [ThreeClass](QuantumNetwork/ThreeClass.lean) | Lower bound 11/20 for any map into a three-point space, assuming at least four triangles and no three-colouring |
| [Seven](QuantumNetwork/Seven.lean) | Seven-vertex witness of score 169/20 and the ceiling 11/20 |
| [Witness](QuantumNetwork/Witness.lean) | Three-class metric, sum-of-squares certificate and exact witness value |
| [QuantumNetwork](QuantumNetwork.lean) | Supremum bounds and axiom reports |

## Attribution and licenses

Both preprints disclose the use of an OpenAI model. Comparisons refer to the cited versions. No priority claim is made.

© 2026 Przemysław Lepiarz. The Lean proofs, scripts and build configuration use [Apache 2.0](LICENSES/Apache-2.0.txt). The papers, figures and documentation use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). See [LICENSE](LICENSE) for scope and attribution.
