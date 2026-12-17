# Wersja 3.0 do recenzji

Przemysław Lepiarz · 17 grudnia 2026

**Wyniki.** Dla grafów krawędziowych grafów sześciennych o oporze dwa otrzymujemy $\Delta=3/2-4/t+o(1/t)$. Dla każdego grafu bez poprawnego kolorowania trzema kolorami, którego krawędzie dzielą się na trójkąty, pokazujemy $\Delta>2/5$. Przy co najmniej 11 trójkątach mamy $\Delta>11/20$.

Liczba $t$ oznacza liczbę trójkątów w podziale. Dla grafu krawędziowego grafu sześciennego $X$ jest to liczba wierzchołków $X$. Deficyt $\Delta$ to różnica między $9t/4$ a największą sumą długości krawędzi w dopuszczalnej pseudometryce ptolemejskiej. Opór $r$ określa, ile co najmniej krawędzi trzeba usunąć z $X$, żeby resztę można było poprawnie pokolorować trzema kolorami.

## Kolejność lektury

1. **[Granica 3/2](../iteration-3/CubicThreshold.pdf)** · [Źródło i dowód komputerowy](../iteration-3/cubic-threshold/) · [Oryginalny ZIP](../iteration-3/CubicThreshold-proof.zip). Szkic z trzeciej iteracji daje granicę dla minimum po grafach sześciennych klasy II. Przy $r\ge3$ deficyt wynosi co najmniej $13/8-O(1/t)$. Dwa egzemplarze PDF, luźny i z ZIP, mają identyczny tekst, ale różne sumy kontrolne. Zachowano oba. W dowodzie twierdzenia 4 dla pustego podziału przyjmujemy od razu $\Delta=\beta=H=0$.
2. **[Pierwsza poprawka do granicy 3/2](cubic/first-order.pdf)** · [TeX](cubic/first-order.tex) · [Weryfikator](cubic/rigidity.py). Dodatek zamyka pytanie o współczynnik przy $1/t$. Dla $r=2$ prawie optymalne tablice mają minimalny deficyt gwiazdy asymptotycznie równy $4/t^2$. Poza ośmioma największymi deficytami suma odchyleń od $4/t^2$ jest rzędu $o(1/t)$. Dla rosnącego oporu $r=o(t)$ dostajemy $\Delta\ge5r/12-O(r^2/t)$.
3. **[Luka ptolemejska dla podziałów na trójkąty](uniform/uniform.pdf)** · [TeX](uniform/uniform.tex) · [Weryfikator](uniform/verify_uniform.py). Dowód przy $t\ge7$ korzysta z nowych nierówności dla sześciu punktów. Przypadek $t\le6$ pochodzi z [Uniform v2, sekcja 5](../v2.0/uniform.pdf). Dołączony test ponownie sprawdza jego część skończoną.

4. **[Ułamkowe pakowanie przeszkód](packing/packing.pdf)** · [TeX](packing/packing.tex). Ważymy minimalne niekolorowalne podrodziny tak, by przez każdy trójkąt przechodziła łączna waga co najwyżej jeden. Dla całkowitego $1\le m=o(t)$ minimum deficytu wśród grafów spójnych z pakowaniem wagi co najmniej $m$ wynosi $3m/4-(1+o(1))m^2/t$. Dla $m=1$ odzyskujemy wynik Grenfella. Dowód obejmuje także rosnące $m$ i daje warunki stabilności.

## Co pozostaje otwarte

Przykład z czterema trójkątami osiąga $11/20$. Aby udowodnić, że to minimum dla całej klasy, pozostały cztery rozmiary. Obecne ścisłe dolne oszacowania wynikają z interpolacji w ostatnim wniosku pracy ogólnej.

| Trójkąty | 7 | 8 | 9 | 10 |
| --- | ---: | ---: | ---: | ---: |
| Deficyt większy niż | 0,40 | 0,4375 | 0,475 | 0,5125 |

[Redukcja do układów minimalnych](small/README.md) ogranicza liczbę przypadków kombinatorycznych. Samo sprawdzenie kolorowań nie daje oszacowania odległości. Nie wyznaczyliśmy też dokładnego optimum dla grafu Petersena.

## Zależności i sprawdzenie

[Grenfell, wersja 1](https://hexagonmath.org/pdf/2612.03155v1) uzyskał dla klasy ogólnej ścisłą granicę dolną $7/20$ przy $t\ge7$ i ograniczył poszukiwanie minimum do $t\le654$. Dla grafów sześciennych klasy II jego oszacowanie dolne dąży do 1. Jego wynik $3/4-1/t+o(1/t)$ dotyczy minimum w szerszej klasie. W dodatku sześciennym podajemy wyprowadzenie współrzędnych oraz rachunek pierwszego rzędu. Dla obu nierówności z jego wzoru (9) przygotowaliśmy [niezależne certyfikaty](matching/). Dowód współczynnika 4 nie używa wzoru (9).

[Geometria asymptotycznego spektrum tensorów OpenAI](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) była punktem wyjścia. Dowody geometryczne nie wymagają hipotez tensorowych. Przeniesienie wyników na wykładnik tensora wymaga dodatkowych założeń opisanych w sekcji 5 szkicu sześciennego według [Tomara v5](https://hexagonmath.org/2612.00226v5).

Uruchom w katalogu głównym repozytorium z Pythonem 3.10 lub nowszym. Wystarcza biblioteka standardowa. Zostaw włączone asercje.

~~~sh
python -B paper/iteration-4/check.py
~~~

| Zakres | Kontrola |
| --- | --- |
| Granica 3/2 | 1944 testy narożników, 2017 tożsamości i 383 473 ewaluacje przez interpolację |
| Poprawka −4/t | 1404 liście i 1701 tożsamości całkowitoliczbowych |
| Opór | 324 dodatkowe testy narożników |
| Potencjały | 272 liście, każdy z 16 dodatnimi minorami głównymi macierzy przeciwnej |
| Dopasowania | 11 liści dla dwóch oszacowań |
| Podziały na najwyżej sześć trójkątów | 89 105 rodzin oznaczonych |

Pliki TeX w tej iteracji kompilowano poleceniem `tectonic -X compile` z nazwą pliku. Model OpenAI opracował argumenty, kod i tekst. Sprawdzenia obejmują część skończoną. Redukcje matematyczne, przejścia graniczne i wnioski wymagają recenzji. Nowe twierdzenia nie mają jeszcze formalizacji w Lean.
