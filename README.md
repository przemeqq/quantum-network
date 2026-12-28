# Sharp Ptolemaic bounds for cycle packings and triangle decompositions

[English (canonical)](#english) · [Polski (tłumaczenie)](#polski) · [Papers and earlier editions](paper/README.md) · [Cycle verification](paper/v4.0/VERIFY.md) · [Triangle verification](FORMALIZATION.md)

## English

**[Version 4.0](https://github.com/przemeqq/quantum-network/releases/tag/v4.0) · Przemysław Lepiarz · December 2026**

[Preprints and supplements](paper/v4.0/README.md#english) · [Verification guide](paper/v4.0/VERIFY.md#english) · [Research timeline](#the-research-experiment) · [Why quantum-network](#why-quantum-network)

**Two squares can each have perimeter four. Can they both reach four at once?** Suppose the squares share two vertices, adjacent in one square and opposite in the other, and no edges. Their largest combined perimeter in an admissible Ptolemaic pseudometric is $25/4$. The loss is $7/4$. The two new preprints explain how this loss depends on the cycles and their weights.

| Preprint · version 1 | English | Polish | Zenodo DOI | Hexagon |
|---|---|---|---|---|
| I. Sharp Ptolemaic bounds for fractional packings of incompatible cycles | [PDF](paper/v4.0/en/cycles.pdf) · [TeX](paper/v4.0/en/cycles.tex) | [PDF](paper/v4.0/pl/cycles.pdf) · [TeX](paper/v4.0/pl/cycles.tex) | [10.5281/zenodo.25710913](https://doi.org/10.5281/zenodo.25710913) | [2612.10141v1](https://hexagonmath.org/2612.10141v1) |
| II. Odd-cycle packings without a length restriction | [PDF](paper/v4.0/en/odd.pdf) · [TeX](paper/v4.0/en/odd.tex) | [PDF](paper/v4.0/pl/odd.pdf) · [TeX](paper/v4.0/pl/odd.tex) | [10.5281/zenodo.25710918](https://doi.org/10.5281/zenodo.25710918) | [2612.10140v1](https://hexagonmath.org/2612.10140v1) |

**Start with [Paper II](paper/v4.0/en/odd.pdf).** An odd-cycle packing of weight $b>0$ in a graph of total edge weight $W$ gives

```math
\kappa_{\rm P}(G,w)\le W-b+\frac{b^2}{4(W-2b)}.
```

This removes the length restriction in [Wang et al., Theorem 23](https://arxiv.org/html/2611.37796v1#Thmtheorem23). For $W>3b$ the paper characterises equality and all maximising pseudometrics at equality. Section 5 applies the bound to even cycles of possibly different lengths.

**[Paper I](paper/v4.0/en/cycles.pdf#page=2)** gives the exact maximum over graphs and lists of cycles of a common length $n\ge4$. For a particular graph it gives an upper bound. Here $T$ is the sum of the cycle weights and $\nu$ is the required packing weight of incompatible subfamilies. The even case gives $nT-2\nu+\nu^2/(nT-4\nu)$. The odd case has a separate formula for pentagons when $2\nu\le T\lt3\nu$. Read the proof with [odd lengths from seven](paper/v4.0/en/review-long.pdf) or [pentagons](paper/v4.0/en/review-five.pdf).

Both papers study the geometric relaxation $\kappa_{\rm P}$. Both use exact rational certificates, including the square result. The author checked the statements of the main theorems. OpenAI models developed the arguments, manuscripts and two sets of verification programs. Lean checks selected steps. [Verification scope](paper/v4.0/VERIFY.md#english) · [CI](https://github.com/przemeqq/quantum-network/actions/workflows/review-v4.yml)

### The triangle results from v3.0

**Version 3.0 · Przemysław Lepiarz · December 2026** · [DOI 10.5281/zenodo.25371984](https://doi.org/10.5281/zenodo.25371984)

**How quickly can AI turn new mathematics into a result we can check?** This repository records that experiment. We reached v2.0 **24 hours and 14 minutes** after the first commit, including an overnight break. The author estimates **under eight hours of human work** for v1 and v2 combined. [Research timeline](#the-research-experiment) · [Why the name](#why-quantum-network)

The smallest Ptolemaic deficit of a finite simple graph whose edges partition into triangles and whose chromatic number exceeds three is

```math
c_*=\inf_G\Delta(G)=\frac{11}{20}.
```

A graph with four triangles attains the minimum. Every such graph with $t\ge7$ triangles has $\Delta(G)>11/20$. The new step tracks the cost of a path from a triangle with least deficit to a colour conflict. This covers the previously unresolved sizes 7 through 10 without restricting the range of cross-distances.

| Version 3.0 | Main result | English | Polski | Hexagon |
| --- | --- | --- | --- | --- |
| Uniform gap | Sharp constant $11/20$ | [PDF](paper/v3.0/uniform/uniform.pdf) · [TeX](paper/v3.0/uniform/uniform.tex) | [PDF](paper/v3.0/uniform/uniform-pl.pdf) · [TeX](paper/v3.0/uniform/uniform-pl.tex) | [2612.01641v3](https://hexagonmath.org/2612.01641v3) |
| Cubic line graphs, Parts I and II | Limit $3/2$, correction $-4/t$ at resistance two | [PDF](paper/v3.0/cubic/CubicThreshold.pdf) · [TeX](paper/v3.0/cubic/CubicThreshold.tex) | [PDF](paper/v3.0/cubic/CubicThreshold-pl.pdf) · [TeX](paper/v3.0/cubic/CubicThreshold-pl.tex) | [2612.02049v2](https://hexagonmath.org/2612.02049v2) |
| Fractional packing | $\Delta\ge 11\nu/20$, strict for $0 \lt 6\nu \lt t$ | [PDF](paper/v3.0/packing/packing.pdf) · [TeX](paper/v3.0/packing/packing.tex) | [PDF](paper/v3.0/packing/packing-pl.pdf) · [TeX](paper/v3.0/packing/packing-pl.tex) | [2612.03802v1](https://hexagonmath.org/2612.03802v1) |
| Uniform supplement | Four and five metric points, limits of earlier methods | [PDF](paper/v3.0/uniform/supplement.pdf) · [TeX](paper/v3.0/uniform/supplement.tex) | [PDF](paper/v3.0/uniform/supplement-pl.pdf) · [TeX](paper/v3.0/uniform/supplement-pl.tex) | — |

The English texts, including the supplement, are authoritative. Polish translations follow them. In the packing paper, $\nu$ refers to a fixed triangle decomposition. Theorem 1 gives the sharp finite bound. A ten-triangle example gives $\nu=2$ and $\nu=4/3$ for different decompositions of the same graph.

[How the quantum-network question led here](OMOWIENIE.md) · [Theorems and reproduction guide](paper/v3.0/README.md) · [Proof dependencies](FORMALIZATION.md)

### The research experiment

We gave an OpenAI model [new work on the geometry of the asymptotic spectrum of tensors](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) and asked it to look for applications to five open problems in physics, at least two of them in quantum physics. We wanted to measure how quickly it could find an application, check its reasoning and improve the result. A failed proof would also have told us something.

| Date and time (UTC, December 2026) | What changed |
| --- | --- |
| 12 Dec, 21:03:40 | [First commit](https://github.com/przemeqq/quantum-network/commit/9960c0b542ce72a45b830a5c9749763d65530420), about half an hour after the initial question. |
| 13 Dec, 08:46:49 | [v1.0](https://github.com/przemeqq/quantum-network/commit/70e8455fd1295a32c363d7a3528595ddbd90508e) traced colours around cycles and proved a uniform gap of $5/32$. |
| 13 Dec, 21:18:10 | [v2.0](https://github.com/przemeqq/quantum-network/commit/1e1d10b3d96d9ca880930785f76e32a44624fdf7) compared each triangle with a reference triangle. In 12 hours and 31 minutes the lower bound rose by 92%, to $3/10$. |
| 17 Dec, 20:47:19 | [First v3 draft in Git](https://github.com/przemeqq/quantum-network/commit/a7a7850829119a9df818eceb370bdbaeaef29bb6) on the limiting gap for cubic line graphs. |
| 17 Dec, 22:28:47 | [The path argument](https://github.com/przemeqq/quantum-network/commit/2118f5b04c9484a63789f2bcaf58e642565cdff8) closed the gap between the lower bound and the example at $11/20$. |
| 18 Dec, 06:52:09 | [The Lean proof](https://github.com/przemeqq/quantum-network/commit/78d320098adaf397d4e5814082e609983fea89e5) established the exact minimum and strictness for seven or more triangles. |
| 18 Dec, 08:12:54 | [v3.0](https://github.com/przemeqq/quantum-network/tree/v3.0) brought together the uniform gap, cubic line graphs and fractional triangle packing. |
| 27 Dec, 22:42:12 | [Two cycle manuscripts](https://github.com/przemeqq/quantum-network/commit/67c7cc09a7d6602a853be3ed76fcda9b98e843cb) extended the problem to lengths from four onwards and to odd-cycle packings with edge capacities. |
| 28 Dec, 08:09:17 | [The revision](https://github.com/przemeqq/quantum-network/commit/4c9509e34d559643b790d221129aa6abfe05f4f1) integrated the diameter proof into Paper II and added a second set of certificate checks and a Lean proof of triangle estimates. |
| 28 Dec, 08:44 | Hexagon received the two manuscripts as separate submissions. |
| 28 Dec, 08:54:36 | [Release v4.0](https://github.com/przemeqq/quantum-network/releases/tag/v4.0) brought together both papers in English and Polish, seven supplements and the verification files. |
| 28 Dec | Hexagon published [Paper I](https://hexagonmath.org/2612.10141v1) ([PDF](https://hexagonmath.org/pdf/2612.10141v1)) and [Paper II](https://hexagonmath.org/2612.10140v1) ([PDF](https://hexagonmath.org/pdf/2612.10140v1)) as preprints. |

Git records elapsed time. The author estimates about four hours of hands-on work for v1. The combined estimate for v1 and v2 excludes v3 and subsequent moderation. The author set the goal, requested formal verification, checked parts of the work and asked for stronger bounds.

### Why quantum-network

The [original question](paper/petersen.pdf) concerned **15 laboratories and 30 quantum links**. The laboratories share Greenberger–Horne–Zeilinger (GHZ) states. They want one independent Bell pair on each link. If they prepare many copies of this network, how many GHZ states do they need per copy?

Each of the 15 edges of the Petersen graph represents one laboratory. Two laboratories need a Bell pair if their edges meet. At each of the ten vertices, the three incident edges give three laboratories and a triangle of links. This is the line graph of Petersen. Modelling each link cost as a distance led us to ask how close all ten perimeters can get to their individual maxima at once. The geometric question led to the theorem above. **The exact quantum cost remains open.**

### What the constant measures

For a pseudometric $d$ on the vertices, require Ptolemy's inequality for every four vertices.

```math
d_{ij}d_{k\ell} \le d_{ik}d_{j\ell} + d_{i\ell}d_{jk}.
```

For every choice of nonnegative weights $w_i$, also require the mass bound

```math
4\sum_{i \lt j} w_i w_j d_{ij} \le \Bigl(\sum_i w_i\Bigr)^2.
```

Write $\kappa_{\rm P}(G)$ for the largest edge sum. Each triangle has perimeter at most $9/4$, so $\Delta(G)=9t/4-\kappa_{\rm P}(G)$. The geometric bound uses no tensor hypotheses. Under (H1), (H3), (H5) and (H6) of [Tomar v5, Proposition 8.4](https://hexagonmath.org/pdf/2612.00226v5#page=24), $\tau(G)\le\kappa_{\rm P}(G)$ gives the same lower bound for $9t/4-\tau(G)$. The example certifies sharpness for the geometric problem.

### How to check the triangle results

Run from the repository root with Python 3.10+ and the pinned Lean 4.24.0 toolchain. The first command needs only the Python standard library.

~~~sh
python -B paper/v3.0/check.py
python -B scripts/verify_sharp.py
~~~

The [v3 workflow](.github/workflows/review-v3.yml) runs both commands in separate jobs. [Run 50243632814](https://github.com/przemeqq/quantum-network/actions/runs/50243632814) checks the Lean proof at `78d3200`. The [Lean audit](verification/sharp-axioms.txt) records the exact statements and their dependencies. The [formalization guide](FORMALIZATION.md) separates kernel proofs, executable checks and the written arguments. Lean proves the minimum in two stages. The first exposes two finite premises. The final proof uses `native_decide` to verify both and thus relies on the Lean compiler and runtime. The supplement is optional for the main theorem. The exact unrestricted minima for each size from 7 to 10 and the Petersen optimum remain open.

An OpenAI model developed the arguments, generated the certificates, wrote the code and drafted the papers. A human checked and understood some parts. The two Python implementations have the same model author and separate verification code.

### Earlier versions and citation

Przemysław Lepiarz (2026). *Ptolemaic bounds for graphs with a triangle decomposition*. Version 3.0. Zenodo. [DOI 10.5281/zenodo.25371984](https://doi.org/10.5281/zenodo.25371984) · [GitHub v3.0](https://github.com/przemeqq/quantum-network/tree/v3.0)

[Version 2.0](https://doi.org/10.5281/zenodo.25166748) proved $3/10$ in general and $11/20$ in special cases. [Version 1.0](https://doi.org/10.5281/zenodo.25150237) proved $5/32$. The [archive](paper/README.md) preserves the original files and Hexagon identifiers. The [v2 verification record](verification/build.txt) applies to that edition.

## Polski

**[Wydanie 4.0](https://github.com/przemeqq/quantum-network/releases/tag/v4.0) · Przemysław Lepiarz · grudzień 2026**

[Preprinty i dodatki](paper/v4.0/README.md#polski) · [Instrukcja weryfikacji](paper/v4.0/VERIFY.md#polski) · [Przebieg eksperymentu](#eksperyment-badawczy) · [Skąd nazwa](#skąd-nazwa-quantum-network)

**Każdy z dwóch kwadratów może mieć obwód cztery. Czy oba mogą osiągnąć cztery jednocześnie?** Załóżmy, że kwadraty mają dwa wspólne wierzchołki i żadnej wspólnej krawędzi. W pierwszym kwadracie te wierzchołki są sąsiednie, a w drugim leżą naprzeciwko siebie. Największa suma obwodów w dopuszczalnej pseudometryce ptolemejskiej wynosi $25/4$. Strata to $7/4$. Dwa nowe preprinty pokazują, jak zależy ona od cykli i ich wag.

| Preprint · wersja 1 | Polski | Angielski | DOI w Zenodo | Hexagon |
|---|---|---|---|---|
| I. Ostre granice ptolemejskie dla ułamkowych pakowań niezgodnych cykli | [PDF](paper/v4.0/pl/cycles.pdf) · [TeX](paper/v4.0/pl/cycles.tex) | [PDF](paper/v4.0/en/cycles.pdf) · [TeX](paper/v4.0/en/cycles.tex) | [10.5281/zenodo.25710913](https://doi.org/10.5281/zenodo.25710913) | [2612.10141v1](https://hexagonmath.org/2612.10141v1) |
| II. Pakowania cykli nieparzystych bez ograniczenia długości | [PDF](paper/v4.0/pl/odd.pdf) · [TeX](paper/v4.0/pl/odd.tex) | [PDF](paper/v4.0/en/odd.pdf) · [TeX](paper/v4.0/en/odd.tex) | [10.5281/zenodo.25710918](https://doi.org/10.5281/zenodo.25710918) | [2612.10140v1](https://hexagonmath.org/2612.10140v1) |

**Zacznij od [pracy II](paper/v4.0/pl/odd.pdf).** Dla pakowania cykli nieparzystych o wadze $b>0$ w grafie o łącznej wadze krawędzi $W$ zachodzi

```math
\kappa_{\rm P}(G,w)\le W-b+\frac{b^2}{4(W-2b)}.
```

Wynik usuwa ograniczenie długości cykli z [twierdzenia 23 Wanga i współautorów](https://arxiv.org/html/2611.37796v1#Thmtheorem23). Dla $W>3b$ praca opisuje wszystkie przypadki równości i wszystkie optymalne pseudometryki przy równości. W §5 stosujemy tę granicę do cykli parzystych, które mogą mieć różne długości.

**[Praca I](paper/v4.0/pl/cycles.pdf#page=2)** podaje dokładne maksimum po grafach i listach cykli wspólnej długości $n\ge4$. Dla konkretnego grafu wzór daje granicę górną. Tu $T$ jest sumą wag cykli, a $\nu$ to wymagana waga pakowania niezgodnych podrodzin. Dla parzystych $n$ maksimum wynosi $nT-2\nu+\nu^2/(nT-4\nu)$. Dla długości nieparzystych wyróżnia się przypadek pięciokątów przy $2\nu\le T\lt3\nu$. Dwa zestawy ułatwiają lekturę dowodu dla [długości nieparzystych od siedmiu](paper/v4.0/pl/review-long.pdf) i [pięciokątów](paper/v4.0/pl/review-five.pdf).

Obie prace dotyczą relaksacji geometrycznej $\kappa_{\rm P}$. Dowody wymagają certyfikatów na liczbach wymiernych, także dla kwadratów. Autor sprawdził sformułowania głównych twierdzeń. Modele OpenAI opracowały dowody, teksty i dwa zestawy programów sprawdzających. Lean obejmuje wybrane kroki. [Zakres weryfikacji](paper/v4.0/VERIFY.md#polski) · [CI](https://github.com/przemeqq/quantum-network/actions/workflows/review-v4.yml)

### Wyniki dla trójkątów z v3.0

**Wersja 3.0 · Przemysław Lepiarz · grudzień 2026** · [DOI 10.5281/zenodo.25371984](https://doi.org/10.5281/zenodo.25371984)

**Jak szybko AI potrafi wykorzystać nową matematykę do uzyskania wyniku, który da się sprawdzić?** To repozytorium dokumentuje ten eksperyment. Od pierwszego commita do drugiego wydania minęły **24 godziny i 14 minut** z przerwą nocną. Autor szacuje swój wkład w te dwa wydania na **mniej niż osiem godzin pracy**. [Przebieg eksperymentu](#eksperyment-badawczy) · [Skąd nazwa](#skąd-nazwa-quantum-network)

Najmniejszy deficyt ptolemejski skończonego grafu prostego, którego krawędzie można podzielić na trójkąty i którego nie da się poprawnie pokolorować trzema kolorami, wynosi

```math
c_*=\inf_G\Delta(G)=\frac{11}{20}.
```

Minimum osiąga graf z czterema trójkątami. Dla każdego takiego grafu z $t\ge7$ trójkątami mamy $\Delta(G)>11/20$. W nowym dowodzie śledzimy koszt ścieżki od trójkąta o najmniejszym deficycie do konfliktu kolorów. To rozstrzyga przypadki od 7 do 10 trójkątów bez ograniczania rozstępu odległości poprzecznych.

| Wersja 3.0 | Główny wynik | English | Polski | Hexagon |
| --- | --- | --- | --- | --- |
| Granica ogólna | Optymalna stała $11/20$ | [PDF](paper/v3.0/uniform/uniform.pdf) · [TeX](paper/v3.0/uniform/uniform.tex) | [PDF](paper/v3.0/uniform/uniform-pl.pdf) · [TeX](paper/v3.0/uniform/uniform-pl.tex) | [2612.01641v3](https://hexagonmath.org/2612.01641v3) |
| Grafy krawędziowe grafów sześciennych, części I i II | Granica $3/2$, poprawka $-4/t$ dla oporu dwa | [PDF](paper/v3.0/cubic/CubicThreshold.pdf) · [TeX](paper/v3.0/cubic/CubicThreshold.tex) | [PDF](paper/v3.0/cubic/CubicThreshold-pl.pdf) · [TeX](paper/v3.0/cubic/CubicThreshold-pl.tex) | [2612.02049v2](https://hexagonmath.org/2612.02049v2) |
| Pakowanie ułamkowe | $\Delta\ge 11\nu/20$, a dla $0 \lt 6\nu \lt t$ zachodzi nierówność ścisła | [PDF](paper/v3.0/packing/packing.pdf) · [TeX](paper/v3.0/packing/packing.tex) | [PDF](paper/v3.0/packing/packing-pl.pdf) · [TeX](paper/v3.0/packing/packing-pl.tex) | [2612.03802v1](https://hexagonmath.org/2612.03802v1) |
| Suplement do pracy ogólnej | Cztery i pięć punktów, ograniczenia wcześniejszych metod | [PDF](paper/v3.0/uniform/supplement.pdf) · [TeX](paper/v3.0/uniform/supplement.tex) | [PDF](paper/v3.0/uniform/supplement-pl.pdf) · [TeX](paper/v3.0/uniform/supplement-pl.tex) | — |

W razie rozbieżności rozstrzyga angielski tekst prac i suplementu. W pracy o pakowaniu $\nu$ dotyczy ustalonego podziału na trójkąty. Twierdzenie 1 podaje optymalną granicę dla skończonych grafów. W przykładzie z dziesięcioma trójkątami dwa podziały tego samego grafu dają $\nu=2$ i $\nu=4/3$.

[Od sieci kwantowej do pytania o grafy](OMOWIENIE.md#polski) · [Twierdzenia i instrukcja sprawdzenia](paper/v3.0/README.md#polski) · [Zależności dowodu](FORMALIZATION.md#polski)

### Eksperyment badawczy

Daliśmy modelowi OpenAI [nową pracę o geometrii asymptotycznego spektrum tensorów](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf). Poprosiliśmy go o poszukanie zastosowań do pięciu otwartych problemów fizyki, w tym co najmniej dwóch z fizyki kwantowej. Chcieliśmy zmierzyć, jak szybko model znajdzie zastosowanie, sprawdzi rozumowanie i poprawi wynik. Nieudana próba dowodu też byłaby cenna.

| Data i czas (UTC, grudzień 2026) | Co się zmieniło |
| --- | --- |
| 12 grudnia, 21:03:40 | [Pierwszy commit](https://github.com/przemeqq/quantum-network/commit/9960c0b542ce72a45b830a5c9749763d65530420), około pół godziny po pierwszym pytaniu. |
| 13 grudnia, 08:46:49 | W [v1.0](https://github.com/przemeqq/quantum-network/commit/70e8455fd1295a32c363d7a3528595ddbd90508e) śledzenie kolorów na cyklach dało ogólną granicę $5/32$. |
| 13 grudnia, 21:18:10 | W [v2.0](https://github.com/przemeqq/quantum-network/commit/1e1d10b3d96d9ca880930785f76e32a44624fdf7) porównaliśmy każdy trójkąt z trójkątem odniesienia. W ciągu 12 godzin i 31 minut dolna granica wzrosła o 92%, do $3/10$. |
| 17 grudnia, 20:47:19 | [Pierwszy szkic v3 w Git](https://github.com/przemeqq/quantum-network/commit/a7a7850829119a9df818eceb370bdbaeaef29bb6) dotyczył granicy deficytu dla grafów krawędziowych grafów sześciennych. |
| 17 grudnia, 22:28:47 | [Dowód ze ścieżką](https://github.com/przemeqq/quantum-network/commit/2118f5b04c9484a63789f2bcaf58e642565cdff8) dał dolną granicę $11/20$, którą osiąga znany przykład. |
| 18 grudnia, 06:52:09 | [Dowód w Lean](https://github.com/przemeqq/quantum-network/commit/78d320098adaf397d4e5814082e609983fea89e5) potwierdził dokładne minimum i ścisłość nierówności od siedmiu trójkątów. |
| 18 grudnia, 08:12:54 | Wydanie [v3.0](https://github.com/przemeqq/quantum-network/tree/v3.0) objęło stałą ogólną, grafy krawędziowe grafów sześciennych i ułamkowe pakowanie przeszkód trójkątnych. |
| 27 grudnia, 22:42:12 | [Dwie prace o cyklach](https://github.com/przemeqq/quantum-network/commit/67c7cc09a7d6602a853be3ed76fcda9b98e843cb) rozszerzyły problem na długości od czterech i pakowania cykli nieparzystych przy pojemnościach krawędzi. |
| 28 grudnia, 08:09:17 | [Po recenzji](https://github.com/przemeqq/quantum-network/commit/4c9509e34d559643b790d221129aa6abfe05f4f1) włączyliśmy dowód dla ustalonej średnicy do pracy II. Dodaliśmy drugi zestaw programów sprawdzających certyfikaty i dowód oszacowań dla trójkąta w Lean. |
| 28 grudnia, 08:44 | Hexagon przyjął dwa osobne zgłoszenia. |
| 28 grudnia, 08:54:36 | [Wydanie v4.0](https://github.com/przemeqq/quantum-network/releases/tag/v4.0) objęło obie prace po angielsku i po polsku, siedem dodatków oraz pliki do weryfikacji. |
| 28 grudnia | Hexagon opublikował [pracę I](https://hexagonmath.org/2612.10141v1) ([PDF](https://hexagonmath.org/pdf/2612.10141v1)) i [pracę II](https://hexagonmath.org/2612.10140v1) ([PDF](https://hexagonmath.org/pdf/2612.10140v1)) jako preprinty. |

Daty w Git pokazują upływ czasu. Autor szacuje, że nad v1 pracował około czterech godzin. Łączny szacunek dla v1 i v2 pomija pracę nad v3 i późniejszą moderację. Autor wyznaczył cel, zlecił formalizację, sprawdził część pracy i poprosił o mocniejsze ograniczenia.

### Skąd nazwa quantum-network

[Pierwsze pytanie](paper/petersen.pdf) dotyczyło **15 laboratoriów i 30 połączeń kwantowych**. Laboratoria współdzielą stany Greenbergera–Horne’a–Zeilingera (GHZ). Chcą uzyskać po jednej niezależnej parze Bella na każde połączenie. Jeśli przygotują wiele kopii tej sieci, ilu stanów GHZ potrzebują na jedną kopię?

Każda z 15 krawędzi grafu Petersena oznacza jedno laboratorium. Dwa laboratoria potrzebują pary Bella, gdy ich krawędzie mają wspólny koniec. W każdym z dziesięciu wierzchołków spotykają się trzy krawędzie. Odpowiadają im trzy laboratoria połączone w trójkąt. Tak powstaje graf krawędziowy Petersena. Gdy koszt połączenia zapisaliśmy jako odległość, pojawiło się pytanie, jak blisko swoich maksimów mogą być jednocześnie obwody wszystkich dziesięciu trójkątów. Stąd wzięło się powyższe twierdzenie geometryczne. **Dokładny koszt kwantowy pozostaje otwarty.**

### Co mierzy stała

Na wierzchołkach grafu rozważamy pseudometryki $d$. Dla każdej czwórki wierzchołków wymagamy nierówności Ptolemeusza.

```math
d_{ij}d_{k\ell} \le d_{ik}d_{j\ell} + d_{i\ell}d_{jk}.
```

Dla dowolnych nieujemnych wag $w_i$ wymagamy też ograniczenia masy

```math
4\sum_{i \lt j} w_i w_j d_{ij} \le \Bigl(\sum_i w_i\Bigr)^2.
```

Niech $\kappa_{\rm P}(G)$ oznacza największą sumę długości krawędzi. Obwód każdego trójkąta wynosi co najwyżej $9/4$. Deficyt to $\Delta(G)=9t/4-\kappa_{\rm P}(G)$. Wynik geometryczny nie wymaga hipotez tensorowych. Przy założeniach (H1), (H3), (H5) i (H6) z [Propozycji 8.4 Tomara, v5](https://hexagonmath.org/pdf/2612.00226v5#page=24) mamy $\tau(G)\le\kappa_{\rm P}(G)$. Stąd ta sama dolna granica obowiązuje dla $9t/4-\tau(G)$. Przykład potwierdza optymalność stałej w zadaniu geometrycznym.

### Jak sprawdzić wyniki dla trójkątów

Uruchom polecenia z katalogu głównego repozytorium. Użyj Pythona 3.10 lub nowszego i wersji Lean 4.24.0 wskazanej w projekcie. Pierwsze polecenie wymaga tylko biblioteki standardowej Pythona.

~~~sh
python -B paper/v3.0/check.py
python -B scripts/verify_sharp.py
~~~

[Workflow v3](.github/workflows/review-v3.yml) uruchamia oba polecenia w osobnych zadaniach. [Przebieg 50243632814](https://github.com/przemeqq/quantum-network/actions/runs/50243632814) sprawdza dowód Lean z rewizji `78d3200`. [Raport Lean](verification/sharp-axioms.txt) podaje dokładne tezy i ich zależności. [Opis formalizacji](FORMALIZATION.md#polski) rozdziela dowody sprawdzone przez jądro Lean, testy wykonywane przez programy i argumenty z prac. Dowód minimum w Lean ma dwa etapy. Pierwszy wskazuje dwie jawne przesłanki skończone. Drugi sprawdza obie przez `native_decide`, co wymaga zaufania do kompilatora i środowiska wykonawczego Lean. Suplement można pominąć przy sprawdzaniu głównego twierdzenia. Dokładne minima dla każdego rozmiaru od 7 do 10 przy dowolnej liczbie punktów oraz optimum dla grafu Petersena pozostają otwarte.

Model OpenAI opracował argumenty, wygenerował certyfikaty, napisał kod i przygotował teksty prac. Człowiek sprawdził i zrozumiał część materiału. Obie implementacje w Pythonie pochodzą od tego samego modelu. Mają osobny kod weryfikujący.

### Historia i cytowanie

Przemysław Lepiarz (2026). *Ptolemaic bounds for graphs with a triangle decomposition*. Wersja 3.0. Zenodo. [DOI 10.5281/zenodo.25371984](https://doi.org/10.5281/zenodo.25371984) · [GitHub v3.0](https://github.com/przemeqq/quantum-network/tree/v3.0)

[Wersja 2.0](https://doi.org/10.5281/zenodo.25166748) dała $3/10$ w ogólności i $11/20$ w przypadkach szczególnych. [Wersja 1.0](https://doi.org/10.5281/zenodo.25150237) dała $5/32$. [Archiwum](paper/README.md#polski) zawiera oryginalne pliki i identyfikatory Hexagon. [Protokół weryfikacji v2](verification/build.txt) dotyczy tamtego wydania.

© 2026 Przemysław Lepiarz · [Apache 2.0](LICENSES/Apache-2.0.txt) — code and formal proofs / kod i dowody formalne · [CC BY 4.0](LICENSES/CC-BY-4.0.txt) — papers and documentation / prace i dokumentacja · [License / Licencja](LICENSE)
