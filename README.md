# Ptolemaic bounds for graphs with a triangle decomposition

> **[Wersja 3.0 do recenzji](paper/iteration-4/README.md)** · Nowe dowody i certyfikaty. Dla uniwersalnego 11/20 pozostają podziały na 7–10 trójkątów. Poniższy opis wydania 2.0 zachowuje stan z 13 grudnia.

**Przemysław Lepiarz · 13 December 2026** · [Omówienie po polsku](OMOWIENIE.md) · [Lean proofs](QuantumNetwork.lean) · [Verification record](verification/build.txt)

**Can AI apply new mathematics to a known open problem?** We also wanted to know how long it would take to find an application, check a result and improve it. In [this experiment](#the-research-experiment), two iterations took **about a day**, with **less than eight hours of human work** by the author’s estimate.

## Preprints by version

| Repository release | Preprint | Files | Hexagon |
| --- | --- | --- | --- |
| **3.0 RC** | **Cubic** · granica 3/2 | [PDF](paper/iteration-3/CubicThreshold.pdf) · [TeX](paper/iteration-3/cubic-threshold/CubicThreshold.tex) | Do recenzji |
| **3.0 RC** | **Cubic** · poprawka −4/t i stabilność | [PDF](paper/iteration-4/cubic/first-order.pdf) · [TeX](paper/iteration-4/cubic/first-order.tex) | Do recenzji |
| **3.0 RC** | **Pakowanie przeszkód** · ostra poprawka dla rosnącej wagi | [PDF](paper/iteration-4/packing/packing.pdf) · [TeX](paper/iteration-4/packing/packing.tex) | Do recenzji |
| **3.0 RC** | **Uniform** · ponad 2/5, ponad 11/20 dla t ≥ 11 | [PDF](paper/iteration-4/uniform/uniform.pdf) · [TeX](paper/iteration-4/uniform/uniform.tex) | Do recenzji |
| **2.0** | **Uniform** · gap of 3/10 | [PDF](paper/v2.0/uniform.pdf) · [TeX](paper/v2.0/uniform.tex) | [2612.01641v2](https://hexagonmath.org/2612.01641v2) |
| **2.0** | **Cubic** · all class-two cubic graphs, including Petersen | [PDF](paper/v2.0/cubic.pdf) · [TeX](paper/v2.0/cubic.tex) | [2612.02049v1](https://hexagonmath.org/2612.02049v1) |
| **1.0** | **Uniform** · gap of 5/32 | [PDF](paper/uniform.pdf) · [TeX](paper/uniform.tex) | [2612.01641v1](https://hexagonmath.org/2612.01641v1) |
| **1.0** | **Petersen** · original case study | [PDF](paper/petersen.pdf) · [TeX](paper/petersen.tex) | — |

Hexagon numbers each paper independently. Repository release 2.0 contains the second version of *Uniform* and the first version of *Cubic*.

**Version 1.0** remains available at the same [PDF and source paths](paper/). The [v1.0 tag](https://github.com/przemeqq/quantum-network/tree/v1.0) preserves the matching Lean proofs. Cite [Zenodo 10.5281/zenodo.25150237](https://doi.org/10.5281/zenodo.25150237) for that edition.

**Version 2.0** · [Zenodo 10.5281/zenodo.25166748](https://doi.org/10.5281/zenodo.25166748) · [GitHub tag v2.0](https://github.com/przemeqq/quantum-network/tree/v2.0) · [Papers and sources](paper/v2.0/)

*Uniform* improves the general bound and gives three sharp special cases. *Cubic* extends the Petersen study to all class-two cubic graphs and narrows the Petersen interval.

## The research experiment

We started from [OpenAI’s work on the geometry of the asymptotic spectrum of tensors](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) and asked the model to explore five open problems in physics, including at least two in quantum physics. A failed proof would also have been informative. The test was whether the argument would survive verification.

### Why `quantum-network`?

The name comes from a network of **15 laboratories**. Each has a share of the same Greenberger–Horne–Zeilinger (GHZ) states. They want one independent Bell pair on each of **30 links**. As they prepare many copies of the network, how many GHZ states do they need per copy? The [original Petersen paper, §5](paper/petersen.pdf) considers exact conversion by stochastic local operations and classical communication (SLOCC), allowing any positive probability of success.

The Petersen graph has ten vertices and fifteen edges. Each edge represents one lab. Two labs need a Bell pair if their edges meet. This gives the **line graph of Petersen**. The three edges meeting at each vertex give a triangle of links, ten triangles in all. The new geometry lets us represent the price of a link as a distance. How much do we lose when we try to maximise the perimeters of all ten triangles at once?

This led to [Tomar’s open question about graph tensors, §10.2](https://hexagonmath.org/pdf/2612.00226v4#page=51). Our geometric bounds are unconditional. Applying them to the quantum cost requires [additional hypotheses](#the-two-estimates). The exact cost remains open.

### Two iterations in about a day

The author set the goal, requested formal verification, reviewed parts of the work and asked for a stronger result. An OpenAI model developed the arguments, wrote the Lean proofs and verification scripts, and drafted the papers. The [verification summary](#verification-scope) distinguishes formal proofs, exact computations and written arguments.

| Date and time (UTC, 2026) | Milestone in Git |
| --- | --- |
| 12 Dec, 21:03:40 | [First commit](https://github.com/przemeqq/quantum-network/commit/9960c0b542ce72a45b830a5c9749763d65530420) about half an hour after the initial question. |
| 12 Dec, 22:02:20 | [v1 proofs](https://github.com/przemeqq/quantum-network/commit/2c686b272331cb1ab305bff98df5694bcd5cd6cc) for the Petersen case and the general gap of $5/32$. |
| 13 Dec, 08:46:49 | [v1.0 release](https://github.com/przemeqq/quantum-network/commit/70e8455fd1295a32c363d7a3528595ddbd90508e) after review of both preprints. |
| 13 Dec, 20:20:35 | [v2 proofs](https://github.com/przemeqq/quantum-network/commit/aca2ca4e71c97e500e9a80ca9b4014bca3c677c6) for the general gap of $3/10$ and the stronger $11/20$ for line graphs of class-two cubic graphs. |
| 13 Dec, 21:18:10 | [v2.0 release](https://github.com/przemeqq/quantum-network/commit/1e1d10b3d96d9ca880930785f76e32a44624fdf7) with both revised preprints, **24 h 14 min** after the first commit. |

The first iteration took a few hours of active work across the evening and the following morning. The author estimates **about four hours of human work for v1** and **under eight hours for both versions combined**. Elapsed time includes the overnight break and ends at the v2.0 release, before subsequent moderation.

The v1 proof traced colours around cycles. The v2 proof compared every triangle to a single reference triangle. The **12 hours and 31 minutes between releases** were enough to develop and check a new argument that improved the guaranteed gap by **92%**.

## What changed since v1.0

| Geometric quantity | Version 1.0 | Version 2.0 |
| --- | --- | --- |
| Best universal gap $c_*$ | $[5/32,7/6]$ | $[3/10,11/20]$ |
| Gap for all class-two cubic line graphs | $5/32$ | At least $11/20$ |
| Petersen line-graph optimum | $[64/3,1241/56]$ | $[64/3,439/20]$ |

The guaranteed universal gap increases by 92%. The width of the universal interval decreases from $97/96$ to $1/4$. The Petersen interval shrinks from $139/168$ to $37/60$, a reduction of 25.5%.

## The two estimates

Let $G$ be a finite simple graph whose edges partition into $t$ triangles. For a Ptolemaic pseudometric $d$ impose the mass inequality

```math
4 \sum_{i \lt j} w_i w_j d_{ij} \le \Bigl(\sum_i w_i\Bigr)^2
\qquad (w_i \ge 0).
```

Write $\kappa_{\mathrm P}(G)$ for the supremum of the edge sum, counting each edge once. Each triangle has perimeter at most $9/4$. The loss is $\Delta(G)=9t/4-\kappa_{\mathrm P}(G)$.

**General graphs.** If $G$ has no proper three-colouring, then $\Delta(G)\ge3/10$. The stronger $11/20$ holds if $G$ contains a four-clique or $t\le6$. For arbitrary $t$ it also holds pointwise for pseudometrics with at most six points after identifying zero distances. The example attaining $11/20$ has four triangles and optimum $169/20$. Its witness uses three metric points.

**Cubic graphs.** Let $X$ be a finite simple cubic graph of order $t$ with no proper three-edge-colouring. The incident triples at its vertices partition the edges of its line graph $\Lambda(X)$. We obtain

```math
\Delta(\Lambda(X)) \ge \min\Bigl\lbrace \frac{t+34}{80},\frac{3}{5} \Bigr\rbrace \ge \frac{11}{20}.
```

The gap is at least $23/40$ for $t\ge12$ and $3/5$ for $t\ge14$. A bridge gives $3/5$ at every order, strengthened to $11/10$ at order ten and $17/20$ at order twelve. For Petersen the new uniform bound gives $45/2-11/20=439/20$. The exact optimum is open. A gap of $3/5$ for the entire class would require further work at orders ten and twelve.

**Tensor implications.** The geometric results are unconditional. Under (H1), (H5), (H6) and (H14) of [Tomar v4, §10.2](https://hexagonmath.org/pdf/2612.00226v4#page=51), the upper bounds carry over to the graph tensor exponent. The Petersen tensor lower bound $64/3$ requires (H13) separately. Its square case already implies $\omega\ge9/4>2$. The exact tensor values and best uniform constant remain open.

## Verification scope

Both manuscripts point to the immutable [proof revision aca2ca4](https://github.com/przemeqq/quantum-network/commit/aca2ca4e71c97e500e9a80ca9b4014bca3c677c6) and its [Actions run](https://github.com/przemeqq/quantum-network/actions/runs/49158960397). The Lean sources, certificates and verification scripts in version 2.0 are identical to those at this revision. The [local record](verification/build.txt) includes the SHA-256 manifest and the 34 theorem dependencies checked by the audit.

| Result | Verification |
| --- | --- |
| Both local inequalities | Lean checks the seventeen rational identities, all case splits and the choice of a least-cost matching. See [LocalBounds](QuantumNetwork/LocalBounds.lean) and [Matching](QuantumNetwork/Matching.lean). |
| Universal $3/10$ for $t\ge7$ | Lean theorem [Labels.uniformLarge](QuantumNetwork/Conflict.lean). |
| Smaller partitions and metrics on at most six points | Written reductions, rational certificates and exact enumeration in [certificates.py](scripts/certificates.py) and [margins.py](scripts/margins.py). The checks cover 89,105 incidence patterns and 1,048,576 supports. |
| Four-clique templates and sharp example | [core7](QuantumNetwork/Core7.lean), [core10](QuantumNetwork/Core10.lean) and [Example.exactSeven](QuantumNetwork/Seven.lean) in Lean. The reduction from an arbitrary clique is in the first paper. |
| Class-two cubic bound | Lean [Labels.parity and Labels.cubicBound](QuantumNetwork/Parity.lean) for at least ten stars, with each point in exactly two triples. The graph-to-star translation and small-order classification are in the second paper. [cubic.py](scripts/cubic.py) independently checks the classification through order ten. |
| Bridges | Lean [small0](QuantumNetwork/Bridge.lean) checks the five-star inequality. The cut argument is in the second paper. |
| Petersen interval | Lean [boundsV2](QuantumNetwork.lean), with [line-graph identification](QuantumNetwork/Graph.lean), [lower witness](QuantumNetwork/Witness.lean) and [upper bound](QuantumNetwork/PetersenUpper.lean). |

The local matching identities are also expanded with exact rational arithmetic and [checked independently by interpolation](scripts/interpolate.py). The Lean audit allows only `propext`, `Classical.choice` and `Quot.sound`. The finite obstruction is axiom-free. The tensor implications rely on the cited literature and are outside the Lean development.

### Earlier Lean results

The audit still checks the earlier theorems. Some modules also supply definitions used in the current proofs.

| Earlier work | Current result |
| --- | --- |
| [Pentagon](QuantumNetwork/Pentagon.lean) and [Transport](QuantumNetwork/Transport.lean) use paths and cycles of triangle matchings. | [Matching](QuantumNetwork/Matching.lean) and [Conflict](QuantumNetwork/Conflict.lean) compare each triangle to one reference triangle. |
| [Uniform at v1.0](https://github.com/przemeqq/quantum-network/blob/v1.0/QuantumNetwork/Uniform.lean) proved $5/32$. The current [Uniform](QuantumNetwork/Uniform.lean) and [Gap](QuantumNetwork/Gap.lean) also prove the intermediate $3/16$. | [Labels.uniformLarge](QuantumNetwork/Conflict.lean) proves $3/10$ for $t\ge7$. For $t\le6$ the first preprint proves $11/20$ with exact finite checks. |
| [bounds and improvedBounds](QuantumNetwork.lean) give Petersen upper endpoints $1241/56$ and $2209/100$. | [boundsV2](QuantumNetwork.lean) gives $439/20$. |

## Reproduction

Install [elan](https://github.com/leanprover/elan), Git, Python 3.10+ and Node.js 18+. The project pins Lean 4.24.0 and Mathlib. Python and Node.js use only their standard libraries for verification. Run from the repository root with network access for the initial dependency download.

```sh
lake exe cache get Mathlib.Data.Real.Archimedean Mathlib.Tactic.Linarith Mathlib.Tactic.Ring Mathlib.Tactic.NormNum Mathlib.Algebra.BigOperators.Ring.Finset Mathlib.Data.Fintype.BigOperators Mathlib.Data.Finset.Max Mathlib.Data.Finset.Powerset Mathlib.Algebra.Order.BigOperators.Group.Finset Mathlib.Logic.Equiv.Basic
python3 scripts/verify.py
```

The cache command is optional. The verifier regenerates the proof inputs in memory, compares them with the committed sources, checks the finite computations, builds the project through Lake and audits the printed theorem dependencies. It serializes the largest kernel computations. Historical checks also report earlier bounds.

To verify the input hashes on Linux, run

```sh
grep -E '^[0-9a-f]{64}  ' verification/build.txt | sha256sum --check -
```

To build the two version 2.0 PDFs with TeX Live, run

```sh
cd paper/v2.0
for name in uniform cubic; do
  for pass in 1 2 3; do
    pdflatex -halt-on-error -interaction=nonstopmode "$name.tex" || exit 1
  done
done
```

## Citation and history

Lepiarz, P. (2026). *Ptolemaic bounds for graphs with a triangle decomposition* (Version 2.0). Zenodo. [10.5281/zenodo.25166748](https://doi.org/10.5281/zenodo.25166748).

For a single paper, see the [Hexagon identifiers by version](#preprints-by-version). For the full release, use the DOI for the edition you consulted. The [DOI for all versions](https://doi.org/10.5281/zenodo.25150236) resolves to the latest edition.

The [intermediate drafts at 65f39e7](https://github.com/przemeqq/quantum-network/tree/65f39e7ecb317e89fc4d61630448254420739795/paper) document the earlier estimates. The two version 2.0 preprints supersede those drafts.

An OpenAI model developed the arguments, generated the certificates and Lean proofs, and drafted the preprints. Comparisons refer to the cited versions.

© 2026 Przemysław Lepiarz. Proofs, scripts and build configuration use [Apache 2.0](LICENSES/Apache-2.0.txt). Papers, figures and documentation use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). See [LICENSE](LICENSE).
