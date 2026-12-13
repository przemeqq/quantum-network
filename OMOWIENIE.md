# Ile traci graf, którego nie da się pokolorować trzema kolorami?

**Przemysław Lepiarz · Wersja 2.0 · 13 grudnia 2026**

| Wersja | Wynik ogólny | Grafy krawędziowe |
| --- | --- | --- |
| **2.0** | [Odstęp 3/10 (PDF)](paper/v2.0/uniform.pdf) | [Grafy sześcienne klasy drugiej, w tym Petersen (PDF)](paper/v2.0/cubic.pdf) |
| **1.0** | [Odstęp 5/32 (PDF)](paper/uniform.pdf) | [Przypadek Petersena (PDF)](paper/petersen.pdf) |

Obie prace z pierwszego wydania pozostały pod dotychczasowymi adresami. Dostępne są też [dowody w Lean dla v1.0](https://github.com/przemeqq/quantum-network/tree/v1.0) i [aktualne dowody](QuantumNetwork.lean).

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

[Wydanie 2.0 na Zenodo](https://doi.org/10.5281/zenodo.25166748) · [Wydanie 1.0 na Zenodo](https://doi.org/10.5281/zenodo.25150237) · [Pierwsza wersja pracy ogólnej na Hexagonie](https://hexagonmath.org/pdf/2612.01641v1) · [Historia szkiców](https://github.com/przemeqq/quantum-network/tree/65f39e7ecb317e89fc4d61630448254420739795/paper)
