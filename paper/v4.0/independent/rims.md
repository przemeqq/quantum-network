# Independent rim, path and weight checks

Run `python -B -X utf8 paper/v4.0/independent/rims.py` from the repository root with Python 3.10 or later. The program uses only the standard library.

| Certificate | Independently checked |
| --- | --- |
| 023 | All seven rows in `weights.txt` and both endpoint values of `L` for each row. The program evaluates the inequalities on the nine coordinate vectors and checks the total weight costs. |
| 035 | The diameter subdivisions, exclusion rules and 9,981 terminal boxes for all 132 rim pairs. The global inequalities use exact maxima of quadratics. |
| 040 | The diameter subdivisions, exclusion rules and 16,748 terminal boxes for all eight internal path pairs. The global inequalities use the maximum of each affine gap on the box. |

The local checks use exact fractions on the equal subdivisions encoded by the certificate words. The program uses the published certificate data directly. It runs without loading or executing the original checkers. These calculations use the inequalities derived in the appendix. The geometry reductions, the extension from endpoint tests to the continuous ranges, and the other scalar checks in 023 are outside this verifier's scope.

# Niezależne sprawdzenie obręczy, ścieżek i wag

Uruchom `python -B -X utf8 paper/v4.0/independent/rims.py` z katalogu głównego repozytorium. Użyj Pythona 3.10 lub nowszego. Program korzysta z biblioteki standardowej.

| Certyfikat | Zakres niezależnego sprawdzenia |
| --- | --- |
| 023 | Wszystkie siedem wierszy w `weights.txt` i obie wartości brzegowe `L` dla każdego wiersza. Program sprawdza nierówności na dziewięciu wektorach jednostkowych oraz sumy kosztów wag. |
| 035 | Podziały zakresów średnic, warunki wykluczenia i 9981 pól końcowych dla wszystkich 132 par obręczy. Sprawdzenie nierówności globalnych korzysta z dokładnych maksimów funkcji kwadratowych. |
| 040 | Podziały zakresów średnic, warunki wykluczenia i 16 748 pól końcowych dla wszystkich ośmiu par ścieżek wewnętrznych. Sprawdzenie nierówności globalnych korzysta z maksimum każdej różnicy funkcji afinicznych na polu. |

Sprawdzenia lokalne używają dokładnych ułamków na równych podprzedziałach wyznaczonych przez słowa certyfikatu. Program korzysta bezpośrednio z opublikowanych danych certyfikatów i działa bez ładowania i wykonywania pierwotnych sprawdzianów. Obliczenia korzystają z nierówności wyprowadzonych w dodatku. Redukcje geometryczne, przejście od testów na końcach do nierówności w całych przedziałach i pozostałe sprawdzenia stałych z 023 są poza zakresem programu.
