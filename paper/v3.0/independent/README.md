[English (canonical)](#english) · [Polski (tłumaczenie)](#polski) · [v3.0](../README.md)

## English

### Second enumeration of minimal classes

The same model wrote two separate implementations. This program reconstructs the classes by a different method and compares its result with the first enumeration. The formal proof of the sharp $11/20$ bound uses a separate Lean scan through six triples. [First enumeration](../small/README.md) · [Lean proof](../../../FORMALIZATION.md)

The program uses Brendan McKay’s catalogue of connected simple graphs. A vertex represents a triple and an edge represents an intersection between two triples. Each shared point gives a clique. Linearity requires these cliques to partition the edge set. Each vertex belongs to two or three cliques. If it belongs to two, add one private point to the triple.

Every minimal family yields a connected graph and such a partition. Conversely, each partition yields a linear triple family. At each branch, the program selects one uncovered edge and tries every clique of uncovered edges that contains it. If a vertex has room for only one more clique, that clique must include all remaining neighbours of the vertex. The program also enumerates families whose shared-point graph contains a four-clique.

The program checks colourability exactly on the graph of shared points. For a non-colourable family it tests each split of a shared point in one triple. Deleting that triple removes at least the same constraints. The program compares the full sets of canonical forms and checks that the JSON files contain one representative per class.

### Run the enumeration

Use .NET 8. Download `graph4c.g6` through `graph9c.g6` and `graph10c.g6.gz` into the code directory. Alternatively, generate them with `geng -c` and compress the 10-vertex file using gzip. [Brendan McKay’s catalogue](https://users.cecs.anu.edu.au/~bdm/data/graphs.html)

From the code directory, pass the path to the folder containing `small4.json` through `small10.json`.

~~~sh
dotnet run -c Release -- "../small" 4 5 6 7 8 9 10
~~~

### Results

| Triples | Catalogue graphs | Complete partitions before the colourability check | Minimal classes |
| ---: | ---: | ---: | ---: |
| 4 | 6 | 7 | 1 |
| 5 | 21 | 37 | 1 |
| 6 | 112 | 188 | 5 |
| 7 | 853 | 954 | 10 |
| 8 | 11,117 | 7,662 | 44 |
| 9 | 261,080 | 89,320 | 175 |
| 10 | 11,716,571 | 1,403,305 | 1,073 |

The two implementations gave identical sets of classes for every size. The JSON files contain exactly one representative per class.

## Polski

### Druga enumeracja klas minimalnych

Ten sam model przygotował dwa osobne programy. Ten program
odtwarza klasy inną metodą i porównuje wynik z pierwszą enumeracją. Formalny dowód ostrej granicy $11/20$ korzysta z osobnego przeglądu układów do sześciu trójek w Lean. [Pierwsza enumeracja](../small/README.md#polski) · [Dowód w Lean](../../../FORMALIZATION.md#polski)

Program używa katalogu spójnych grafów prostych Brendana McKaya. Każdy
wierzchołek grafu oznacza trójkę, a krawędź oznacza, że dwie trójki
mają punkt wspólny. Każdy punkt wspólny daje klikę. Liniowość oznacza,
że kliki tworzą rozkład zbioru krawędzi. Każdy wierzchołek należy do
dwóch lub trzech klik. Jeśli należy do dwóch, do trójki dochodzi
jeden punkt prywatny.

Każdy układ minimalny daje graf spójny i taki rozkład. W drugą stronę
każdy taki rozkład daje liniowy układ trójek. Program w każdej gałęzi
wybiera jedną niepokrytą krawędź i sprawdza każdą klikę niepokrytych
krawędzi, która ją zawiera. Jeśli wierzchołek ma miejsce tylko na jedną
klikę, klika musi zawierać wszystkich jego pozostałych sąsiadów.
Ten program nie odcina układów zawierających klikę czterech punktów.
Sprawdza je tak samo jak pozostałe.

Program sprawdza kolorowalność dokładnie w grafie punktów wspólnych.
Dla niekolorowalnego układu sprawdza każde rozszczepienie punktu
wspólnego w jednej trójce. Usunięcie tej trójki usuwa co najmniej te
same ograniczenia. Program porównuje z JSON-ami pełne zbiory postaci
kanonicznych i sprawdza, czy pliki JSON zawierają po jednym
reprezentancie każdej klasy.

### Uruchomienie

Użyj .NET 8. Pobierz pliki graph4c.g6 do graph9c.g6 i graph10c.g6.gz
z katalogu McKaya do katalogu z kodem. Możesz też wygenerować te dane
za pomocą programu geng z opcją -c i skompresować plik dla 10 wierzchołków metodą gzip.

[Brendan McKay, Combinatorial Data, Various simple graphs](https://users.cecs.anu.edu.au/~bdm/data/graphs.html)

W katalogu z kodem uruchom polecenie i podaj katalog z plikami
small4.json do small10.json.

    dotnet run -c Release -- "../small" 4 5 6 7 8 9 10

### Wyniki

| Trójki | Grafy z katalogu | Pełne rozkłady przed oceną kolorowalności | Klasy minimalne |
| ---: | ---: | ---: | ---: |
| 4 | 6 | 7 | 1 |
| 5 | 21 | 37 | 1 |
| 6 | 112 | 188 | 5 |
| 7 | 853 | 954 | 10 |
| 8 | 11 117 | 7 662 | 44 |
| 9 | 261 080 | 89 320 | 175 |
| 10 | 11 716 571 | 1 403 305 | 1 073 |

Dla każdego rozmiaru zbiory klas są identyczne. W plikach JSON nie ma
duplikatów klas.
