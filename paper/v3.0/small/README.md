# Minimalne liniowe układy trójkątów

Układ jest liniowy, gdy każda trójka zawiera trzy różne punkty, a dwie
trójki mają najwyżej jeden punkt wspólny. Kolorowanie przypisuje punktom
trzy kolory tak, aby w każdej trójce wystąpiły wszystkie trzy.

## Redukcja oszacowania deficytu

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
duży jak deficyt uzyskanego reprezentanta. W [pracy ogólnej](../uniform/uniform.pdf) dowód dolnej granicy
$11/20$ od siedmiu trójek korzysta z krótkiej ścieżki do konfliktu
kolorów. Nie wymaga kompletności katalogu.

Dla 1302 reprezentantów o 7–10 trójkach skrypt [verify_upper.py](verify_upper.py)
znajduje kolorowanie z jednym jednobarwnym bokiem. Daje to dopuszczalną
pseudometrykę na trzech punktach z deficytem $3/4-1/(t+1)$. Jest to
minimum przy najwyżej pięciu punktach po utożsamieniu wierzchołków
odległych o zero. Dla dowolnej liczby punktów znamy w ten sposób
oszacowanie z góry. Listę dla 11 trójek zostawiamy do dalszych badań.

[Drugi program](../independent/README.md) odtwarza klasy dla 4–10 trójek
z katalogu grafów spójnych. Porównuje pełne zbiory klas.
Poniższy skrypt w Pythonie sprawdza poprawność poszczególnych
reprezentantów. Sam nie sprawdza kompletności listy.

## Klasy izomorfizmu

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

## Kompletność enumeracji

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

## Testy kandydatów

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

## Odtworzenie wyników

Skopiuj `Program.cs` i `qnsmall.csproj` do osobnego katalogu,
a następnie uruchom w nim enumerator. Program wymaga .NET 8.

```powershell
dotnet run -c Release -- 3 4 5 6 7 8 9 10 11
```

Skrypt poniżej niezależnie sprawdza kolorowalność na wejściowych
trójkach. Sprawdza wprost każde usunięcie trójki i każde
rozszczepienie pojedynczego wystąpienia punktu wspólnego.
Uruchom go w tym katalogu lub skopiuj razem z własnymi
wynikami do jednego katalogu. Wystarczy standardowy Python.

```powershell
python verify_small.py 4 5 6 7 8 9 10 11
python verify_upper.py
```
