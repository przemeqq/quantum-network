# Independent checks for the pentagon trees

Run from the repository root with Python 3.10 or later.

```text
python -B -X utf8 paper/v4.0/independent/trees.py
```

The checker reads both gzip JSON files directly and uses only the Python standard library. It rebuilds the affine rows from Supplement C, Sections 3, 4 and 7, and Supplement D, Section 6.2. The 043 file stores row numbers. The new checker uses the ordering specified by the original checker as part of the file format. It evaluates the rows and dual remainders with its own code. The geometric inequalities and the reduction to cases require the proofs in the supplements.

| Data | Scope checked |
|---|---|
| 031, `certyfikat.json.gz` | All 184 trees and 2,241 leaves for 4–26 cycles, including 150 leaves in eight trees for nine cycles. The checker validates closed interval splits, mass vectors, applicable rows and positive integer weights. It bounds the exact affine remainder over a box, with the three-site triangle projection, or over a box after adding the non-negative correction. |
| 043, `wagi9.json.gz` | All 24 trees and 9,614 leaves for nine cycles. The checker validates midpoint splits, 267,511 positive integer weights and their row indices. It bounds each exact affine remainder over a box, with the stated change of variables where needed. |

# Niezależne sprawdzenie drzew dla pięciokątów

Uruchom powyższe polecenie z katalogu głównego repozytorium. Użyj Pythona 3.10 lub nowszego.

Program czyta bezpośrednio dwa pliki JSON skompresowane przez gzip. Używa wyłącznie biblioteki standardowej Pythona. Odtwarza formy afiniczne z dodatku C, §3, 4 i 7, oraz dodatku D, §6.2. Plik 043 zawiera numery wierszy. Nowy program używa kolejności wierszy określonej przez pierwotny sprawdzian jako części formatu. Oblicza wiersze i reszty form własnym kodem. Dowody nierówności geometrycznych i sprowadzenie do przypadków są w dodatkach.

| Dane | Zakres sprawdzenia |
|---|---|
| 031, `certyfikat.json.gz` | Wszystkie 184 drzewa i 2 241 liści dla 4–26 cykli, w tym 150 liści w ośmiu drzewach dla dziewięciu cykli. Program sprawdza podziały na przedziały domknięte, wektory mas, dopuszczalność wierszy i dodatnie mnożniki całkowite. Ogranicza dokładną resztę afiniczną na iloczynie przedziałów, przez rzut na trzy punkty albo na iloczynie przedziałów po dodaniu nieujemnej poprawki. |
| 043, `wagi9.json.gz` | Wszystkie 24 drzewa i 9 614 liści dla dziewięciu cykli. Program sprawdza podziały w połowie, 267 511 dodatnich mnożników całkowitych i numery ich wierszy. Ogranicza każdą dokładną resztę afiniczną na iloczynie przedziałów. W razie potrzeby stosuje podaną zamianę zmiennych. |
