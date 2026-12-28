# Greedy selection certificates / Certyfikaty wyboru zachłannego

Run from the repository root / Uruchom w katalogu głównym repozytorium.

```sh
python -B -X utf8 paper/v4.0/independent/choices.py
```

## English

The program checks the indexed witnesses for greedy selection in Appendix C, §7. It reads `036-dlugie-greedy/wagi.json.gz` for 12–26 cycles and `043-wybor/wagi.json.gz` for 10–11 cycles. It checks all four cases, both ranges for M, and all three intervals for A. The expected counts are 6,731 leaves in 360 trees and 7,370 leaves in 48 trees, respectively.

The program uses Python 3.10+ and exact rational arithmetic. It rebuilds the affine rows from `en/pentagons-selection.tex`, reusing the shared formulas and tree validation from the independent nine-cycle checker. At each leaf it checks the row indices and positive integer weights, forms the residual, and bounds it on the applicable rational box. The reduction from pentagon decompositions to affine inequalities is given in the appendix. The earlier cases, including `043-wybor/wagi9.json.gz`, have their own checks.

## Polski

Program sprawdza certyfikaty wyboru zachłannego z dodatku C, §7. Czyta `036-dlugie-greedy/wagi.json.gz` dla 12–26 cykli oraz `043-wybor/wagi.json.gz` dla 10–11 cykli. Sprawdza cztery przypadki, dwa zakresy M i trzy przedziały A. Oczekiwane liczby to odpowiednio 6731 liści w 360 drzewach oraz 7370 liści w 48 drzewach.

Program wymaga Pythona 3.10 lub nowszego i liczy na dokładnych ułamkach. Odtwarza nierówności afiniczne z `pl/pentagons-selection.tex`. Używa wspólnych wzorów i kontroli drzew z niezależnego programu dla dziewięciu cykli. W każdym liściu sprawdza indeksy nierówności i dodatnie wagi całkowite. Następnie oblicza formę resztową i jej górną granicę na odpowiednim zakresie wymiernym. Sprowadzenie rozkładów na pięciokąty do nierówności afinicznych jest w dodatku. Wcześniejsze przypadki, w tym `043-wybor/wagi9.json.gz`, mają osobne programy sprawdzające.
