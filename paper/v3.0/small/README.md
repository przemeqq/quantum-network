[English (canonical)](#english) · [Polski (tłumaczenie)](#polski) · [v3.0](../README.md)

## English

### Minimal linear triangle systems

A system is linear if each triple has three distinct points and any two triples share at most one point. A three-colouring assigns colours to points so that all three colours appear in each triple.

### Reduction for deficit bounds

Start with a non-three-colourable linear system. Delete a triple or replace one occurrence of a shared point with a new private point whenever the system still has no three-colouring. Both operations preserve linearity. Each operation reduces the number of triples or the number of identifications between their positions. The process ends at a system minimal under both operations. Every remaining triple has at least two shared points. With at most one shared point, a colouring of the other triples could extend to its private points.

After deleting a triple, keep the distances on the remaining points. After splitting a shared point, give the copy the same distances as the original and zero distance to it. This preserves the pseudometric conditions and Ptolemy’s inequality. For the mass inequality, add the weights of points with the same image. The result is an admissible pseudometric on the reduced system.

The perimeters of the remaining triples stay the same. Each triple deficit from $9/4$ is nonnegative by the mass inequality with three equal weights. Thus the original system has at least the deficit of the representative. The sharp lower bound is $11/20$ and is strict from seven triples onward. The proof uses a separate finite scan through six triples and a path to a colour conflict for larger minimal families. Lean checks the result, including both finite computations through `native_decide`. [Uniform preprint](../uniform/uniform.pdf) · [Lean proof](../../../FORMALIZATION.md)

For the 1302 representatives with 7–10 triples, [verify_upper.py](verify_upper.py) finds a colouring with one monochromatic edge. This gives an admissible pseudometric on three points of deficit $3/4-1/(t+1)$. This is the minimum with at most five points after identifying points at zero distance. For unrestricted pseudometrics it gives an upper bound. The list for 11 triples is available for further study.

A [second implementation by the same model](../independent/README.md) reconstructs the classes for 4–10 triples from the catalogue of connected graphs and compares the full sets of classes. The Python script below checks individual representatives. Completeness follows from the enumeration and the argument below.

### Isomorphism classes

| Triples | Candidates after labelling restrictions and pruning | Minimal classes |
| ---: | ---: | ---: |
| 3 | 1 | 0 |
| 4 | 4 | 1 |
| 5 | 25 | 1 |
| 6 | 259 | 5 |
| 7 | 2,161 | 10 |
| 8 | 34,157 | 44 |
| 9 | 653,719 | 175 |
| 10 | 15,178,491 | 1,073 |
| 11 | 412,887,873 | 6,588 |

Each file `smallN.json` contains an array of representatives for `N` triples. Each representative lists its triples. Point labels are consecutive integers starting at zero. Private points complete each triple. Every system with at most two triples admits a three-colouring because two triples share at most one point.

### Completeness of the enumeration

A block represents a shared point by listing the triple numbers that use it. Any pair of blocks shares at most one triple number. Each triple number belongs to two or three blocks. The number of blocks using that triple determines how many private points it needs. It suffices to generate block families with these properties.

The incidence graph of blocks and triples in a minimal system is connected. If it were disconnected, deleting a triple in a different component would preserve the non-colourability in one component.

Every connected system admits a labelling the program considers. Start from a triple of minimum signature. The signature records the number of blocks containing the triple and the counts by block size. Label the triple zero. Sort its blocks by size and label the other triples in those blocks consecutively. These blocks are disjoint outside triple zero.

Visit triples in label order. Process each block at the first triple that belongs to it. For the current triple, the sets of other triples in its blocks are disjoint. First process blocks containing previously discovered triples, in increasing order of their smallest such label. Then process the blocks containing only new triples, in any order. When a block introduces new triples, assign them the next available labels. Each block thus has a larger smallest label outside the current triple than the preceding block. If the traversal ran out of discovered triples, no block would connect them to the remaining triples. This would contradict connectivity.

The program considers all allowed initial block sizes. It then considers every allowed set of previously discovered labels and each possible length of the next interval of new labels. It rejects candidates that violate the block conditions, connectivity or the minimum signature of triple zero. The labelling argument ensures every minimal isomorphism class occurs among the candidates.

### Candidate checks

The block intersection graph captures all colouring constraints. Each triple’s private points can be coloured separately to complete it. A vertex of degree at most two in this graph precludes minimality. If the graph has no three-colouring, deleting that vertex preserves non-colourability. Splitting any occurrence of its point would leave the same non-colourable subgraph.

For systems with more than six triples, the program prunes a branch when four blocks form a clique in the intersection graph. At most six triples supply the six clique edges. Every extension preserves the clique, so deleting a triple outside this set preserves non-colourability.

The program processes the initial block-size configurations in parallel. Each has a different signature. Two isomorphic systems have the same minimum triple signature, so they occur in the same configuration.

The program checks colourability exactly and tests every split of a single occurrence of a shared point. In the intersection graph, a split deletes the edges from the point to the other shared points of that triple. Deleting the entire triple removes at least the same constraints. Thus testing all splits also proves minimality under triple deletion.

The program groups results by triple signatures. Within each group it tries bijections on triple labels and checks that the transformed block set agrees. Triple signatures and the size of the block containing a pair of triples reject only bijections that violate the structure. Agreement of the full block families determines isomorphism including the private points.

### Reproduce the results

Copy `Program.cs` and `qnsmall.csproj` to a separate directory and run the enumerator there with .NET 8.

~~~powershell
dotnet run -c Release -- 3 4 5 6 7 8 9 10 11
~~~

The Python script checks colourability directly on the input triples. It tests every triple deletion and every split of a single occurrence of a shared point. Run the checks in this directory or copy the scripts to a directory with your results. Use Python 3.10 or later with assertions enabled. The standard library suffices.

~~~powershell
python verify_small.py 4 5 6 7 8 9 10 11
python verify_upper.py
~~~

## Polski

### Minimalne liniowe układy trójkątów

Układ jest liniowy, gdy każda trójka zawiera trzy różne punkty, a dwie
trójki mają najwyżej jeden punkt wspólny. Kolorowanie przypisuje punktom
trzy kolory tak, aby w każdej trójce wystąpiły wszystkie trzy.

### Redukcja oszacowania deficytu

Weź niekolorowalny układ liniowy. Usuwaj po jednej trójce lub zastępuj
jedno wystąpienie punktu wspólnego nowym punktem prywatnym, jeśli po
operacji układ pozostaje niekolorowalny. Obie operacje zachowują
liniowość. Każda zmniejsza liczbę trójek lub liczbę identyfikacji między
ich pozycjami. Proces kończy się więc układem minimalnym względem obu
operacji. Każda jego trójka ma co najmniej dwa punkty wspólne. Gdyby
miała najwyżej jeden, każde kolorowanie pozostałych trójek można by
uzupełnić na punktach prywatnych tej trójki.

Przy usunięciu trójki zachowaj odległości między pozostałymi punktami.
Przy rozszczepieniu nadaj kopii punktu te same odległości, w tym
odległość zero od oryginału. Ograniczenia pseudometryki i nierówność
Ptolemeusza zachowują się przez to przypisanie. W nierówności masy
zsumuj wagi punktów o tym samym obrazie. W ten sposób otrzymasz
dopuszczalną pseudometrykę na osłabionym układzie.

Obwody zachowanych trójek pozostają takie same. Deficyt każdej trójki
względem `9/4` jest nieujemny, co wynika z nierówności masy dla trzech
jednakowych wag. Deficyt układu wyjściowego jest więc co najmniej tak
duży jak deficyt uzyskanego reprezentanta. Ostra dolna granica wynosi $11/20$, a od siedmiu trójek nierówność jest ścisła. Dowód korzysta z osobnego przeglądu układów do sześciu trójek oraz ze ścieżki do konfliktu kolorów dla większych rodzin minimalnych. Lean sprawdza ten wynik, a dwa skończone obliczenia wykonuje przez `native_decide`. [Preprint o granicy ogólnej](../uniform/uniform-pl.pdf) · [Dowód w Lean](../../../FORMALIZATION.md#polski)

Dla 1302 reprezentantów o 7–10 trójkach skrypt [verify_upper.py](verify_upper.py)
znajduje kolorowanie z jednym jednobarwnym bokiem. Daje to dopuszczalną
pseudometrykę na trzech punktach z deficytem $3/4-1/(t+1)$. Jest to
minimum przy najwyżej pięciu punktach po utożsamieniu wierzchołków
odległych o zero. Dla dowolnej liczby punktów znamy w ten sposób
oszacowanie z góry. Listę dla 11 trójek zostawiamy do dalszych badań.

[Druga implementacja tego samego modelu](../independent/README.md) odtwarza klasy dla 4–10 trójek
z katalogu grafów spójnych. Porównuje pełne zbiory klas.
Poniższy skrypt w Pythonie sprawdza poprawność poszczególnych
reprezentantów. Kompletność wynika z enumeracji i argumentu poniżej.

### Klasy izomorfizmu

| Liczba trójek | Kandydaci po ograniczeniu etykiet i odcięciach | Klasy minimalne |
| ---: | ---: | ---: |
| 3 | 1 | 0 |
| 4 | 4 | 1 |
| 5 | 25 | 1 |
| 6 | 259 | 5 |
| 7 | 2 161 | 10 |
| 8 | 34 157 | 44 |
| 9 | 653 719 | 175 |
| 10 | 15 178 491 | 1 073 |
| 11 | 412 887 873 | 6 588 |

Każdy plik `smallN.json` zawiera tablicę reprezentantów dla `N` trójek.
Reprezentant jest listą trójek. Etykiety punktów to kolejne liczby od
zera. Prywatne punkty uzupełniają każdą trójkę do trzech punktów.
Układ z najwyżej dwiema trójkami zawsze można pokolorować, bo dwie
trójki mają najwyżej jeden wspólny punkt.

### Kompletność enumeracji

Blok opisuje wspólny punkt przez zbiór numerów trójek, które go używają.
Dwa bloki mają najwyżej jeden wspólny numer. Każdy numer należy od
dwóch do trzech bloków. Prywatne punkty da się odtworzyć z liczby
bloków zawierających numer danej trójki. Wystarczy więc generować
rodziny bloków z tymi warunkami.

Graf incydencji bloków i trójek minimalnego układu jest spójny. Gdyby
był niespójny, w jednej składowej pozostałaby niekolorowalność po
usunięciu dowolnej trójki z innej składowej.

Każdemu spójnemu układowi możemy nadać etykiety, które uwzględnia
program. Wybierz na początek trójkę o najmniejszej sygnaturze. Program
koduje tę sygnaturę przez liczbę bloków zawierających trójkę i liczbę
takich bloków każdego rozmiaru. Przypisz trójce numer zero. Uporządkuj
jej bloki według rozmiaru i nadaj pozostałym trójkom w tych blokach
kolejne etykiety. Poza trójką zero bloki te są rozłączne.

Następnie przechodź przez trójki w kolejności etykiet. Każdy blok
rozpatrz w pierwszej napotkanej trójce, którą zawiera. W obrębie jednej
trójki zbiory pozostałych trójek w tych blokach są rozłączne. Rozpatrz
najpierw bloki z wcześniej odkrytymi trójkami, w kolejności najmniejszej
etykiety takiej trójki. Potem rozpatrz bloki bez wcześniej odkrytych
trójek, w dowolnej kolejności. Gdy blok ujawnia nowe trójki, nadaj im
kolejne wolne etykiety. W rezultacie każdy blok ma większą najmniejszą
etykietę poza bieżącą trójką niż blok poprzedni. Jeśli zabrakłoby
odkrytych trójek przed końcem, nie byłoby bloku łączącego odkryte
trójki z pozostałymi. Wyklucza to spójność.

Program rozpatruje każdą dozwoloną konfigurację początkowych rozmiarów.
Dalej rozpatruje każdy zbiór dozwolonych wcześniej odkrytych etykiet
oraz każdą długość kolejnego przedziału nowych etykiet. Odrzuca
konfiguracje naruszające warunki bloków, spójność lub wybór najmniejszej
sygnatury trójki zero. Opisana procedura etykietowania pokazuje, że
żaden z tych warunków nie pomija klasy minimalnego układu.

### Testy kandydatów

Graf przecięć bloków zawiera wszystkie ograniczenia kolorowania.
W każdej trójce można uzupełnić kolory punktów prywatnych niezależnie.
Wierzchołek grafu o co najwyżej dwóch sąsiadach nie może wystąpić
w układzie minimalnym. Gdyby graf był niekolorowalny, po usunięciu
tego wierzchołka nadal byłby niekolorowalny. Każde rozszczepienie
tego punktu pozostawiłoby ten niekolorowalny podgraf.

Dla układów o więcej niż sześciu trójkach program odcina gałąź,
gdy cztery bloki tworzą klikę w grafie przecięć. Sześć krawędzi tej
kliki pochodzi z co najwyżej sześciu trójek. Dowolne rozszerzenie
gałęzi zachowuje tę klikę, więc można usunąć trójkę spoza ich zbioru
i nadal otrzymać układ niekolorowalny.

Program rozpatruje równolegle niezależne konfiguracje rozmiarów
bloków trójki zero. Każda konfiguracja ma inną sygnaturę. Dwa układy
izomorficzne mają tę samą najmniejszą sygnaturę trójki, więc zawsze
trafiają do tej samej konfiguracji.

Program sprawdza kolorowalność dokładnie i rozpatruje każde
rozszczepienie jednego wystąpienia punktu wspólnego. W grafie
przecięć usuwa wtedy krawędzie od tego punktu do innych punktów
wspólnych z danej trójki. Usunięcie całej trójki usuwa co najmniej
te same ograniczenia, więc sprawdzenie wszystkich rozszczepień
wystarcza też do stwierdzenia minimalności względem usuwania trójek.

Program grupuje wyniki według sygnatur trójek. W obrębie każdej
grupy sprawdza bijekcje etykiet trójek i potwierdza zgodność
przekształconego zbioru bloków. Sygnatury trójek i rozmiar bloku
zawierającego daną parę trójek pozwalają odrzucać tylko bijekcje,
które już naruszają strukturę. Zgodność całych rodzin bloków
rozstrzyga izomorfizm wraz z punktami prywatnymi.

### Odtworzenie wyników

Skopiuj `Program.cs` i `qnsmall.csproj` do osobnego katalogu,
a następnie uruchom w nim enumerator. Program wymaga .NET 8.

```powershell
dotnet run -c Release -- 3 4 5 6 7 8 9 10 11
```

Skrypt poniżej sprawdza kolorowalność na wejściowych
trójkach. Sprawdza wprost każde usunięcie trójki i każde
rozszczepienie pojedynczego wystąpienia punktu wspólnego.
Uruchom oba skrypty w tym katalogu lub skopiuj je do katalogu z własnymi wynikami. Użyj Pythona 3.10 lub nowszego z włączonymi asercjami. Wystarcza biblioteka standardowa.

```powershell
python verify_small.py 4 5 6 7 8 9 10 11
python verify_upper.py
```
