# The sharp Ptolemaic gap for triangle decompositions

[English (canonical)](#english) · [Polski (tłumaczenie)](#polski) · [Papers and earlier editions](paper/README.md) · [Verification](FORMALIZATION.md)

## English

**[Cycle papers for review · proposed release 4.0](paper/v4.0/README.md#english)**
Start with [Paper II on odd-cycle packings and the even-cycle application](paper/v4.0/en/odd.pdf). [Paper I](paper/v4.0/en/cycles.pdf) has separate review selections for [odd lengths from seven](paper/v4.0/en/review-long.pdf) and [pentagons](paper/v4.0/en/review-five.pdf).
The [verification guide](paper/v4.0/VERIFY.md#english) separates finite checks, Lean proofs and written arguments. The published triangle papers below retain their version numbers.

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

### How to check the results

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

**[Prace o cyklach do recenzji · proponowane wydanie 4.0](paper/v4.0/README.md#polski)**
Zacznij od [pracy II o pakowaniach cykli nieparzystych i zastosowaniu do cykli parzystych](paper/v4.0/pl/odd.pdf). Do [pracy I](paper/v4.0/pl/cycles.pdf) są dwa zestawy do recenzji dla [długości nieparzystych od siedmiu](paper/v4.0/pl/review-long.pdf) i [pięciokątów](paper/v4.0/pl/review-five.pdf).
[Instrukcja weryfikacji](paper/v4.0/VERIFY.md#polski) rozdziela sprawdzenia skończone, dowody w Lean i argumenty pisemne. Wydane prace o trójkątach zachowują swoje numery wersji.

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

### Jak sprawdzić wyniki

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
