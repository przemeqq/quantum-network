# Independent checks for odd cycle lengths / Niezależne sprawdzenie długości nieparzystych

Run from the repository root / Uruchom w katalogu głównym repozytorium.

```sh
python -B -X utf8 paper/v4.0/independent/long.py
```

## English

The checker implements scalar bounds from Appendix B (`en/long-cycles.tex`) and Appendix D §§4–5 (`en/packing.tex` and `en/packing-seven.tex`). It uses Python 3.10+ and exact rational arithmetic. It takes no input from the original programs.

| Certificate | Independently checked inequalities |
| --- | --- |
| 014 | Boundary and triangle maxima and the transfer inequalities for rims over the whole parameter range. |
| 016 | Both matrices, the triangle maximum and the transfer and surplus bounds for paths at odd lengths of at least nine. |
| 017 | Mass and loss bounds, the two-variable bound for a neighbour and the assigned-site surplus for short heptagon paths. The two-variable check clears denominators and uses Bernstein coefficients. The surplus check adaptively subdivides the ratio interval. |
| 018 | The transfer and surplus bounds for longer heptagon paths, including the unbounded ranges of the path length and number of external cycles. |
| 047 | Mass, loss, contribution and correction bounds for the odd-cycle packing with lengths of at least nine, including the ray starting at 10. |
| 049 | Common scalar bounds, the single-cycle test, rims, longer paths and their endpoints. The endpoint mass witnesses come from the vertices and crossing of concave quadratic functions, followed by exact corner checks. |

The checker uses the reductions established in the appendices to pass from geometric configurations to scalar inequalities and from parameter ranges to finite tests. The path-of-length-one branches of 049 fall outside this command.

## Polski

Program sprawdza nierówności liczbowe z dodatku B (`pl/long-cycles.tex`) i dodatku D, §4–5 (`pl/packing.tex` i `pl/packing-seven.tex`). Wymaga Pythona 3.10 lub nowszego i liczy na dokładnych ułamkach. Nie pobiera danych z pierwotnych programów.

| Certyfikat | Niezależnie sprawdzone nierówności |
| --- | --- |
| 014 | Maksima dla par i trójkątów oraz warunki przenoszenia masy na obręczach w całym zakresie parametrów. |
| 016 | Obie macierze, maksimum dla trójkąta oraz warunki przenoszenia masy i oszacowania nadwyżek na ścieżkach dla długości nieparzystych od dziewięciu. |
| 017 | Warunki dla mas i strat, oszacowanie dla wybranego sąsiada i nadwyżka przy przypisanym wierzchołku na krótkich ścieżkach dla siedmiokątów. Program usuwa mianowniki i sprawdza współczynniki Bernsteina. Przedział dla nadwyżki dzieli adaptacyjnie. |
| 018 | Warunki przenoszenia masy i oszacowania nadwyżek na dłuższych ścieżkach dla siedmiokątów. Zakres obejmuje dowolną długość ścieżki i dowolną liczbę cykli zewnętrznych. |
| 047 | Warunki dla mas, strat, wkładów i poprawek w pakowaniu cykli o długościach nieparzystych od dziewięciu, także dla parametrów od 10 wzwyż. |
| 049 | Wspólne ograniczenia liczbowe, test pojedynczego cyklu, obręcze, dłuższe ścieżki i ich końce. Program wyznacza masy przy końcach z wierzchołków i punktu przecięcia wklęsłych funkcji kwadratowych, po czym sprawdza dokładnie narożniki zakresów. |

Program korzysta z redukcji z dodatków, które sprowadzają konfiguracje geometryczne do nierówności liczbowych i wyznaczają skończony zestaw testów. Polecenie nie obejmuje gałęzi 049 dla ścieżki długości jeden.
