# Cycle packings · Pakowania cykli

[English](#english) · [Polski](#polski) · [Verification / Weryfikacja](VERIFY.md) · [Published papers / Prace wydane](../README.md)

## English

**Review draft for a proposed repository release 4.0 · Przemysław Lepiarz · December 2026**

Start with [Theorem 1 of the cycle paper](en/cycles.pdf#page=2). Its three lines give the sharp maximum for even cycles, for densely packed pentagons and for the remaining odd cases. The [companion paper](en/odd.pdf) concerns a different packing problem with capacities on edges. The English texts are authoritative.

| New manuscript | English | Polish |
|---|---|---|
| I. Sharp Ptolemaic bounds for fractional packings of incompatible cycles | [PDF](en/cycles.pdf) · [TeX](en/cycles.tex) | [PDF](pl/cycles.pdf) · [TeX](pl/cycles.tex) |
| II. Odd-cycle packings without a length restriction | [PDF](en/odd.pdf) · [TeX](en/odd.tex) | [PDF](pl/odd.pdf) · [TeX](pl/odd.tex) |

### Relationship to the earlier preprints

The proposed release number applies to the repository. The two manuscripts are first drafts with no assigned preprint identifiers. They leave the previous editions intact. In [release 3.0](../v3.0/README.md), *Uniform* is [v3](https://hexagonmath.org/2612.01641v3), *Cubic* is [v2](https://hexagonmath.org/2612.02049v2) and *Fractional packing* is [v1](https://hexagonmath.org/2612.03802v1).

- [Uniform v3](../v3.0/uniform/uniform.pdf) establishes a sharp gap of $11/20$ for triangle decompositions without a proper three-colouring. [Fractional packing v1](../v3.0/packing/packing.pdf) proves the $11\nu/20$ bound for packed triangle obstructions. [Tomar v10, §8.6](https://aixiv.online/pdf/2612.01066v10#page=52) discusses these results.
- Paper I studies lengths $n\ge4$. For even cycles compatibility means bipartiteness. For odd cycles each cycle must have exactly one vertex labelled S and an alternating A, B path after its removal. These are simultaneous requirements on shared vertices.
- Paper II removes the maximum cycle length assumption from [Wang, Cao, Li and Gao, Theorem 23](https://arxiv.org/html/2611.37796v1#Thmtheorem23) in the Ptolemaic model. For positive packing weight $b$ it proves $\kappa_{\rm P}\le W-b+b^2/[4(W-2b)]$. For $W>3b$ it characterises equality and all maximising pseudometrics in the equality case.

### What the formula measures

The one-cycle excess over the maximum cut is known. Paper I measures loss relative to the sum of the separate cycle optima in a common pseudometric. It maximises over graphs and lists for fixed $n,T,\nu$. A particular graph may have a smaller optimum. The statements concern $\kappa_{\rm P}$. Section 7 of [Supplement A](en/decompositions.pdf) discusses the separate assumptions needed to transfer bounds to asymptotic tensor rank.

| Quantity | Paper I | Paper II |
|---|---|---|
| Packing units | Incompatible subfamilies of cycles | Individual odd cycles |
| Capacities | Cycle weights $c_C$ of sum $T$ | Edge weights $w_e$ of sum $W$ |
| Packing weight | $\nu$, with $2\nu\le T$ | $b$, with $3b\le W$ |
| Repeated edges | Allowed across subfamilies. Cycles within one packed subfamily must be edge-disjoint. | Allowed subject to the capacity of each edge. |

All real parameters in Theorem 1 of Paper I admit connected extremisers with real weights. For integral $T,\nu$ there are unit-weight extremisers. For a fixed unit-weight decomposition and a non-integral packing weight, the formula is an upper bound.

### Suggested review order

1. Check Paper I, Sections 1–2 and 4. For two incompatible squares the maximum is $25/4$, giving a loss of $7/4$. The figure shows the two graph cycles and their three metric sites.
2. Check Paper II, Theorem 1 and its sharpness examples. The case $W/b\ge4$ uses Supplement E, Section 7. That estimate precedes the application to even decompositions. The proof of the latter does not enter the former.
3. For the odd cases in Paper I, read Supplement D, Sections 4, 5, 7 and 8. For $n=5$ and $2\nu\le T\le3\nu$, use Supplement F. At $T=5,\nu=2$ the linear estimate gives $20+1/10$ and the sharp value is $20+1/18$.
4. Check the equality argument in Supplement F, Section 5. Paper I, Section 5 leaves two questions open, on rigidity for the remaining odd lengths and on packing subfamilies of different odd lengths. Neither question is used in the proofs.

### Proof supplements

| Supplement | Scope | English | Polish |
|---|---|---|---|
| A | One incompatible decomposition and the tensor-rank assumptions | [PDF](en/decompositions.pdf) · [TeX](en/decompositions.tex) | [PDF](pl/decompositions.pdf) · [TeX](pl/decompositions.tex) |
| B | Upper bound for odd lengths at least seven | [PDF](en/long-cycles.pdf) · [TeX](en/long-cycles.tex) | [PDF](pl/long-cycles.pdf) · [TeX](pl/long-cycles.tex) |
| C | One pentagon obstruction | [PDF](en/pentagons.pdf) · [TeX](en/pentagons.tex) | [PDF](pl/pentagons.pdf) · [TeX](pl/pentagons.tex) |
| D | Fractional packing and the extension to real weights | [PDF](en/packing.pdf) · [TeX](en/packing.tex) | [PDF](pl/packing.pdf) · [TeX](pl/packing.tex) |
| E | Even decompositions and the edge-capacity bound for $W/b\ge4$ | [PDF](en/even.pdf) · [TeX](en/even.tex) | [PDF](pl/even.pdf) · [TeX](pl/even.tex) |
| F | Sharp pentagon bound and equality between pairs and triples | [PDF](en/pairs.pdf) · [TeX](en/pairs.tex) | [PDF](pl/pairs.pdf) · [TeX](pl/pairs.tex) |
| G | Odd polygons and the two-row inequality | [PDF](en/polygons.pdf) · [TeX](en/polygons.tex) | [PDF](pl/polygons.pdf) · [TeX](pl/polygons.tex) |

[Verification guide](VERIFY.md#english) · [Proof inputs](inputs.sha256) · [Run the checks](check.py)

OpenAI models developed the arguments, code and drafts. The results await independent review. This package contains 188 pages in English and 190 in Polish. The two versions use the same section and equation numbers.

## Polski

**Tekst do recenzji przed proponowanym wydaniem repozytorium 4.0 · Przemysław Lepiarz · grudzień 2026**

Zacznij od [twierdzenia 1 w pracy o cyklach](pl/cycles.pdf#page=2). Trzy wiersze wzoru podają ostre maksimum dla cykli parzystych, dla pięciokątów przy dużej wadze pakowania i dla pozostałych przypadków nieparzystych. [Druga praca](pl/odd.pdf) dotyczy pakowania z pojemnościami na krawędziach. W razie rozbieżności rozstrzyga tekst angielski.

| Nowa praca | Polski | Angielski |
|---|---|---|
| I. Ostre granice ptolemejskie dla ułamkowych pakowań niezgodnych cykli | [PDF](pl/cycles.pdf) · [TeX](pl/cycles.tex) | [PDF](en/cycles.pdf) · [TeX](en/cycles.tex) |
| II. Pakowania cykli nieparzystych bez ograniczenia długości | [PDF](pl/odd.pdf) · [TeX](pl/odd.tex) | [PDF](en/odd.pdf) · [TeX](en/odd.tex) |

### Związek z wcześniejszymi pracami

Proponowany numer 4.0 dotyczy repozytorium. Obie prace są w pierwszej wersji do recenzji. Nie mają jeszcze identyfikatorów preprintów. Wcześniejsze wydania zachowują swoje wersje. W [wydaniu 3.0](../v3.0/README.md#polski) ukazały się *Uniform* [v3](https://hexagonmath.org/2612.01641v3), *Cubic* [v2](https://hexagonmath.org/2612.02049v2) i *Fractional packing* [v1](https://hexagonmath.org/2612.03802v1).

- [Uniform v3](../v3.0/uniform/uniform-pl.pdf) daje ostrą lukę $11/20$ dla rozkładów na trójkąty bez poprawnego kolorowania trzema barwami. [Fractional packing v1](../v3.0/packing/packing-pl.pdf) daje granicę $11\nu/20$ dla pakowań przeszkód trójkątnych. Wyniki te omawia [Tomar v10, §8.6](https://aixiv.online/pdf/2612.01066v10#page=52).
- Praca I dotyczy długości $n\ge4$. Dla cykli parzystych zgodność oznacza dwudzielność. Na każdym cyklu nieparzystym dokładnie jeden wierzchołek ma oznaczenie S, a pozostała ścieżka ma na przemian oznaczenia A, B. Wspólny wierzchołek dostaje jedno oznaczenie we wszystkich cyklach.
- Praca II usuwa założenie o największej długości cyklu z [twierdzenia 23 Wang, Cao, Li i Gao](https://arxiv.org/html/2611.37796v1#Thmtheorem23) w modelu ptolemejskim. Dla wagi pakowania $b>0$ dowodzi $\kappa_{\rm P}\le W-b+b^2/[4(W-2b)]$. Przy $W>3b$ opisuje przypadki równości i wszystkie optymalne pseudometryki przy równości.

### Co mierzy wzór

Nadwyżka dla jednego cyklu względem maksymalnego cięcia jest znana. Praca I mierzy stratę względem sumy osobnych maksimów cykli, gdy wszystkie cykle muszą korzystać z jednej pseudometryki. Maksymalizujemy po grafach i listach przy ustalonych $n,T,\nu$. Wartość dla konkretnego grafu może być mniejsza. Wyniki dotyczą $\kappa_{\rm P}$. Sekcja 7 [dodatku A](pl/decompositions.pdf) omawia dodatkowe założenia potrzebne do przeniesienia granic na asymptotyczną rangę tensorów.

| Wielkość | Praca I | Praca II |
|---|---|---|
| Jednostki pakowania | Niezgodne podrodziny cykli | Pojedyncze cykle nieparzyste |
| Pojemności | Wagi cykli $c_C$ o sumie $T$ | Wagi krawędzi $w_e$ o sumie $W$ |
| Waga pakowania | $\nu$, przy $2\nu\le T$ | $b$, przy $3b\le W$ |
| Wspólne krawędzie | Dozwolone między podrodzinami. Wewnątrz danej pakowanej podrodziny cykle muszą być rozłączne krawędziowo. | Dozwolone w granicach pojemności każdej krawędzi. |

Przy wszystkich rzeczywistych parametrach z twierdzenia 1 pracy I istnieją spójne przykłady osiągające granicę z wagami rzeczywistymi. Przy całkowitych $T,\nu$ istnieją przykłady z wagami jednostkowymi. Dla ustalonego rozkładu jednostkowego i niecałkowitej wagi pakowania wzór daje granicę górną.

### Sugerowana kolejność recenzji

1. Sprawdź sekcje 1–2 i 4 pracy I. Dwa niezgodne kwadraty mają maksimum $25/4$ i stratę $7/4$. Rysunek pokazuje dwa cykle w grafie i ich trzy pozycje w pseudometryce.
2. Sprawdź twierdzenie 1 i przykłady ostre w pracy II. Dla $W/b\ge4$ dowód korzysta z sekcji 7 dodatku E. To oszacowanie poprzedza zastosowanie do rozkładów na cykle parzyste i jest od niego niezależne.
3. Dla nieparzystych długości w pracy I przeczytaj sekcje 4, 5, 7 i 8 dodatku D. Dla $n=5$ i $2\nu\le T\le3\nu$ przejdź do dodatku F. Przy $T=5,\nu=2$ granica liniowa wynosi $20+1/10$, a dokładna wartość to $20+1/18$.
4. Sprawdź przypadki równości w sekcji 5 dodatku F. Sekcja 5 pracy I pozostawia dwa pytania otwarte. Dotyczą one przypadków równości dla pozostałych długości nieparzystych i pakowania podrodzin o różnych długościach nieparzystych. Dowody nie zależą od odpowiedzi na te pytania.

### Dodatki dowodowe

| Dodatek | Zakres | Polski | Angielski |
|---|---|---|---|
| A | Jeden niezgodny rozkład i założenia dotyczące rangi tensorów | [PDF](pl/decompositions.pdf) · [TeX](pl/decompositions.tex) | [PDF](en/decompositions.pdf) · [TeX](en/decompositions.tex) |
| B | Granica górna dla długości nieparzystych od siedmiu | [PDF](pl/long-cycles.pdf) · [TeX](pl/long-cycles.tex) | [PDF](en/long-cycles.pdf) · [TeX](en/long-cycles.tex) |
| C | Pojedyncza przeszkoda z pięciokątów | [PDF](pl/pentagons.pdf) · [TeX](pl/pentagons.tex) | [PDF](en/pentagons.pdf) · [TeX](en/pentagons.tex) |
| D | Pakowanie ułamkowe i przejście do wag rzeczywistych | [PDF](pl/packing.pdf) · [TeX](pl/packing.tex) | [PDF](en/packing.pdf) · [TeX](en/packing.tex) |
| E | Rozkłady parzyste i granica dla pojemności krawędzi przy $W/b\ge4$ | [PDF](pl/even.pdf) · [TeX](pl/even.tex) | [PDF](en/even.pdf) · [TeX](en/even.tex) |
| F | Ostra granica dla pięciokątów i równość w zakresie między parami i trójkami | [PDF](pl/pairs.pdf) · [TeX](pl/pairs.tex) | [PDF](en/pairs.pdf) · [TeX](en/pairs.tex) |
| G | Wielokąty nieparzyste i nierówność dwóch wierszy | [PDF](pl/polygons.pdf) · [TeX](pl/polygons.tex) | [PDF](en/polygons.pdf) · [TeX](en/polygons.tex) |

[Instrukcja weryfikacji](VERIFY.md#polski) · [Dane dowodowe](inputs.sha256) · [Program sprawdzający](check.py)

Modele OpenAI opracowały dowody, kod i teksty. Wyniki czekają na niezależną recenzję. Pakiet zawiera 188 stron po angielsku i 190 po polsku. Obie wersje stosują tę samą numerację sekcji i wzorów.
