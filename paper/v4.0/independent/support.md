# Independent checks for the pentagon support inequalities

Run from the repository root with Python 3.10 or later.

```text
python -B -X utf8 paper/v4.0/independent/support.py
```

The program reads the published gzip JSON weights and uses the Python standard library. The 060 and 064 files store integer row indices. The program treats their row sequence and coordinate maps as format definitions. It builds affine rows from Appendix D and reuses the independent formulas from `trees_selection.py` for the common geometry. It checks the bounds for the diameter and the best-perimeter cycle, each midpoint split, each row index and each positive rational multiplier. At each leaf it subtracts the weighted rows from the objective and checks the sign of every exact coefficient, including the constant. Every coordinate used in this sign check is nonnegative under the manuscript's hypotheses.

| Input | Tree coverage |
|---|---|
| 060, `wagi.json.gz` | 608 leaves in 48 trees. Three parameter intervals, two height branches and eight witness configurations. |
| 064, `wagi.json.gz` | 1,490 leaves in 32 trees. Two parameter intervals, two height branches and eight witness configurations. This includes the extra type J transfers for the interval beginning at 11/3. |
| 070, `wagi.json.gz` and `cztery.json.gz` | See the [070 scope and method](support_070.md). |

The check assumes the geometric inequalities and reduction to witness configurations proved in the supplements. The auxiliary examples on the limits of the method in 064, Sections 5 and 6, lie outside these weight files.

# Niezależne sprawdzenie nierówności wspierających dla pięciokątów

Uruchom powyższe polecenie z katalogu głównego repozytorium. Użyj Pythona 3.10 lub nowszego.

Program czyta opublikowane wagi z plików JSON skompresowanych przez gzip. Używa biblioteki standardowej Pythona. Pliki 060 i 064 zawierają całkowite indeksy wierszy. Program przyjmuje ich kolejność i mapy współrzędnych jako część formatu. Formy afiniczne odtwarza z dodatku D. Dla wspólnej geometrii korzysta z niezależnych wzorów z `trees_selection.py`. Sprawdza granice dla średnicy i cyklu o największym obwodzie, każde dzielenie przedziału w połowie, indeksy wierszy i dodatnie mnożniki wymierne. W każdym liściu odejmuje od celu ważoną sumę wierszy i sprawdza znak każdego dokładnego współczynnika, w tym stałej. Przy założeniach manuskryptu każda współrzędna w tym rachunku jest nieujemna.

| Dane | Zakres drzew |
|---|---|
| 060, `wagi.json.gz` | 608 liści w 48 drzewach. Trzy przedziały parametru, dwie granice wysokości i osiem układów świadków. |
| 064, `wagi.json.gz` | 1490 liści w 32 drzewach. Dwa przedziały parametru, dwie granice wysokości i osiem układów świadków. Zakres obejmuje dodatkowe przenosiny typu J dla przedziału od 11/3. |
| 070, `wagi.json.gz` i `cztery.json.gz` | Zob. [zakres i metodę 070](support_070.md). |

Sprawdzenie przyjmuje nierówności geometryczne i redukcję do układów świadków z dodatków. Przykłady granic metody z §5 i §6 notatki 064 wykraczają poza zakres plików z wagami.
