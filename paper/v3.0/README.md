# Wersja 3.0 do recenzji

Przemysław Lepiarz · 17 grudnia 2026

**Minimum wynosi $11/20$.** Rozpatrujemy grafy, których krawędzie można podzielić na trójkąty i których nie da się poprawnie pokolorować trzema kolorami. Każdy taki graf ma $\Delta\ge11/20$. Przykład z czterema trójkątami osiąga równość. Dla $t\ge7$ mamy $\Delta>11/20$.

Liczba $t$ oznacza liczbę trójkątów w podziale. Dla grafu krawędziowego grafu sześciennego $X$ jest to liczba wierzchołków $X$. Deficyt $\Delta$ to różnica między $9t/4$ a największą sumą długości krawędzi w dopuszczalnej pseudometryce ptolemejskiej. Opór $r$ określa, ile co najmniej krawędzi trzeba usunąć z $X$, żeby resztę można było poprawnie pokolorować trzema kolorami.

## Trzy prace do recenzji

1. **[Ostra granica ogólna](uniform/uniform.pdf)** · [TeX](uniform/uniform.tex) · [Ścieżka](uniform/verify_transport.py) · [Konflikt](uniform/verify_conflict.py). Jeśli $t\ge7$, to dla każdej dopuszczalnej pseudometryki suma deficytów spełnia $B>11/20+\max\{\lceil t/2\rceil-4,t-11\}s$, gdzie $s$ jest najmniejszym deficytem trójkąta. Dla $t\le6$ korzystamy z [Uniform v2, sekcje 4 i 5](../v2.0/uniform.pdf). Dołączony test ponownie sprawdza jego część skończoną.
2. **[Granica 3/2 i poprawka −4/t](cubic/CubicThreshold.pdf)** · [Część I](cubic/CubicThreshold.tex) · [Część II](cubic/first-order.tex) · [Weryfikacja](cubic/README.md). Część I wyznacza granicę dla grafów krawędziowych grafów sześciennych klasy II. Przy $r\ge3$ deficyt wynosi co najmniej $13/8-O(1/t)$. Część II wyznacza pierwszą poprawkę dla $r=2$. Wtedy w prawie optymalnych tablicach najmniejszy deficyt gwiazdy jest asymptotycznie równy $4/t^2$. Poza ośmioma największymi deficytami suma odchyleń od $4/t^2$ jest rzędu $o(1/t)$. Dla rosnącego oporu $r=o(t)$ dostajemy $\Delta\ge5r/12-O(r^2/t)$.
3. **[Ułamkowe pakowanie przeszkód](packing/packing.pdf)** · [TeX](packing/packing.tex) · [Test przykładów](packing/check_examples.py). Ważymy minimalne niekolorowalne podrodziny tak, by przez każdy trójkąt przechodziła łączna waga co najwyżej jeden. Dla optymalnej wagi $\nu$ otrzymujemy $\Delta\ge11\nu/20$. Nierówność jest ostra dla $t>6\nu$. Dla całkowitego $1\le m=o(t)$ minimum deficytu wśród grafów spójnych z pakowaniem wagi co najmniej $m$ wynosi $3m/4-(1+o(1))m^2/t$. Dla $m=1$ odzyskujemy wynik Grenfella. Dowód obejmuje także rosnące $m$ i daje warunki stabilności.

## Jak zamknęliśmy przypadki 7–10

Samo badanie trzech trójkątów konfliktu nie wystarczało. Dla 7, 8 i 9 trójek znaleźliśmy [dokładne przykłady](uniform/verify_ranges.py), które blokują tę metodę przy rozstępie odległości do trójkąta odniesienia równym odpowiednio 0,15602, 0,09028 i 0,05299. Poprzedni argument obejmował tylko rozstęp do 0,004.

W minimalnym układzie idziemy najkrótszą ścieżką od trójkąta odniesienia $R$ do konfliktu. Koszt dojścia do wierzchołka $z$ kontroluje funkcja $G_R(z)=\max\{s,d(z,R)/2-s-1/10000\}$, gdzie $d(z,R)$ to odległość do najbliższego wierzchołka $R$. Rachunek zależy od tego, czy ścieżka kończy się w trójkącie z konfliktem, czy w jednym z dwóch trójkątów bocznych. Nie nakładamy ograniczeń na rozstęp.

## Co wiemy o minimum dla konkretnego rozmiaru

| Trójkąty | 7 | 8 | 9 | 10 |
| --- | ---: | ---: | ---: | ---: |
| Klasy minimalne | 10 | 44 | 175 | 1073 |
| Dolna granica, nierówność ostra | 11/20 | 11/20 | 11/20 | 11/20 |
| Górna granica, osiągnięta na trzech punktach | 5/8 | 23/36 | 13/20 | 29/44 |

[Weryfikator](small/verify_upper.py) znajduje konstrukcję dla każdej z [1302 klas](small/README.md). [Druga enumeracja](independent/README.md) potwierdziła katalog. Dla każdej z tych klas ostatni wiersz podaje dokładne minimum przy najwyżej pięciu punktach po utożsamieniu odległości zerowej. [Dowód dla pięciu punktów](uniform/five-sites.tex) wymaga spójnego grafu przecięć i używa [44 tożsamości](uniform/verify_five.py). Dokładne minima dla każdego z tych rozmiarów przy dowolnej liczbie punktów pozostają otwarte. Nie wyznaczyliśmy też dokładnego optimum dla grafu Petersena.

