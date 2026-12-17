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
duży jak deficyt uzyskanego reprezentanta. Dla układu o co najwyżej
dziesięciu trójkach wystarczy zatem wykazać żądane dolne ograniczenie
dla reprezentantów w tabeli. Tutaj obliczamy klasy kombinatoryczne.
Oszacowanie liczbowe pozostaje do wykazania dla reprezentantów, dla
których brak odrębnego świadectwa.

## Klasy izomorfizmu

| Liczba trójek | Kandydaci po ograniczeniu etykiet | Klasy minimalne |
| ---: | ---: | ---: |
| 3 | 1 | 0 |
| 4 | 4 | 1 |
| 5 | 25 | 1 |
| 6 | 259 | 5 |
| 7 | 3 637 | 10 |
| 8 | 64 560 | 44 |
| 9 | 1 424 490 | 175 |
| 10 | 38 085 460 | 1 073 |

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
dotnet run -c Release -- 3 4 5 6 7 8 9 10
```

Skrypt poniżej niezależnie sprawdza kolorowalność na wejściowych
trójkach. Sprawdza wprost każde usunięcie trójki i każde
rozszczepienie pojedynczego wystąpienia punktu wspólnego.
Uruchom go w tym katalogu lub skopiuj razem z własnymi
wynikami do jednego katalogu. Wystarczy standardowy Python.

```powershell
python verify_small.py 4 5 6 7 8 9 10
```
