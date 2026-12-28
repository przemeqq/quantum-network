# Independent checks for pentagon blocking

Run from the repository root with Python 3.10 or later.

```text
python -B -X utf8 paper/v4.0/independent/blocks.py
```

The program reads the JSON and gzip data with the standard library. It rebuilds the case lists, targets and applicable inequality rows from Supplement C, Sections 3 and 4, using the site numbering of the certificate format. It checks every closed interval split and every affine dual remainder with exact arithmetic. The bounds use the distance box, the triangle projection onto three sites, or the distance box with the nonnegative correction specified in Section 3.

| Set | Scope | Trees | Leaves |
|---|---|---:|---:|
| 027 | Three pentagons | 12 | 108 |
| 034 | Path of three edges, 4–26 cycles | 253 | 3,171 |
| 037 | Charge for a single blocking witness, 6–26 cycles | 63 | 255 |
| 039 | Groups for a path of seven edges with an external witness, 8–9 cycles | 36 | 1,302 |
| 041 | Path of five edges, five cycles or 6–9 cycles with an external witness | 118 | 1,540 |
| **Total** | | **482** | **6,376** |

For 039, the program also checks the charge balance in 15 placements of the blocking witnesses. The geometric inequalities and reduction to the listed cases require the proofs in the supplement. [The independent check for 031](trees.md) uses the same affine arithmetic.

# Niezależne sprawdzenie blokad w pięciokątach

Uruchom powyższe polecenie z katalogu głównego repozytorium. Użyj Pythona 3.10 lub nowszego.

Program czyta dane JSON i gzip za pomocą biblioteki standardowej. Odtwarza listy przypadków, cele i dopuszczalne wiersze nierówności z dodatku C, §3–4. Używa numeracji punktów z formatu certyfikatów. Sprawdza każdy podział na przedziały domknięte i każdą resztę afiniczną w rachunku dokładnym. Stosuje ograniczenie przez przedziały odległości, rzut na trzy punkty z nierówności trójkąta albo ograniczenie przez przedziały po dodaniu nieujemnej poprawki z §3.

| Zestaw | Zakres | Drzewa | Liście |
|---|---|---:|---:|
| 027 | Trzy pięciokąty | 12 | 108 |
| 034 | Ścieżka o trzech krawędziach, 4–26 cykli | 253 | 3 171 |
| 037 | Opłata za jednego świadka blokady, 6–26 cykli | 63 | 255 |
| 039 | Grupy dla ścieżki o siedmiu krawędziach ze świadkiem zewnętrznym, 8–9 cykli | 36 | 1 302 |
| 041 | Ścieżka o pięciu krawędziach, pięć cykli lub 6–9 cykli ze świadkiem zewnętrznym | 118 | 1 540 |
| **Razem** | | **482** | **6 376** |

Dla 039 program sprawdza też bilans opłat dla 15 rozmieszczeń świadków blokad. Dowody nierówności geometrycznych i sprowadzenie do przypadków są w dodatku. Ten sam rachunek afiniczny stosuje [niezależne sprawdzenie 031](trees.md).
