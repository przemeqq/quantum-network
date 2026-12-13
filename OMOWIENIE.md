# Co udało się udowodnić

[Twierdzenie ogólne (PDF)](paper/uniform.pdf) · [Graf liniowy Petersena (PDF)](paper/petersen.pdf) · [Główne twierdzenie w Lean](QuantumNetwork.lean) · [Instrukcja odtworzenia](README.md)

Obie prace wraz z dowodami w Lean są dostępne w [wydaniu 1.0 na Zenodo](https://zenodo.org/records/25150237) pod DOI [10.5281/zenodo.25150237](https://doi.org/10.5281/zenodo.25150237).

## 1. Ogólna granica dla grafów z rozkładem na trójkąty

Pracę [*A uniform Ptolemaic gap for graphs with a triangle decomposition*](paper/uniform.pdf) zgłoszono do serwisu Hexagon 13 grudnia 2026 r. pod numerem `hexagon:2612.01641`.

Załóżmy, że każda krawędź skończonego grafu prostego należy do dokładnie jednego z t wybranych trójkątów. Jeżeli nie da się poprawnie pokolorować jego wierzchołków trzema kolorami, to **κₚ(G) ≤ 9t/4 − 5/32**. Gwarantowany odstęp od 9t/4 jest niezależny od liczby trójkątów.

Szukamy największej możliwej sumy długości krawędzi. Każdą krawędź liczymy raz. Warunek normalizujący mówi, że dla dowolnego rozkładu prawdopodobieństwa średnia odległość dwóch niezależnie wylosowanych wierzchołków wynosi najwyżej 1/2. W tej średniej liczymy pary uporządkowane. W §1 [pracy ogólnej](paper/uniform.pdf) pokazujemy, dlaczego daje to tę samą skalę co iloraz z [§8.1 pracy Tomara](https://hexagonmath.org/pdf/2612.00226v4#page=24).

Tomar wykazał, że κₚ(G) osiąga 9t/4 dokładnie wtedy, gdy istnieje poprawne kolorowanie trzema kolorami. W przeciwnym przypadku znamy następujące dolne granice odstępu od 9t/4.

| Wynik | Gwarantowany odstęp |
| --- | ---: |
| [Tomar, wersja 4, twierdzenie 8.23](https://hexagonmath.org/pdf/2612.00226v4#page=40) | 1/(200t²) |
| [Tomar, wersja 4, propozycja 8.25](https://hexagonmath.org/pdf/2612.00226v4#page=41) | 0,000001 |
| [Pierwsze oszacowanie, uwaga w §4](paper/petersen.pdf) | 1/8 |
| [Wzmocniony dowód, twierdzenie 1](paper/uniform.pdf) | 5/32 |

Co zmieniło wynik? Dwa trójkąty ze wspólnym wierzchołkiem można dopasować na dwa sposoby, trzymając ten wierzchołek w miejscu. Dodatkowy test z wagą 5/2 w tym punkcie obniża ograniczenie kosztu tańszego dopasowania z 4Δ do 3Δ dla Δ ≤ 5/32. Tutaj Δ to łączny deficyt obu trójkątów. Jeżeli po obejściu pętli kolory się zamienią, koszt ich przemieszczenia wymusza łączny deficyt co najmniej 5/32. Jeśli wszystkie pętle zachowują kolory, można poprawnie pokolorować cały graf.

[Lean sprawdza oba oszacowania](QuantumNetwork/Gap.lean), w tym przejście do supremum po wszystkich dopuszczalnych pseudometrykach. Dla każdego t ≥ 1 liczba 5/32 przewyższa oba oszacowania Tomara.

**Jak duży odstęp można zagwarantować dla wszystkich takich grafów?** Najlepszą wspólną stałą dla grafów bez poprawnego kolorowania trzema kolorami oznaczmy przez c∗. Wiemy, że **5/32 ≤ c∗ ≤ 7/6**. Lewy koniec daje twierdzenie ogólne. Prawy wynika z konkretnego przykładu. Graf liniowy Petersena ma dziesięć trójkątów w rozkładzie i dopuszcza sumę 64/3, więc odstęp wynosi w nim najwyżej 45/2 − 64/3 = 7/6.

[Tomar w §10.2](https://hexagonmath.org/pdf/2612.00226v4#page=51) pyta o pokrewną stałą dla wykładnika tensorowego grafów liniowych grafów kubicznych klasy drugiej. Przejście od geometrii do tego wykładnika wymaga dodatkowych założeń opisanych w części 3.

## 2. Graf liniowy Petersena

Badamy sumę odległości po 30 krawędziach grafu liniowego Petersena. Przy ograniczeniach opisanych poniżej jej supremum mieści się między 64/3 a 1241/56. Przy dolnej granicy 64/3 nasze twierdzenie ogólne daje przedział o szerokości 97/96. Wykorzystanie dwóch rozłącznych pięciokątów w grafie Petersena zmniejsza tę szerokość do 139/168, czyli **o 18,1%**. Względem oszacowania Tomara dla dziesięciu trójkątów górna granica spada o 1,51%, a szerokość przedziału o 29,08%. Nie znamy dokładnego optimum.

### Skąd bierze się geometria

Laboratoria odpowiadają 15 krawędziom grafu Petersena. Dwie krawędzie stykające się w wierzchołku oznaczają jedno połączenie. Każdy z dziesięciu wierzchołków wyznacza więc trójkąt laboratoriów. Każde połączenie należy do dokładnie jednego takiego trójkąta.

Każdej parze laboratoriów przypisujemy rzeczywistą odległość. Wymagamy symetrii, nieujemności, zera na przekątnej, nierówności trójkąta i nierówności Ptolemeusza. Dwa różne laboratoria mogą mieć odległość zero. Dla dowolnego rozkładu prawdopodobieństwa na laboratoriach średnia odległość dwóch niezależnie wylosowanych punktów wynosi najwyżej 1/2. Szukamy największej możliwej sumy odległości po 30 połączeniach. Jej supremum oznaczamy przez κₚ.

### Gdzie jest poprawa

Każdy trójkąt ma obwód najwyżej 9/4. Dodanie dziesięciu osobnych oszacowań daje 22,5. Aby tę liczbę osiągnąć, wszystkie trójkąty musiałyby jednocześnie osiągać własne maksima. Deficytem nazywamy różnicę między 9/4 a rzeczywistym obwodem.

1. Dopasuj dwa sąsiednie trójkąty, pozostawiając wspólny punkt na miejscu. Wybierz tańsze z dwóch dopasowań. Jeśli suma deficytów wynosi Δ, koszt dopasowania jest najwyżej 4Δ. Dla Δ ≤ 19/224 spada do 5Δ/2.
2. Przenieś trzy etykiety po pięciu trójkątach i wróć na początek. Jeśli chociaż jedna wróciła na inne miejsce, musiały się przemieścić przynajmniej dwie. Taka pętla wymusza łączny deficyt co najmniej 19/112.
3. Dla każdego z 32 768 wyborów dopasowań istnieją dwie takie pętle bez wspólnych trójkątów. Straty dodają się. Otrzymujemy 22,5 − 2 × 19/112 = **1241/56**.
4. W drugą stronę jawne przypisanie laboratoriów do trzech klas daje dozwoloną geometrię o wartości **64/3**. Dowód dolnej granicy nie wymaga przeszukiwania wszystkich przypisań.

| Etap | Górna granica | Szerokość przedziału od 64/3 |
| --- | ---: | ---: |
| [Tomar, wersja 4](https://hexagonmath.org/pdf/2612.00226v4#page=43) | 22,49995 | 1,16662 |
| Twierdzenie ogólne 715/32 | 22,34375 | 1,01042 |
| Wstępny argument 355/16 | 22,18750 | 0,85417 |
| Dowód w Lean 1241/56 | 22,16071 | 0,82738 |

### Co z tego wynika

**Twierdzenie geometryczne jest bezwarunkowe.** Lean sprawdził obie granice oraz zgodność celu z grafem. Przedział nadal dopuszcza, że dokładne optimum wynosi 64/3.

Obie pętle obejmują wszystkie trójkąty. Pomijamy część ograniczeń z pozostałych pętli i z rozkładów na więcej niż pięciu punktach. W 3120 numerycznych próbach przesunięcia jednego punktu w przestrzeni euklidesowej żadna wartość nie przekroczyła 64/3. To nie rozstrzyga optymalności.

## 3. Warunkowe zastosowanie do sieci kwantowej

Piętnaście laboratoriów ma przygotować po jednej parze Bella na każdym z 30 połączeń. Każde laboratorium ma czterech sąsiadów. Wspólnym zasobem jest stan GHZ obejmujący wszystkie 15 laboratoriów. Ile takich stanów potrzeba średnio na jedną sieć, gdy przygotowujemy bardzo wiele kopii?

W modelu dokładnej konwersji SLOCC wystarczy dowolnie małe dodatnie prawdopodobieństwo sukcesu. Liczymy koszt udanej gałęzi. Dla n kopii jest to logarytm dwójkowy rangi tensora tych kopii, zaokrąglony w górę. Wynika to z faktu, że k stanów GHZ dostarcza 2^k składników produktowych. W drugą stronę lokalne mapy mogą przypisać każdemu indeksowi czynniki dowolnego rozkładu, a zbędne składniki wyzerować. Koszt powtórzeń po nieudanych próbach może być ogromny.

Bez dodatkowych założeń mamy 20 ≤ τ ≤ 10ω. Maksymalny przekrój ma 20 krawędzi, a dziesięć trójkątów można rozpatrywać oddzielnie. Każdy odpowiada mnożeniu macierzy z wykładnikiem ω. Z τ ≥ 64/3 wynikałoby ω ≥ 32/15 > 2. Samo ω > 2 nie daje w tym rozumowaniu takiego oszacowania.

**Wniosek o węższym przedziale dla kosztu GHZ zależy od wyników zewnętrznych.** [Równanie (18) Tomara](https://hexagonmath.org/pdf/2612.00226v4#page=22) wyraża τ jako maksimum sumy cen krawędzi po punktach spektralnych. Gdy zachodzą H1, H5, H6 i H14, [propozycja 8.4](https://hexagonmath.org/pdf/2612.00226v4#page=24) daje τ ≤ κ, a twierdzenie 8.23 pozwala przejść do κ ≤ κₚ. Samo H14 daje słabsze ograniczenie τ ≤ κₘ, w którym dopuszcza się wszystkie znormalizowane pseudometryki. Do dolnej granicy potrzebne jest H13, dotyczące mnożenia macierzy prostokątnych. Sama konstrukcja geometryczna dolnego końca nie wystarcza do wykazania kosztu fizycznego.

## 4. Weryfikacja i licencje

Pliki Lean w [wydaniu v1.0](https://github.com/przemeqq/quantum-network/tree/v1.0) są identyczne z plikami w [wersji dowodów 2c686b2](https://github.com/przemeqq/quantum-network/tree/2c686b272331cb1ab305bff98df5694bcd5cd6cc). Kompilacja i audyt aksjomatów tej wersji zakończyły się powodzeniem w [GitHub Actions](https://github.com/przemeqq/quantum-network/actions/runs/49031883833). [Log lokalnej weryfikacji](https://github.com/przemeqq/quantum-network/blob/2c686b272331cb1ab305bff98df5694bcd5cd6cc/verification/build.txt) zawiera sumy SHA-256 plików wejściowych. W obu pracach opisano udział modelu OpenAI. Porównania odnoszą się do wskazanych wersji publikacji i nie rozstrzygają pierwszeństwa.

© 2026 Przemysław Lepiarz. Kod i dowody w Lean są dostępne na licencji [Apache 2.0](LICENSES/Apache-2.0.txt), a teksty, rysunki i dokumentacja na licencji [CC BY 4.0](LICENSES/CC-BY-4.0.txt). [Zakres licencji](LICENSE).
