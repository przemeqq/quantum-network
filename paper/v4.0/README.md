# Cycle packings · Pakowania cykli

[English](#english) · [Polski](#polski) · [Verification / Weryfikacja](VERIFY.md) · [Published papers / Prace wydane](../README.md)

## English

**Repository release 4.0 · Przemysław Lepiarz · December 2026**

**Start with [Paper II](en/odd.pdf)** (30 pages). It contains the diameter proof and the application to even cycles, including squares. Next, read the odd-length part of Paper I. The two reading selections below collect the relevant sections with bookmarks and a linked contents page. The English texts are authoritative.

| Preprint | English | Polish | Zenodo DOI | Hexagon |
|---|---|---|---|---|
| I. Sharp Ptolemaic bounds for fractional packings of incompatible cycles | [PDF](en/cycles.pdf) · [TeX](en/cycles.tex) | [PDF](pl/cycles.pdf) · [TeX](pl/cycles.tex) | [10.5281/zenodo.25710913](https://doi.org/10.5281/zenodo.25710913) | [2612.10141v1](https://hexagonmath.org/2612.10141v1) |
| II. Odd-cycle packings without a length restriction | [PDF](en/odd.pdf) · [TeX](en/odd.tex) | [PDF](pl/odd.pdf) · [TeX](pl/odd.tex) | [10.5281/zenodo.25710918](https://doi.org/10.5281/zenodo.25710918) | [2612.10140v1](https://hexagonmath.org/2612.10140v1) |

### Relationship to the earlier preprints

The repository tag `v4.0` contains version 1 of each of the two separate preprints. [Release 3.0](../v3.0/README.md) contains *Uniform* [v3](https://hexagonmath.org/2612.01641v3), *Cubic* [v2](https://hexagonmath.org/2612.02049v2) and *Fractional packing* [v1](https://hexagonmath.org/2612.03802v1).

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

### Reading guide

1. **[Paper II and even cycles](en/odd.pdf)**. Start with [Theorem 1](en/odd.pdf#page=2). For $W/b=3$ the proof is immediate. For $W/b\ge4$ check [Theorem 18 in Appendix F](en/odd.pdf#page=29) and Appendices A–E. For $3<W/b<4$ also check §2, the example with $F=0$ in [Lemma 6](en/odd.pdf#page=7) and either proof of the local inequality. [Theorem 10](en/odd.pdf#page=14) applies the bound to even lengths. Two incompatible unit squares have maximum $25/4$ and loss $7/4$. The diameter certificates enter both the main result and this application. Supplement E is optional for this reading.
2. **[Paper I, odd lengths from seven](en/review-long.pdf)**. Check [Theorem 1](en/cycles.pdf#page=2) and Lemma 3 against A, B and D. The key estimates are D §4 for lengths from nine and D §5 for seven. D §8 extends the result to real weights. The selection omits the pentagon estimates.
3. **[Paper I, pentagons](en/review-five.pdf)**. Check A §6 and C for single obstructions, D §§6–8 for the fractional estimates, F §§2–5 and G §2 for the dense range and equality. At $T=5,\nu=2$ the linear bound gives $20+1/10$ and the sharp value is $20+1/18$.

Paper I §5 leaves two questions open, on rigidity at other odd lengths and on packing mixed odd lengths. Neither enters the proofs. The selections reproduce pages of Paper I and its supplements. The letters A–F inside Paper II refer to its own appendices.

[Grenfell, Appendix A, Theorem A.1](https://github.com/macklpgr/three-block-graph-tensors/blob/v1/paper/cat-appendix.tex) treats CAT(0) distances under a maximum-cut hypothesis $M\ge19W/20$. Paper II §1 compares the two bounds and explains when the packing parameter $b$ equals the cut deficit $W-M$.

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

The author checked the statements of the main theorems. OpenAI models developed the proofs, both sets of verification programs and the drafts. Independent review of the proofs and certificates is still needed. The Polish working notes in the data directories are optional.

## Polski

**Wydanie repozytorium 4.0 · Przemysław Lepiarz · grudzień 2026**

**Zacznij od [pracy II](pl/odd.pdf)** (31 stron). Zawiera dowód oszacowań przy ustalonej średnicy i zastosowanie do cykli parzystych, w tym kwadratów. Następnie przeczytaj część pracy I o cyklach nieparzystych. Poniżej są dwa zestawy do lektury. Każdy ma zakładki i aktywny spis treści. W razie rozbieżności rozstrzyga tekst angielski.

| Preprint | Polski | Angielski | DOI w Zenodo | Hexagon |
|---|---|---|---|---|
| I. Ostre granice ptolemejskie dla ułamkowych pakowań niezgodnych cykli | [PDF](pl/cycles.pdf) · [TeX](pl/cycles.tex) | [PDF](en/cycles.pdf) · [TeX](en/cycles.tex) | [10.5281/zenodo.25710913](https://doi.org/10.5281/zenodo.25710913) | [2612.10141v1](https://hexagonmath.org/2612.10141v1) |
| II. Pakowania cykli nieparzystych bez ograniczenia długości | [PDF](pl/odd.pdf) · [TeX](pl/odd.tex) | [PDF](en/odd.pdf) · [TeX](en/odd.tex) | [10.5281/zenodo.25710918](https://doi.org/10.5281/zenodo.25710918) | [2612.10140v1](https://hexagonmath.org/2612.10140v1) |

### Związek z wcześniejszymi pracami

Wydanie repozytorium oznaczone etykietą `v4.0` zawiera pierwsze wersje dwóch osobnych preprintów. W [wydaniu 3.0](../v3.0/README.md#polski) ukazały się *Uniform* [v3](https://hexagonmath.org/2612.01641v3), *Cubic* [v2](https://hexagonmath.org/2612.02049v2) i *Fractional packing* [v1](https://hexagonmath.org/2612.03802v1).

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

### Przewodnik po lekturze

1. **[Praca II i cykle parzyste](pl/odd.pdf)**. Zacznij od [twierdzenia 1](pl/odd.pdf#page=2). Dla $W/b=3$ dowód jest bezpośredni. Dla $W/b\ge4$ sprawdź [twierdzenie 18 w dodatku F](pl/odd.pdf#page=30) i dodatki A–E. Dla $3<W/b<4$ sprawdź też §2, przykład z $F=0$ przy [lemacie 6](pl/odd.pdf#page=7) i jeden z dwóch dowodów nierówności lokalnej. [Twierdzenie 10](pl/odd.pdf#page=14) dotyczy cykli parzystych. Dla dwóch niezgodnych kwadratów o wadze jednostkowej maksimum wynosi $25/4$, a strata $7/4$. Zarówno główny wynik, jak i to zastosowanie wymagają certyfikatów dla średnicy. Osobny suplement E można pominąć.
2. **[Praca I, długości nieparzyste od siedmiu](pl/review-long.pdf)**. Sprawdź [twierdzenie 1](pl/cycles.pdf#page=2) i lemat 3 z dodatkami A, B i D. Kluczowe oszacowania zawiera D §4 dla długości od dziewięciu i D §5 dla siedmiokątów. D §8 obejmuje wagi rzeczywiste. Zestaw pomija oszacowania dla pięciokątów.
3. **[Praca I, pięciokąty](pl/review-five.pdf)**. Sprawdź A §6 i C dla jednej przeszkody, D §§6–8 dla oszacowań ułamkowych oraz F §§2–5 i G §2 dla gęstych pakowań i równości. Dla $T=5,\nu=2$ granica liniowa wynosi $20+1/10$, a dokładna wartość to $20+1/18$.

W §5 pracy I pozostają dwa pytania otwarte. Dotyczą sztywności dla pozostałych długości nieparzystych i pakowania cykli o różnych długościach nieparzystych. Dowody nie zależą od odpowiedzi. Zestawy zawierają strony pracy I i jej dodatków. Litery A–F w pracy II oznaczają jej własne dodatki.

[Grenfell, dodatek A, twierdzenie A.1](https://github.com/macklpgr/three-block-graph-tensors/blob/v1/paper/cat-appendix.tex) bada odległości CAT(0) przy założeniu o maksymalnym cięciu $M\ge19W/20$. Praca II w §1 porównuje oba oszacowania i omawia przypadek, gdy waga pakowania $b$ jest równa deficytowi cięcia $W-M$.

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

Autor sprawdził sformułowania głównych twierdzeń. Modele OpenAI opracowały dowody, oba zestawy programów sprawdzających i teksty. Dowody i certyfikaty wymagają jeszcze niezależnej recenzji. Można pominąć polskie notatki robocze w katalogach z danymi.
