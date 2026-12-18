[English (canonical)](#english) · [Polski (tłumaczenie)](#polski)

## English

### Version 3.0

Przemysław Lepiarz · 18 December 2026 · [DOI 10.5281/zenodo.25371984](https://doi.org/10.5281/zenodo.25371984)

**The sharp uniform constant is $c_{\ast} = \inf \Delta = 11/20$.** A graph with a triangle decomposition and no proper three-colouring has deficit $\Delta\ge11/20$. A four-triangle example attains equality. For $t\ge7$, the inequality is strict.

Here $t$ is the number of triangles in the decomposition. For the line graph of a cubic graph $X$, it is the number of vertices of $X$. The deficit $\Delta$ is $9t/4$ minus the maximum sum of edge lengths in an admissible Ptolemaic pseudometric. The resistance $r$ is the minimum number of edges to delete from $X$ to make it three-edge-colourable.

### Three preprints

The English preprints and supplement are authoritative. The Polish files are translations.

| Preprint | English | Polish | Hexagon |
| --- | --- | --- | --- |
| Sharp uniform bound | [PDF](uniform/uniform.pdf) · [TeX](uniform/uniform.tex) | [PDF](uniform/uniform-pl.pdf) · [TeX](uniform/uniform-pl.tex) | [2612.01641v3](https://hexagonmath.org/2612.01641v3) |
| The $3/2$ limit and the $-4/t$ correction | [PDF](cubic/CubicThreshold.pdf) · [TeX](cubic/CubicThreshold.tex) | [PDF](cubic/CubicThreshold-pl.pdf) · [TeX](cubic/CubicThreshold-pl.tex) | [2612.02049v2](https://hexagonmath.org/2612.02049v2) |
| Fractional packing of obstructions | [PDF](packing/packing.pdf) · [TeX](packing/packing.tex) | [PDF](packing/packing-pl.pdf) · [TeX](packing/packing-pl.tex) | [2612.03802v1](https://hexagonmath.org/2612.03802v1) |

1. **Uniform.** For $t\ge7$ the pointwise total deficit satisfies $B>11/20+\max\lbrace \lceil t/2\rceil-4,t-11\rbrace s$, where $s$ is the smallest triangle deficit.
2. **Cubic.** Part I gives the asymptotic threshold $3/2$ for line graphs of class-two cubic graphs. For $r\ge3$ the bound is at least $13/8-O(1/t)$. [Part II](cubic/first-order.tex) gives the first correction $-4/t$ for $r=2$. In near-optimal arrays the minimum star deficit is asymptotic to $4/t^2$. Outside the eight largest deficits, the sum of deviations from $4/t^2$ is $o(1/t)$. For growing $r=o(t)$ the lower bound is $5r/12-O(r^2/t)$. The asymptotic lower bound is nonpositive at the Petersen order $t=10$. The proof of the first correction tracks the sampling probability and the total error over the two cycles. See the [verification guide](cubic/README.md).
3. **Fractional packing.** Weight minimal non-three-colourable subfamilies so that the total weight through each triangle is at most one. For maximum total weight $\nu$, the deficit satisfies $\Delta\ge 11\nu/20$, strictly if $0 \lt 6\nu \lt t$. For integers $1\le m=o(t)$ the minimum among connected graphs with packing weight at least $m$ is $3m/4-(1+o(1))m^2/t$. At $m=1$ this recovers Grenfell’s result. The paper also treats growing $m$ and gives stability conditions. Theorem 1 is the finite bound. The example after it gives $\nu=2$ and $\nu=4/3$ on the same graph, so one can optimise the bound over decompositions. The stability constant comes from compactness and has no numerical value in this proof. See the [example checks](packing/check_examples.py).

### What the uniform proof uses

The finite base for $t\le6$ comes from [Uniform v2, Sections 4 and 5](../v2.0/uniform.pdf). The [v2 certificate script](../../scripts/certificates.py) rechecks the finite computations. For larger minimal families the written proof uses a shortest path from a reference triangle $R$ to a colour conflict. Its cost is controlled by $G_R(z)=\max\lbrace s,d(z,R)/2-s-1/10000\rbrace$, where $d(z,R)$ is the distance to the nearest vertex of $R$. The [path-cost verifier](uniform/verify_transport.py) and [endpoint verifier](uniform/verify_conflict.py) check the corresponding local certificates. The written proof also uses Appendix A’s $t-11$ bound with [potential11.json.gz](uniform/potential11.json.gz) and evaluates the pointwise result at a minimizer. [verify_uniform.py](uniform/verify_uniform.py) checks this certificate.

The uniform supplement collects [results on four sites](uniform/four-sites.tex) and [five sites](uniform/five-sites.tex), [examples that limit the earlier conflict-only approach](uniform/ranges.tex) for 7, 8 and 9 triples, and other potentials. The [range checker](uniform/verify_ranges.py) verifies those examples and the reported bounds. [English supplement](uniform/supplement.tex) · [Polish supplement](uniform/supplement-pl.tex)

### Fixed-size results for seven to ten triangles

| Triangles | 7 | 8 | 9 | 10 |
| --- | ---: | ---: | ---: | ---: |
| Minimal classes | 10 | 44 | 175 | 1073 |
| Strict lower bound for $\Delta$ | 11/20 | 11/20 | 11/20 | 11/20 |
| Upper bound attained on three metric points | 5/8 | 23/36 | 13/20 | 29/44 |

The [upper-bound checker](small/verify_upper.py) finds a construction for every one of the [1302 representatives](small/README.md). Two implementations by the same model gave the same sets of classes for sizes 4–10. See the [catalogue cross-check](independent/README.md). The last row gives the exact minima with at most five metric points after identifying points at zero distance. The five-point proof uses a connected intersection graph and [44 checked identities](uniform/verify_five.py). The unrestricted minima at these sizes and the exact Petersen optimum remain open.

### Reproduce the checks

From the repository root, run the following commands with assertions enabled. The first uses the Python 3.10+ standard library. The second also requires the pinned Lean and Mathlib toolchain.

~~~sh
python -B paper/v3.0/check.py
python -B scripts/verify_sharp.py
~~~

The Python suite checks finite certificates, enumerated cases and examples with exact arithmetic. The uniform certificates are pinned at [2118f5b04c9484a63789f2bcaf58e642565cdff8](https://github.com/przemeqq/quantum-network/tree/2118f5b04c9484a63789f2bcaf58e642565cdff8/paper/v3.0/uniform). [The second uniform verifier](uniform/crosscheck_sharp.py) reconstructs the polynomials and evaluates the principal minors in reverse order. The same OpenAI model produced both implementations. They share certificate inputs and use separate code for the path cost, the nine endpoint inequalities and the $t-11$ bound. The papers give the mathematical reductions, the limiting arguments and the conclusions. See [Lean formalization](../../FORMALIZATION.md) for what Lean proves and the assumptions it uses.

The [v3 workflow](../../.github/workflows/review-v3.yml) runs the finite checks and the Lean proof in separate jobs. The latter audits 46 declarations, then checks the two finite inputs by `native_decide` and audits six final theorems. [Axiom reports](../../verification/sharp-axioms.txt)

The TeX sources for this version were compiled with `tectonic -X compile` and the file name.

### Related work and history

[Grenfell v1](https://hexagonmath.org/pdf/2612.03155v1) proved the strict lower bound $7/20$ for $t\ge7$ and reduced the search for the uniform minimum to $t\le654$. His class-two cubic lower bound tends to 1. The asymptotic formula $3/4-1/t+o(1/t)$ applies to the wider class. Part II of the cubic paper derives the coordinates and the first-order formula. The [matching supplement](matching/README.md) gives separately constructed certificates for both inequalities in Grenfell’s (9). The proof of the coefficient 4 proceeds without (9).

The starting point was [OpenAI’s geometry of the asymptotic spectrum of tensors](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf). The geometric proofs are unconditional. Transferring the bounds to a tensor exponent requires the additional hypotheses in Part I, Section 5, following [Tomar v5](https://hexagonmath.org/2612.00226v5).

The [original PDF, overview and ZIP](https://github.com/przemeqq/quantum-network/tree/a7a7850829119a9df818eceb370bdbaeaef29bb6/paper/iteration-3) are preserved in the first v3 commit. The [Polish drafts](https://github.com/przemeqq/quantum-network/tree/7c99725191ada51629f355677efc4e934cb67244/paper/iteration-4) predate the merger of Parts I and II and the path proof of the sharp constant.

## Polski

### Wersja 3.0

Przemysław Lepiarz · 18 grudnia 2026 · [DOI 10.5281/zenodo.25371984](https://doi.org/10.5281/zenodo.25371984)

**Ostra stała ogólna wynosi $c_{\ast} = \inf \Delta = 11/20$.** Graf z podziałem krawędzi na trójkąty, którego nie da się poprawnie pokolorować trzema kolorami, ma deficyt $\Delta\ge11/20$. Przykład z czterema trójkątami osiąga równość. Dla $t\ge7$ nierówność jest ścisła.

Liczba $t$ oznacza liczbę trójkątów w podziale. Dla grafu krawędziowego grafu sześciennego $X$ jest to liczba wierzchołków $X$. Deficyt $\Delta$ to $9t/4$ pomniejszone o największą sumę długości krawędzi w dopuszczalnej pseudometryce ptolemejskiej. Opór $r$ to najmniejsza liczba krawędzi, które trzeba usunąć z $X$, aby można było poprawnie pokolorować pozostałe krawędzie trzema kolorami.

### Trzy preprinty

W razie rozbieżności rozstrzyga tekst angielski prac i suplementu. Polskie pliki są przekładami.

| Preprint | Angielski | Polski | Hexagon |
| --- | --- | --- | --- |
| Ostra granica ogólna | [PDF](uniform/uniform.pdf) · [TeX](uniform/uniform.tex) | [PDF](uniform/uniform-pl.pdf) · [TeX](uniform/uniform-pl.tex) | [2612.01641v3](https://hexagonmath.org/2612.01641v3) |
| Granica $3/2$ i poprawka $-4/t$ | [PDF](cubic/CubicThreshold.pdf) · [TeX](cubic/CubicThreshold.tex) | [PDF](cubic/CubicThreshold-pl.pdf) · [TeX](cubic/CubicThreshold-pl.tex) | [2612.02049v2](https://hexagonmath.org/2612.02049v2) |
| Ułamkowe pakowanie przeszkód | [PDF](packing/packing.pdf) · [TeX](packing/packing.tex) | [PDF](packing/packing-pl.pdf) · [TeX](packing/packing-pl.tex) | [2612.03802v1](https://hexagonmath.org/2612.03802v1) |

1. **Granica ogólna.** Dla $t\ge7$ suma deficytów każdej dopuszczalnej pseudometryki spełnia $B>11/20+\max\lbrace \lceil t/2\rceil-4,t-11\rbrace s$, gdzie $s$ jest najmniejszym deficytem trójkąta.
2. **Grafy sześcienne.** Część I wyznacza granicę asymptotyczną $3/2$ dla grafów krawędziowych grafów sześciennych klasy II. Przy $r\ge3$ dolna granica wynosi co najmniej $13/8-O(1/t)$. [Część II](cubic/first-order.tex) daje poprawkę pierwszego rzędu $-4/t$ przy $r=2$. W prawie optymalnych tablicach najmniejszy deficyt gwiazdy jest asymptotycznie równy $4/t^2$. Poza ośmioma największymi deficytami suma odchyleń od $4/t^2$ jest rzędu $o(1/t)$. Dla rosnącego $r=o(t)$ dolna granica wynosi $5r/12-O(r^2/t)$. Dla grafu Petersena przy $t=10$ dolne oszacowanie asymptotyczne jest niedodatnie. Dowód poprawki kontroluje prawdopodobieństwo losowania i sumę błędów na obu cyklach. Zobacz [opis weryfikacji](cubic/README.md#polski).
3. **Pakowanie ułamkowe.** Ważymy minimalne niekolorowalne podrodziny tak, aby łączna waga przez każdy trójkąt wynosiła co najwyżej jeden. Dla maksymalnej wagi $\nu$ zachodzi $\Delta\ge11\nu/20$, ze ścisłą nierównością dla $0 \lt 6\nu \lt t$. Dla całkowitego $1\le m=o(t)$ minimum wśród grafów spójnych z pakowaniem wagi co najmniej $m$ wynosi $3m/4-(1+o(1))m^2/t$. Dla $m=1$ odzyskujemy wynik Grenfella. Praca obejmuje rosnące $m$ i daje warunki stabilności. Twierdzenie 1 podaje granicę dla grafów skończonych. Przykład po nim daje $\nu=2$ i $\nu=4/3$ dla tego samego grafu, więc granicę można optymalizować po rozkładach. Stałą stabilności uzyskujemy ze zwartości. Dowód nie podaje jej wartości liczbowej. Zobacz [testy przykładów](packing/check_examples.py).

### Z czego korzysta dowód granicy ogólnej

Skończona baza dla $t\le6$ pochodzi z [Uniform v2, sekcji 4 i 5](../v2.0/uniform.pdf). [Skrypt certyfikatów v2](../../scripts/certificates.py) ponownie sprawdza rachunek skończony. Dla większych rodzin minimalnych dowód używa najkrótszej ścieżki od trójkąta odniesienia $R$ do konfliktu kolorów. Jej koszt kontroluje $G_R(z)=\max\lbrace s,d(z,R)/2-s-1/10000\rbrace$, gdzie $d(z,R)$ jest odległością od najbliższego wierzchołka $R$. [Weryfikator kosztu ścieżki](uniform/verify_transport.py) i [weryfikator końca ścieżki](uniform/verify_conflict.py) sprawdzają odpowiednie certyfikaty lokalne. Dowód używa także oszacowania z czynnikiem $t-11$ z dodatku A i certyfikatu [potential11.json.gz](uniform/potential11.json.gz). Certyfikat sprawdza [verify_uniform.py](uniform/verify_uniform.py). Na końcu stosuje oszacowanie punktowe do pseudometryki, która osiąga minimum.

Suplement zbiera wyniki dla obrazów na [czterech](uniform/four-sites.tex) i [pięciu punktach](uniform/five-sites.tex), [przykłady ograniczające poprzednią metodę opartą na samym konflikcie](uniform/ranges.tex) dla 7, 8 i 9 trójek oraz pozostałe potencjały. [Weryfikator rozstępów](uniform/verify_ranges.py) sprawdza te przykłady i podane granice. [Suplement po angielsku](uniform/supplement.tex) · [Suplement po polsku](uniform/supplement-pl.tex)

### Wyniki dla podziałów na siedem do dziesięciu trójkątów

| Trójkąty | 7 | 8 | 9 | 10 |
| --- | ---: | ---: | ---: | ---: |
| Klasy minimalne | 10 | 44 | 175 | 1073 |
| Ścisła dolna granica dla $\Delta$ | 11/20 | 11/20 | 11/20 | 11/20 |
| Górna granica osiągnięta na trzech punktach | 5/8 | 23/36 | 13/20 | 29/44 |

[Weryfikator górnej granicy](small/verify_upper.py) znajduje konstrukcję dla każdego z [1302 reprezentantów](small/README.md). Dwie implementacje tego samego modelu dały te same zbiory klas dla rozmiarów od 4 do 10. Zobacz [porównanie katalogów](independent/README.md). Ostatni wiersz podaje dokładne minima przy najwyżej pięciu punktach po utożsamieniu punktów w odległości zero. Dowód dla pięciu punktów używa spójnego grafu przecięć i [44 sprawdzonych tożsamości](uniform/verify_five.py). Minima dla dowolnej liczby punktów przy tych rozmiarach oraz dokładne optimum dla grafu Petersena pozostają otwarte.

### Odtworzenie kontroli

W katalogu głównym repozytorium uruchom poniższe polecenia z włączonymi asercjami. Do pierwszego wystarczy biblioteka standardowa Pythona 3.10 lub nowszego. Drugie wymaga też wskazanych w projekcie wersji Lean i Mathlib.

~~~sh
python -B paper/v3.0/check.py
python -B scripts/verify_sharp.py
~~~

Testy w Pythonie sprawdzają certyfikaty skończone, enumeracje i przykłady w arytmetyce dokładnej. Stała rewizja certyfikatów granicy ogólnej to [2118f5b04c9484a63789f2bcaf58e642565cdff8](https://github.com/przemeqq/quantum-network/tree/2118f5b04c9484a63789f2bcaf58e642565cdff8/paper/v3.0/uniform). [Drugi weryfikator granicy ogólnej](uniform/crosscheck_sharp.py) odtwarza wielomiany i oblicza minory główne w odwrotnej kolejności. Obie implementacje przygotował ten sam model OpenAI. Używają tych samych certyfikatów i osobnego kodu dla kosztu ścieżki, dziewięciu nierówności dla jej końca i oszacowania z czynnikiem $t-11$. Preprinty podają redukcje matematyczne, przejścia graniczne i wnioski. [Opis formalizacji w Lean](../../FORMALIZATION.md) podaje zakres twierdzeń w Lean oraz ich założenia.

[Workflow v3](../../.github/workflows/review-v3.yml) uruchamia testy skończone i dowód w Lean w osobnych zadaniach. Drugie zadanie sprawdza zależności 46 deklaracji, wykazuje dwie przesłanki przez `native_decide` i sprawdza zależności sześciu końcowych twierdzeń. [Raporty o aksjomatach](../../verification/sharp-axioms.txt)

Pliki TeX w tej wersji kompilowano poleceniem `tectonic -X compile` z nazwą pliku.

### Powiązane wyniki i historia

[Grenfell v1](https://hexagonmath.org/pdf/2612.03155v1) podał ścisłą dolną granicę $7/20$ dla $t\ge7$ i ograniczył poszukiwanie minimum ogólnego do $t\le654$. Jego dolna granica dla grafów sześciennych klasy II dąży do 1. Wzór asymptotyczny $3/4-1/t+o(1/t)$ dotyczy szerszej klasy. Część II pracy o grafach sześciennych wyprowadza współrzędne i wzór pierwszego rzędu. [Suplement o dopasowaniach](matching/README.md) daje osobno skonstruowane certyfikaty obu nierówności ze wzoru (9) Grenfella. Dowód współczynnika 4 przebiega bez wzoru (9).

Punktem wyjścia była [geometria asymptotycznego spektrum tensorów OpenAI](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf). Dowody geometryczne są bezwarunkowe. Przeniesienie granic na wykładnik tensora wymaga dodatkowych założeń opisanych w sekcji 5 części I za [Tomarem v5](https://hexagonmath.org/2612.00226v5).

[Oryginalny PDF, omówienie i ZIP](https://github.com/przemeqq/quantum-network/tree/a7a7850829119a9df818eceb370bdbaeaef29bb6/paper/iteration-3) zachowano w pierwszym commicie v3. [Polskie szkice](https://github.com/przemeqq/quantum-network/tree/7c99725191ada51629f355677efc4e934cb67244/paper/iteration-4) poprzedzają scalenie części I i II oraz dowód optymalnej stałej za pomocą ścieżki.
