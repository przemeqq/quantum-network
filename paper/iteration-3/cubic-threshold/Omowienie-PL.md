# Co daje trzecia iteracja

17 grudnia 2026 · materiał roboczy do sprawdzenia

**Najważniejszy wynik to dokładna granica 3/2 dla grafów liniowych grafów kubicznych klasy II.** W tej klasie Grenfell dostał dolne oszacowanie dążące do 1. Jego dokładny wynik 3/4 dotyczy szerszej klasy grafów z podziałem krawędzi na trójkąty. Oba wyniki mogą być prawdziwe jednocześnie.

## Co mierzymy

W grafie kubicznym X z każdego wierzchołka wychodzą trzy krawędzie. W grafie liniowym każda z tych trójek tworzy trójkąt. Jeśli X ma t wierzchołków, suma obwodów t trójkątów może wynieść najwyżej 9t/4. Deficyt Δ to różnica między tym pułapem a największą sumą dopuszczalną w modelu geometrycznym.

Parametr r mówi, ile co najmniej krawędzi X trzeba usunąć, żeby resztę dało się prawidłowo pokolorować trzema kolorami. Można go też liczyć jako najmniejszą liczbę wierzchołków, przy których kolory się powtarzają. Dla tej klasy r nie może wynosić 1.

| Przypadek | Co daje szkic |
|---|---|
| r = 0 | Znany wynik Δ = 0 |
| r = 2 | Δ dąży do 3/2 od dołu, w tempie rzędu 1/t |
| r ≥ 3 | Δ wynosi co najmniej 13/8 minus składnik rzędu 1/t |
| Dowolne r | 0,30r ≤ Δ ≤ 0,75r, z poprawkami w twierdzeniu 4 |

Dla t ≥ 5400 i r > 0 próg 3/2 rozróżnia dokładnie r = 2 od r ≥ 3. Liczba 5400 wystarcza do dowodu. Rzeczywisty próg może leżeć niżej. W szczególnym przypadku r = 2 i wymogu istnienia dowolnej trójki punktów o obwodzie 9/4 minimum wynosi dokładnie 3/2 już przy skończonym t.

## Skąd bierze się poprawa

Grenfell przypisuje krawędziom trzy współrzędne. Najmniejsza współrzędna wyznacza kolor. Kiedy dwa kolory się powtarzają, koszt można rozłożyć na kilka sąsiednich trójkątów. W szkicu dowodzimy, że wystarczy najwyżej dziewięć trójkątów. Dla każdej dopuszczalnej sytuacji lokalnej program albo znajduje poprawne przemalowanie, albo sprawdza tożsamość wielomianową, która wymusza odpowiednio wysoką stratę. Dowód działa dla dowolnej liczby wierzchołków.

Drugi argument korzysta z grafu konfliktów między lokalnymi kolorowaniami. Ułamkowe pokrycie wierzchołkowe pozwala zsumować również konflikty, które częściowo na siebie zachodzą. To daje przedział zależny od r oraz oszacowanie Δ ≥ 27β/350 dla dowolnego podziału na trójkąty, gdzie β oznacza minimalną liczbę trójkątów z powtórzonym kolorem.

## Co zostało otwarte

- Uniwersalne 11/20 dla wszystkich grafów z podziałem na trójkąty.
- Dokładny współczynnik przy 1/t dla klasy kubicznej. Konstrukcja daje 3/2 − 4/(t+2) jako ograniczenie z góry.
- Optymalność 13/8 dla r ≥ 3. Dla grafu Petersena pozostaje dotychczasowe oszacowanie Grenfella.
- Recenzja argumentów matematycznych i formalizacja w Lean. Skrypty sprawdzają część skończoną. Nie weryfikują całego rozumowania ani cytowanych prac.

**Znaczenie dla sieci kwantowej.** Wynik geometryczny nie wymaga hipotez o tensorach. Przeniesienie dwustronnego oszacowania na wykładnik rangi asymptotycznej wymaga hipotez Tomara v5 wskazanych w sekcji 5. Koszt dla konkretnej sieci Petersena pozostaje nieznany.

## Źródła porównania

- [Mack Grenfell, The limiting Ptolemaic gap for triangle decompositions](https://hexagonmath.org/2612.03155v1)
- [Tejasvi Singh Tomar, Euclidean prices for tensors and graphs, v5](https://hexagonmath.org/2612.00226v5)
- [Przemysław Lepiarz, Uniform v2](https://hexagonmath.org/2612.01641v2) i [Cubic v1](https://hexagonmath.org/2612.02049v1)