## Zależności i sprawdzenie

[Grenfell, wersja 1](https://hexagonmath.org/pdf/2612.03155v1) uzyskał dla klasy ogólnej ścisłą granicę dolną $7/20$ przy $t\ge7$ i ograniczył poszukiwanie minimum do $t\le654$. Dla grafów sześciennych klasy II jego oszacowanie dolne dąży do 1. Jego wynik $3/4-1/t+o(1/t)$ dotyczy minimum w szerszej klasie. W części II pracy o granicy 3/2 podajemy wyprowadzenie współrzędnych oraz rachunek pierwszego rzędu. Dla obu nierówności z jego wzoru (9) przygotowaliśmy [niezależne certyfikaty](matching/). Dowód współczynnika 4 nie używa wzoru (9).

[Geometria asymptotycznego spektrum tensorów OpenAI](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) była punktem wyjścia. Dowody geometryczne nie wymagają hipotez tensorowych. Przeniesienie wyników na wykładnik tensora wymaga dodatkowych założeń opisanych w sekcji 5 części I według [Tomara v5](https://hexagonmath.org/2612.00226v5).

Uruchom w katalogu głównym repozytorium z Pythonem 3.10 lub nowszym. Wystarcza biblioteka standardowa. Zostaw włączone asercje.

~~~sh
python -B paper/v3.0/check.py
~~~

[Drugi weryfikator](uniform/crosscheck_sharp.py) osobno odtwarza wielomiany z tabeli współczynników i sprawdza minory w odwrotnej kolejności. Obejmuje wszystkie dziewięć nierówności konfliktu, lemat o ścieżce i oszacowanie z czynnikiem $t-11$. Nie importuje kodu pierwszego weryfikatora. Oba programy sprawdzają te same certyfikaty. Pełny test uruchamia je kolejno.

| Zakres | Kontrola |
| --- | --- |
| Granica 3/2 | 1944 testy narożników, 2017 tożsamości i 383 473 ewaluacje przez interpolację |
| Poprawka −4/t | 1404 liście i 1701 tożsamości całkowitoliczbowych |
| Opór | 324 dodatkowe testy narożników |
| Ścieżka do konfliktu | 23 liście dla przejścia i 2780 dla dziewięciu nierówności lokalnych, po 16 dodatnich minorów |
| Dodatki | 272 liście dla potencjałów z dodatku A, sześć przykładów blokujących poprzednią metodę i trzy granice rozstępu |
| Małe obrazy | 1024 zbiory typów trójek, 44 tożsamości i 1302 przykłady na trzech punktach |
| Ścieżka między trójkątami | [Weryfikator](uniform/verify_path.py) sprawdza 168 składników i 22 minory |
| Dopasowania | 11 liści dla dwóch oszacowań |
| Podziały na najwyżej sześć trójkątów | 89 105 rodzin oznaczonych |
| Pakowanie | 64 przykłady z czteroklikami i 99 grafów sześciennych, dokładne wartości funkcji celu |
| Klasy minimalne | Brak poprawnego kolorowania trzema kolorami i minimalność wszystkich reprezentantów dla 4–10 trójek |

Pliki TeX w tej iteracji kompilowano poleceniem `tectonic -X compile` z nazwą pliku. Model OpenAI opracował argumenty, kod i tekst. Sprawdzenia obejmują część skończoną. Redukcje matematyczne, przejścia graniczne i wnioski wymagają recenzji. Pełna formalizacja nowych twierdzeń w Lean pozostaje otwarta.

### Zakres formalizacji

[Potential.lean](../../QuantumNetwork/Potential.lean) zapisuje część kombinatoryczną i sumowanie dla wcześniejszych potencjałów z dodatku A. Moduł wyprowadza istnienie trzech różnych trójkątów konfliktu, definiuje oba potencjały i dowodzi oszacowania punktowego oraz interpolacji **przy założeniu nierówności lokalnych**. Nierówności lokalne sprawdza Python na liczbach całkowitych. Nowy dowód ścieżkowy oraz weryfikacja lokalnych nierówności i dowód osiągania minimum nie są jeszcze sformalizowane w Lean. Moduł można sprawdzić poleceniem `lake build QuantumNetwork.Potential` w katalogu głównym repozytorium.

## Historia

[Oryginalny PDF, omówienie i ZIP](https://github.com/przemeqq/quantum-network/tree/a7a7850829119a9df818eceb370bdbaeaef29bb6/paper/iteration-3) zachowano w pierwszym commicie gałęzi. [Polskie szkice](https://github.com/przemeqq/quantum-network/tree/7c99725191ada51629f355677efc4e934cb67244/paper/iteration-4) poprzedzają scalenie części I i II oraz rozwinięcie sekcji 8 pracy ogólnej. Aktualnym punktem odniesienia są trzy angielskie teksty w tym katalogu.
