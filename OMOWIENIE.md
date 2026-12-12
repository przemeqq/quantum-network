# Co udało się udowodnić

[Twierdzenie ogólne (PDF)](paper/uniform.pdf) · [Graf liniowy Petersena (PDF)](paper/petersen.pdf) · [Główne twierdzenie w Lean](QuantumNetwork.lean) · [Instrukcja odtworzenia](README.md)

## 1. Ogólna granica dla grafów z rozkładem na trójkąty

Załóżmy, że każda krawędź skończonego grafu prostego należy do dokładnie jednego z t wybranych trójkątów. Jeżeli nie da się poprawnie pokolorować jego wierzchołków trzema kolorami, to **κₚ(G) ≤ 9t/4 − 5/32**. Gwarantowany odstęp od 9t/4 jest niezależny od liczby trójkątów.

| Wynik | Gwarantowany odstęp | Względem pierwszego wiersza |
| --- | ---: | ---: |
| [Tomar, wersja 4, propozycja 8.25](https://hexagonmath.org/pdf/2612.00226v4#page=41) | 0,000001 | 1× |
| [Pierwszy dowód, propozycja 5](paper/petersen.pdf) | 1/8 | 125 000× |
| [Wzmocniony dowód, twierdzenie 1](paper/uniform.pdf) | 5/32 | 156 250× |

Co zmieniło wynik? Dwa trójkąty ze wspólnym wierzchołkiem można dopasować na dwa sposoby, trzymając ten wierzchołek w miejscu. Dodatkowy test z wagą 5/2 w tym punkcie obniża ograniczenie kosztu tańszego dopasowania z 4Δ do 3Δ dla Δ ≤ 5/32. Tutaj Δ to łączny deficyt obu trójkątów. Jeżeli po obejściu pętli kolory się zamienią, koszt ich przemieszczenia wymusza łączny deficyt co najmniej 5/32. Jeśli wszystkie pętle zachowują kolory, można poprawnie pokolorować cały graf.

[Lean sprawdza oba oszacowania](QuantumNetwork/Gap.lean), w tym przejście do supremum po wszystkich dopuszczalnych pseudometrykach. Wzrost o 25% z 1/8 do 5/32 dotyczy gwarantowanego odstępu. Nie znamy jego optymalnej wartości.

## 2. Graf liniowy Petersena

Badamy sumę odległości po 30 krawędziach grafu liniowego Petersena. Przy ograniczeniach opisanych poniżej jej supremum mieści się między 64/3 a 1241/56. **Górna granica zmalała o 1,51%** względem ogólnego oszacowania Tomara dla dziesięciu trójkątów. Szerokość przedziału spadła o 29,08% i wynosi teraz 139/168. Nie znamy dokładnego optimum.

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
| [Tomar, wersja 4](https://hexagonmath.org/2612.00226v4) | 22,49995 | 1,16662 |
| Wstępny argument 355/16 | 22,18750 | 0,85417 |
| Dowód w Lean 1241/56 | 22,16071 | 0,82738 |

### Co z tego wynika

**Twierdzenie geometryczne jest bezwarunkowe.** Lean sprawdził obie granice oraz zgodność celu z grafem. Węższy o 29,08% przedział wciąż dopuszcza, że dokładne optimum wynosi 64/3.

Obie pętle obejmują wszystkie trójkąty. Pomijamy część ograniczeń z pozostałych pętli i z rozkładów na więcej niż pięciu punktach. W 3120 numerycznych próbach przesunięcia jednego punktu w przestrzeni euklidesowej żadna wartość nie przekroczyła 64/3. To nie rozstrzyga optymalności.

## 3. Warunkowe zastosowanie do sieci kwantowej

Piętnaście laboratoriów ma przygotować po jednej parze Bella na każdym z 30 połączeń. Każde laboratorium ma czterech sąsiadów. Wspólnym zasobem jest stan GHZ obejmujący wszystkie 15 laboratoriów. Ile takich stanów potrzeba średnio na jedną sieć, gdy przygotowujemy bardzo wiele kopii?

W modelu dokładnej konwersji SLOCC wystarczy dowolnie małe dodatnie prawdopodobieństwo sukcesu. Liczymy koszt udanej gałęzi. Dla n kopii jest to logarytm dwójkowy rangi tensora tych kopii, zaokrąglony w górę. Wynika to z faktu, że k stanów GHZ dostarcza 2^k składników produktowych. W drugą stronę lokalne mapy mogą przypisać każdemu indeksowi czynniki dowolnego rozkładu, a zbędne składniki wyzerować. Koszt powtórzeń po nieudanych próbach może być ogromny.

Bez dodatkowych założeń mamy 20 ≤ τ ≤ 10ω. Maksymalny przekrój ma 20 krawędzi, a dziesięć trójkątów można rozpatrywać oddzielnie. Każdy odpowiada mnożeniu macierzy z wykładnikiem ω. Z τ ≥ 64/3 wynikałoby ω ≥ 32/15 > 2. Samo ω > 2 nie daje w tym rozumowaniu takiego oszacowania.

**Wniosek o węższym przedziale dla kosztu GHZ zależy od wyników zewnętrznych.** Do górnej granicy potrzebne są założenia H1, H5, H6 i H14 z pracy Tomara. Do dolnej potrzebne jest H13, dotyczące mnożenia macierzy prostokątnych. Sama konstrukcja geometryczna dolnego końca nie wystarcza do wykazania kosztu fizycznego.

Przed zgłoszeniem do publikacji pozostają niezależna ocena pierwszeństwa i wybór licencji. Wersja robocza zawiera informację o udziale modelu w przygotowaniu pracy.
