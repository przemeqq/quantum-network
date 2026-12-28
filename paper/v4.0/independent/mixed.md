# Independent check of the mixed-range certificates in Paper II

Run the check from the repository root with Python 3.10 or later.

```text
python -B -X utf8 paper/v4.0/independent/mixed.py
```

The program reads `072-dowolne-wagi/certyfikat.json`. It reconstructs the 216 cases and the lists of forms from the manuscript. It checks the denominator, indices and sign of each entry. It then verifies all 14,796 terms in the 216 polynomial identities for `wc:local`.

For each identity, the difference between the two sides is quadratic in the ten distances and linear in the six independent symbols `Z`. The program evaluates both sides at 72 integer points. The origin fixes the constant. The points `e_i` and `2e_i` determine the linear and square coefficients in each distance. The points `e_i + e_j` determine the cross terms. One unit point for each `Z` determines its coefficient. This set of evaluations proves polynomial equality. The manuscript gives the geometric justification for the non-negative forms and the case coverage.

For the triangle side bound in `weights:mixed-defects`, the program evaluates the degree-15 polynomial after the change of variable and removal of denominators at 16 consecutive integers. It uses forward differences and exact rational arithmetic to recover the ordinary coefficients. All 16 are positive integers. The smallest is 460,800. The program uses only the Python standard library.

# Niezależne sprawdzenie certyfikatów dla zakresu mieszanego w pracy II

Uruchom sprawdzenie z głównego katalogu repozytorium. Użyj Pythona 3.10 lub nowszego.

```text
python -B -X utf8 paper/v4.0/independent/mixed.py
```

Program odczytuje `072-dowolne-wagi/certyfikat.json`. Odtwarza 216 przypadków i listy form z manuskryptu. Sprawdza mianownik, indeksy i znak każdego wpisu. Następnie sprawdza wszystkie 14 796 składników w 216 tożsamościach wielomianowych dla `wc:local`.

W każdej tożsamości różnica stron jest wielomianem stopnia co najwyżej dwa w dziesięciu odległościach i jest liniowa w sześciu niezależnych symbolach `Z`. Program oblicza obie strony w 72 punktach o współrzędnych całkowitych. Punkt zerowy wyznacza wyraz wolny. Punkty `e_i` i `2e_i` wyznaczają współczynniki wyrazu liniowego i kwadratu każdej odległości. Punkty `e_i + e_j` wyznaczają współczynniki iloczynów różnych odległości. Punkt jednostkowy każdego `Z` wyznacza jego współczynnik. Te wartości dowodzą równości wielomianów. Manuskrypt uzasadnia nieujemność form i pełne pokrycie przypadków.

Dla granicy wady boku trójkąta w `weights:mixed-defects` program oblicza wartości wielomianu stopnia 15 w 16 kolejnych liczbach całkowitych. Używa wielomianu po podstawieniu i usunięciu mianowników. Odtwarza współczynniki w bazie potęg za pomocą różnic skończonych i dokładnej arytmetyki wymiernej. Wszystkie 16 współczynników to dodatnie liczby całkowite. Najmniejszy wynosi 460 800. Program korzysta tylko z biblioteki standardowej Pythona.
