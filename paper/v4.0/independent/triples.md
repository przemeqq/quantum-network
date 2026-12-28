# Independent triple checks / Niezależne sprawdzenie trójek

## English

Run from the repository root with Python 3.10 or later.

```sh
python -B -X utf8 paper/v4.0/independent/triples.py
```

- **085, Supplement F, small parameter.** [The script](triples_small.py) checks the rational constants and grid bounds from the written proof. It computes the minima of the two assigned-site quadratics on the full interval and evaluates the symmetric length bounds on sorted grid vertices.
- **086, Supplement F, large parameter.** [The script](triples.py) builds the 12 configurations from the [catalogue](../en/pairs-large.tex) and reads the [compressed tree data](../data/086-piec-duze-a/trojki.json.gz). It checks the parameter intervals, both sides of each split, the conditions on each row, and exact rational residuals. It proves strict negativity by maximising the residual over a product of intervals at 208 leaves. At 49 leaves it checks the projection error budget and evaluates the residual at all vertices of the projected domain. It also checks that each configuration has a cycle disjoint from the special set used in the equality argument. The checker covers 25 trees and 257 leaves.
- The written proof supplies the geometric and analytic reductions, the completeness of the catalogue, and the distance bound for the projection. These steps and the full equality classification remain for review. The only input read from the original verification package is the compressed tree data.

## Polski

Polecenie uruchom w katalogu głównym repozytorium. Użyj Pythona 3.10 lub nowszego.

```sh
python -B -X utf8 paper/v4.0/independent/triples.py
```

- **085, dodatek F, mały parametr.** [Program](triples_small.py) sprawdza stałe wymierne i ograniczenia na siatce z dowodu. Oblicza minima dwóch funkcji kwadratowych dla przypisanego punktu na całym przedziale. Symetryczne ograniczenia długości sprawdza w uporządkowanych narożnikach siatki.
- **086, dodatek F, duży parametr.** [Program](triples.py) odtwarza 12 konfiguracji z [katalogu](../pl/pairs-large.tex) i odczytuje [dane drzew](../data/086-piec-duze-a/trojki.json.gz). Sprawdza przedziały parametru, obie gałęzie każdego podziału, warunki użycia wierszy i reszty na dokładnych ułamkach. W 208 liściach oblicza maksimum reszty na iloczynie przedziałów i potwierdza, że jest ujemne. W 49 liściach sprawdza dopuszczalny błąd projekcji i wartość reszty we wszystkich wierzchołkach obszaru po projekcji. Sprawdza też, czy w każdej konfiguracji istnieje cykl rozłączny z wyróżnionym zbiorem użytym w dowodzie równości. Łącznie sprawdza 25 drzew i 257 liści.
- Dowód pisemny podaje redukcje geometryczne i analityczne, uzasadnia kompletność katalogu i ogranicza zmianę odległości przy projekcji. Te kroki i pełna klasyfikacja równości wymagają recenzji. Z pierwotnego pakietu weryfikacyjnego program odczytuje wyłącznie dane drzew.
