# Ile traci graf, którego nie da się pokolorować trzema kolorami?

> **[Wersja 3.0 do recenzji](paper/iteration-4/README.md)** · Nowe dowody i certyfikaty. Dla uniwersalnego 11/20 pozostają podziały na 7–10 trójkątów. Poniższy opis wydania 2.0 zachowuje stan z 13 grudnia.

**Przemysław Lepiarz · Wersja 2.0 · 13 grudnia 2026**

**Czy AI potrafi zastosować nową matematykę do znanego problemu otwartego?** Chcieliśmy też sprawdzić, ile czasu zajmie znalezienie zastosowania, weryfikacja wyniku i jego poprawienie. W [tym eksperymencie](#jak-przebiegał-eksperyment) dwie iteracje zajęły **około doby**. Autor szacuje swój łączny czas pracy na **mniej niż osiem godzin**.

## Prace według wydania

| Wydanie repozytorium | Praca | Pliki | Hexagon |
| --- | --- | --- | --- |
| **3.0 RC** | **Cubic** · granica 3/2 | [PDF](paper/iteration-3/CubicThreshold.pdf) · [TeX](paper/iteration-3/cubic-threshold/CubicThreshold.tex) | Do recenzji |
| **3.0 RC** | **Cubic** · poprawka −4/t i stabilność | [PDF](paper/iteration-4/cubic/first-order.pdf) · [TeX](paper/iteration-4/cubic/first-order.tex) | Do recenzji |
| **3.0 RC** | **Pakowanie przeszkód** · ostra poprawka dla rosnącej wagi | [PDF](paper/iteration-4/packing/packing.pdf) · [TeX](paper/iteration-4/packing/packing.tex) | Do recenzji |
| **3.0 RC** | **Uniform** · ponad 2/5, ponad 11/20 dla t ≥ 11 | [PDF](paper/iteration-4/uniform/uniform.pdf) · [TeX](paper/iteration-4/uniform/uniform.tex) | Do recenzji |
| **2.0** | **Uniform** · odstęp 3/10 | [PDF](paper/v2.0/uniform.pdf) · [TeX](paper/v2.0/uniform.tex) | [2612.01641v2](https://hexagonmath.org/2612.01641v2) |
| **2.0** | **Cubic** · grafy sześcienne klasy drugiej, w tym Petersen | [PDF](paper/v2.0/cubic.pdf) · [TeX](paper/v2.0/cubic.tex) | [2612.02049v1](https://hexagonmath.org/2612.02049v1) |
| **1.0** | **Uniform** · odstęp 5/32 | [PDF](paper/uniform.pdf) · [TeX](paper/uniform.tex) | [2612.01641v1](https://hexagonmath.org/2612.01641v1) |
| **1.0** | **Petersen** · przypadek szczególny | [PDF](paper/petersen.pdf) · [TeX](paper/petersen.tex) | — |

Hexagon numeruje wersje każdej pracy osobno. Wydanie 2.0 repozytorium zawiera drugą wersję pracy *Uniform* i pierwszą wersję pracy *Cubic*.

Obie prace z pierwszego wydania pozostały pod dotychczasowymi adresami. Dostępne są też [dowody w Lean dla v1.0](https://github.com/przemeqq/quantum-network/tree/v1.0) i [aktualne dowody](QuantumNetwork.lean).

## Jak przebiegał eksperyment

Zaczęliśmy od [pracy OpenAI o geometrii asymptotycznego spektrum tensorów](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf). Poprosiliśmy model, żeby zbadał pięć otwartych problemów fizyki, w tym co najmniej dwa kwantowe. Liczyło się to, czy argument wytrzyma weryfikację. Wykrycie błędu też byłoby wartościowym wynikiem eksperymentu.

### Jak sieć kwantowa stała się problemem geometrycznym

Nazwa `quantum-network` pochodzi od sieci **15 laboratoriów**. Wyobraźmy sobie, że mają one zapas wspólnych stanów kwantowych GHZ. Każdy taki stan obejmuje wszystkie laboratoria. Na każdym z **30 połączeń** laboratoria chcą uzyskać niezależną parę splątanych kubitów, czyli parę Bella. Gdy przygotowują wiele kopii sieci, ile stanów GHZ potrzeba w przeliczeniu na jedną kopię? W [pierwszej pracy o grafie Petersena, §5](paper/petersen.pdf) dopuszczamy stochastyczne operacje lokalne i komunikację klasyczną (SLOCC). W razie sukcesu wynik ma być dokładny, ale prawdopodobieństwo sukcesu może być dowolnie małe, byle dodatnie.

Graf Petersena ma 10 wierzchołków i 15 krawędzi. Każda krawędź odpowiada jednemu laboratorium. Dwa laboratoria mają współdzielić parę Bella, jeśli ich krawędzie mają wspólny koniec. Tak powstaje **graf krawędziowy Petersena**. W każdym z dziesięciu wierzchołków oryginalnego grafu spotykają się trzy krawędzie, więc odpowiadające im laboratoria tworzą trójkąt.

Nowa geometria pozwala przedstawić cenę połączenia jako odległość. Ile tracimy w sumie, gdy próbujemy jednocześnie zmaksymalizować obwody wszystkich dziesięciu trójkątów? Tak doszliśmy do [otwartego pytania Tomara o tensory grafowe, §10.2](https://hexagonmath.org/pdf/2612.00226v4#page=51). Oszacowania geometryczne są bezwarunkowe. Przeniesienie ich na koszt kwantowy wymaga [dodatkowych założeń](#związek-z-pytaniem-tomara). Dokładny koszt pozostaje nieznany.

### Ile czasu zajęły dwie iteracje

Autor wyznaczył cel, poprosił o formalną weryfikację, sprawdził część pracy i zlecił próbę poprawienia wyniku. Model OpenAI opracował argumenty matematyczne, napisał dowody w Lean i skrypty weryfikacyjne oraz przygotował teksty prac. [Opis weryfikacji](#co-zweryfikowaliśmy) pokazuje, które kroki sprawdził Lean, a które opierają się na dokładnych obliczeniach lub dowodach pisemnych.

| Data i godzina (UTC, 2026) | Etap udokumentowany w repozytorium |
| --- | --- |
| 12 grudnia, 21:03:40 | [Pierwszy commit](https://github.com/przemeqq/quantum-network/commit/9960c0b542ce72a45b830a5c9749763d65530420) około pół godziny po pierwszym pytaniu. |
| 12 grudnia, 22:02:20 | [Dowody v1](https://github.com/przemeqq/quantum-network/commit/2c686b272331cb1ab305bff98df5694bcd5cd6cc) dla przypadku Petersena i ogólnego odstępu $5/32$. |
| 13 grudnia, 08:46:49 | [Wydanie v1.0](https://github.com/przemeqq/quantum-network/commit/70e8455fd1295a32c363d7a3528595ddbd90508e) po przeglądzie obu prac. |
| 13 grudnia, 20:20:35 | [Dowody v2](https://github.com/przemeqq/quantum-network/commit/aca2ca4e71c97e500e9a80ca9b4014bca3c677c6) dla ogólnego odstępu $3/10$ oraz mocniejszego wyniku $11/20$ dla grafów krawędziowych grafów sześciennych klasy drugiej. |
| 13 grudnia, 21:18:10 | [Wydanie v2.0](https://github.com/przemeqq/quantum-network/commit/1e1d10b3d96d9ca880930785f76e32a44624fdf7) z obiema poprawionymi pracami, **24 godz. 14 min** od pierwszego commitu. |

Pierwsza iteracja zajęła kilka godzin aktywnej pracy wieczorem i następnego ranka. Autor szacuje, że poświęcił **około 4 godzin na v1** i **łącznie mniej niż 8 godzin na v1 i v2**. Czas od pierwszego commitu do wydania v2.0 obejmuje nocną przerwę. Do tego czasu nie wliczamy późniejszej moderacji na Hexagonie.

W v1 śledziliśmy kolory wzdłuż cykli. W v2 porównaliśmy każdy trójkąt z jednym trójkątem odniesienia. Między wydaniami minęło **12 godzin i 31 minut**. W tym czasie udało się opracować i sprawdzić nowy argument, który zwiększył gwarantowany odstęp o **92%**.

## Co się zmieniło

| Pytanie | Wersja 1.0 | Wersja 2.0 |
| --- | ---: | ---: |
| Jak duży odstęp gwarantujemy dla dowolnego rozkładu na trójkąty bez poprawnego kolorowania trzema kolorami? | 5/32 | **3/10** |
| Gdzie leży najlepsza możliwa stała ogólna c∗? | [5/32, 7/6] | **[3/10, 11/20]** |
| Jaki odstęp ma graf krawędziowy Λ(X), gdy X jest sześcienny i klasy drugiej? | 5/32 | **11/20** |
| Ile wynosi κₚ(Λ(P)) dla grafu Petersena P? | [64/3, 1241/56] | **[64/3, 439/20]** |

Pierwsza gwarancja wzrosła o 92%. Przedział dla c∗ ma teraz szerokość 1/4. Przedział dla Petersena zwęził się o 25,5%.

## Skąd bierze się odstęp

Dzielimy krawędzie skończonego grafu prostego na trójkąty. Każda krawędź należy do dokładnie jednego z wybranych trójkątów. Wierzchołkom przypisujemy punkty, które mogą się pokrywać. Odległości muszą spełniać nierówność Ptolemeusza i warunek na ważoną sumę odległości opisany w pierwszej pracy.

Każdy trójkąt może mieć obwód najwyżej 9/4. Jeśli jest ich t, suma obwodów może więc wynosić najwyżej 9t/4. Przez κₚ oznaczamy supremum tej sumy po wszystkich dopuszczalnych odległościach. Odstęp to różnica 9t/4 − κₚ.

Przy poprawnym kolorowaniu trzema kolorami wystarczą trzy punkty w równych odległościach 3/4. Każdy trójkąt wykorzystuje wszystkie trzy kolory i osiąga maksymalny obwód. Pytanie brzmi, ile musimy stracić, kiedy takie kolorowanie jest niemożliwe.

## Jeden trójkąt odniesienia

Wybieramy trójkąt o największym obwodzie. Każdy pozostały dopasowujemy do niego, wybierając spośród sześciu przyporządkowań to o najmniejszej sumie odległości. W ten sposób każdy trójkąt dostaje własne trzy kolory.

Jeżeli grafu nie można pokolorować trzema kolorami, pewien wspólny wierzchołek dostanie od dwóch trójkątów różne kolory. W nierównościach dla tych trójkątów pewien składnik ma tę samą wartość z przeciwnym znakiem. Po dodaniu nierówności znika. Po uwzględnieniu pozostałych trójkątów otrzymujemy 3/10 dla t ≥ 7. Mniejsze rozkłady dają nawet 11/20.

Wynik 11/20 jest ostry w każdym z trzech przypadków, gdy graf zawiera klikę czterowierzchołkową, gdy ma co najwyżej sześć trójkątów w rozkładzie lub gdy ograniczamy się do najwyżej sześciu różnych punktów metrycznych. Ten sam graf na siedmiu wierzchołkach z czterema trójkątami osiąga we wszystkich trzech przypadkach 9 − 169/20 = 11/20.

## Dlaczego grafy sześcienne dają więcej

W grafie sześciennym X z każdego wierzchołka wychodzą trzy krawędzie. Stają się one trzema wierzchołkami jednego trójkąta w grafie krawędziowym Λ(X). Gdy krawędzi X nie można poprawnie pokolorować trzema kolorami, lemat parzystości wymusza co najmniej dwa konflikty o rozłącznych końcach.

Dla grafu X na t wierzchołkach daje to odstęp co najmniej **min{(t+34)/80, 3/5}**.

- Dla t ≥ 12 dostajemy co najmniej 23/40, a dla t ≥ 14 co najmniej 3/5.
- Przy obecności mostu mamy co najmniej 3/5. Przy 10 wierzchołkach jest to co najmniej 11/10, a przy 12 co najmniej 17/20.
- Dla Petersena mamy teraz 45/2 − 11/20 = 439/20, czyli 21,95 jako górną granicę. Szerokość przedziału wynosi 37/60. Tylko dla Petersena nie wiemy jeszcze, czy odstęp sięga 23/40.
- Aby zagwarantować 3/5 dla całej klasy, trzeba jeszcze rozstrzygnąć przypadki 10 i 12 wierzchołków bez mostu.

## Co zweryfikowaliśmy

Lean sprawdza pełny przedział dla Petersena, obie nierówności lokalne, ogólny wynik 3/10 od siedmiu trójkątów, lemat parzystości oraz oszacowanie dla grafów sześciennych od dziesięciu wierzchołków w zapisie za pomocą trójek incydentnych krawędzi. Obejmuje też przykład na siedmiu wierzchołkach i certyfikat dla pięciowierzchołkowej strony mostu.

Przejście od grafu do trójek, klasyfikacja małych grafów sześciennych i rozcięcie mostu są opisane w pracy. Dla małych rozkładów i małych przestrzeni metrycznych część dowodu opiera się na dokładnym sprawdzeniu w Pythonie. [Opis weryfikacji](README.md#verification-scope) i [zapis obliczeń](verification/build.txt) podają szczegóły.

## Związek z pytaniem Tomara

[Tomar w §10.2](https://hexagonmath.org/pdf/2612.00226v4#page=51) pyta o najlepszą stałą dla wykładnika tensorowego τ. Przy założeniach (H1), (H5), (H6) i (H14) nasze ograniczenia górne dla κₚ przenoszą się na τ. Wtedy gwarantowany odstęp dla grafów sześciennych klasy drugiej rośnie z 10⁻⁶ do 11/20. Dolna granica 64/3 dla τ w przypadku Petersena korzysta osobno z (H13). Już dla macierzy kwadratowych z tej hipotezy wynika ω ≥ 9/4 > 2. Dolna granica 64/3 dla κₚ jest bezwarunkowa. Dokładna wartość τ i najlepsza stała pozostają otwarte.

[Wydanie 2.0 na Zenodo](https://doi.org/10.5281/zenodo.25166748) · [Wydanie 1.0 na Zenodo](https://doi.org/10.5281/zenodo.25150237) · [Historia szkiców](https://github.com/przemeqq/quantum-network/tree/65f39e7ecb317e89fc4d61630448254420739795/paper)
