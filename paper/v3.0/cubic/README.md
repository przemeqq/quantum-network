[English (canonical)](#english) · [Polski (tłumaczenie)](#polski) · [v3.0](../README.md) · [Hexagon 2612.02049v2](https://hexagonmath.org/2612.02049v2) · [DOI 10.5281/zenodo.25371984](https://doi.org/10.5281/zenodo.25371984)

## English

### The 3/2 limit and the first correction

The [English preprint](CubicThreshold.pdf) and the [Polish preprint](CubicThreshold-pl.pdf) both include Parts I and II. The TeX sources are available in [English](CubicThreshold.tex) and [Polish](CubicThreshold-pl.tex). To rebuild the English PDF, run Tectonic in this directory. The main file includes [Part II](first-order.tex).

~~~sh
tectonic -X compile CubicThreshold.tex
python -B rigidity.py
python -B crosscheck.py
~~~

### Results and scope

For line graphs of simple cubic graphs of resistance two, the deficit is uniformly $3/2-4/t+o(1/t)$ as the number of vertices $t$ grows. For resistance at least three, Part I proves the asymptotic lower bound $13/8-O(1/t)$. The general bound $F_{3/2}(t)$ in Part I first becomes positive at even order $532$. It is nonpositive at $t=10$. The exact deficit of the Petersen line graph remains open.

The cubic asymptotics and the fractional packing results have written proofs and Python checks of finite computations or examples. Lean checks the separate sharp uniform $11/20$ bound and uses `native_decide` for two finite computations. [Uniform preprint](../uniform/uniform.pdf) · [Fractional packing preprint](../packing/packing.pdf) · [Scope of the Lean proof](../../../FORMALIZATION.md)

- Part I uses Grenfell’s coordinates. Appendix A of Part II derives them from the definitions without assuming the results of Part I.
- In Part I, Section 3, for two triangles whose minimum-distance matchings to the reference give different colours to a shared vertex, the sum of their deficits exceeds $7/20-5s$ and $3/10-3s$. Subtracting the minimum $s$ from each deficit gives $7/20-7s$ and $3/10-5s$. See the [separately constructed certificates for both inequalities](../matching/README.md).
- Section 4 improves the constant in [Tomar v5, Corollary 8.29](https://hexagonmath.org/pdf/2612.00226v5#page=45). The tensor exponent implication in Section 5 is conditional.
- Part II proves the limit through a subsequence maximizing the number of bad stars, a randomized colouring that preserves the boundary, and a displacement bound for $\rho=O(1/t)$.

### Data and verification

`rigidity.py` also runs the Part I check in `verify.py`. Use Python 3.10 or later with assertions enabled. The standard library suffices.

- `local.json` contains 72 sets of weights, each for 27 corners.
- In `patches.json.gz`, each record gives a target (0 for 6 and 1 for 13/2), the initial number of bad stars, an edge list and a tree. Each edge has two endpoints and a colour numbered from zero. A second endpoint of −1 denotes a boundary edge. Each branch node gives its index and the options for attaching a new star. A leaf contains a repair check or the denominator and nonzero terms of identity (10).
- In `rigidity.json.gz`, positive weights force equalities at 1404 leaves. Part II of the verifier checks these rows.
- `crosscheck.py` checks Part I identities by interpolation and shares the graph expansion routine with `verify.py`. It also checks objective values on examples with up to 200 vertices.

## Polski

### Granica 3/2 i pierwsza poprawka

[Angielski preprint](CubicThreshold.pdf) i [polski preprint](CubicThreshold-pl.pdf) zawierają obie części. Źródła TeX to [wersja angielska](CubicThreshold.tex) i [wersja polska](CubicThreshold-pl.tex). Aby odtworzyć angielski PDF, uruchom w tym katalogu Tectonic. Plik główny wczytuje [drugą część](first-order.tex).

~~~sh
tectonic -X compile CubicThreshold.tex
python -B rigidity.py
python -B crosscheck.py
~~~

### Wyniki i zakres

Dla grafów krawędziowych prostych grafów sześciennych o oporze dwa deficyt ma postać $3/2-4/t+o(1/t)$. Wzór obowiązuje jednolicie dla tych grafów, gdy liczba wierzchołków $t$ rośnie. Dla oporu co najmniej trzy część I dowodzi asymptotycznej dolnej granicy $13/8-O(1/t)$. Pierwszy parzysty rząd, dla którego ogólna granica $F_{3/2}(t)$ z części I jest dodatnia, to $532$. Dla $t=10$ granica jest niedodatnia. Dokładny deficyt grafu krawędziowego grafu Petersena pozostaje otwarty.

Wyniki asymptotyczne i ułamkowe pakowanie mają dowody w preprintach oraz kontrole obliczeń skończonych lub przykładów w Pythonie. Lean sprawdza osobny dowód ostrej granicy ogólnej $11/20$ i wykonuje dwa skończone obliczenia przez `native_decide`. [Preprint o granicy ogólnej](../uniform/uniform-pl.pdf) · [Preprint o pakowaniu ułamkowym](../packing/packing-pl.pdf) · [Zakres dowodu w Lean](../../../FORMALIZATION.md#polski)

- Część I korzysta ze współrzędnych Grenfella. Dodatek A w części II wyprowadza je z definicji. Nie korzysta przy tym z żadnego wyniku części I.
- W części I, w sekcji 3, jeśli dopasowania o najmniejszej sumie odległości do trójkąta odniesienia nadają wspólnemu wierzchołkowi różne kolory, suma ich deficytów przekracza $7/20-5s$ i $3/10-3s$. Kiedy odejmujemy minimum $s$ od każdego z dwóch deficytów, otrzymujemy $7/20-7s$ i $3/10-5s$. Zobacz [osobno skonstruowane certyfikaty obu nierówności](../matching/README.md).
- W sekcji 4 podajemy poprawę stałej we wniosku 8.29 [Tomara v5](https://hexagonmath.org/pdf/2612.00226v5#page=45). Związek z wykładnikiem tensorowym w sekcji 5 pozostaje warunkowy.
- Dowód w części II korzysta z podciągu o największej liczbie złych gwiazd, losowego kolorowania z zachowaniem brzegu i oszacowania przemieszczeń dla $\rho=O(1/t)$.

### Dane i weryfikacja

Program `rigidity.py` uruchamia również kontrolę części I z `verify.py`. Potrzebny jest Python 3.10 lub nowszy z włączonymi asercjami. Wystarcza biblioteka standardowa.

- W `local.json` zapisano 72 zestawy wag dla 27 narożników każdy.
- W `patches.json.gz` każdy rekord podaje cel (0 dla 6 i 1 dla 13/2), początkową liczbę złych gwiazd, listę krawędzi i drzewo. Krawędź ma dwa końce i kolor liczony od zera. Drugi koniec −1 oznacza krawędź wychodzącą. Węzeł rozgałęzienia podaje jej indeks i możliwości dołączenia nowej gwiazdy. Liść zawiera polecenie sprawdzenia naprawy albo mianownik i niezerowe wyrazy tożsamości (10).
- W `rigidity.json.gz` kolejne wiersze z dodatnimi wagami wymuszają równości w 1404 liściach. Sprawdza je część II weryfikatora.
- `crosscheck.py` sprawdza tożsamości z części I przez interpolację. Współdzieli z `verify.py` procedurę rozszerzania grafu. Sprawdza też wartości funkcji celu na przykładach do 200 wierzchołków.
