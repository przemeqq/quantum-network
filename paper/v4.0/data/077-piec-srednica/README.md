# 077 · Jedna cena dla wszystkich niezgodnych podrodzin pięciokątów

Dla [pakowania z 046](../046-pakowanie/README.md) wagi $\nu$ pytamy, czy
$\kappa_{\rm P}\le4t+(t-\nu)^2/[4(3t+\nu)]$.
[Redukcja, §1](redukcja.md) daje kryterium równoważne dla całej
hipotezy. W ustalonej tabeli wybieramy jeden parametr dla wszystkich
wag i podrodzin. Po zastosowaniu [064](../064-piec-styczna/README.md)
prawy koniec przedziału mogą obniżyć tylko podrodziny rozmiaru 3–8.

[Redukcja, §2](redukcja.md) bada konkretny wybór z użyciem
średnicy $D=1-s^2$. Dla $s\le1/7$ zostają 34 konfiguracje
ścieżek długości 1 lub 3 na najwyżej pięciu pięciokątach.
Dla $s\ge1/7$ wystarcza sześć oszacowań o stałych prawych stronach.
Są to cele wystarczające. Pełny dowód H47 dla pięciokątów podaje
[083](../083-wszystkie-pakowania/README.md), a ostry wzór zawiera
[087](../087-wzor-ostry/README.md).

| Konfiguracja | Zakres | Kontrola rachunków |
|---|---|---|
| [Nieparzysta obręcz](obrecze.md) od długości 3 | $s\le1/6$ | [obrecze.py](obrecze.py) |
| [Ścieżka od długości 5, obie blokady w środku](wewnetrzne.md) | $s\le1/6$ | [wewnetrzne.py](wewnetrzne.py) |
| [Ścieżka od długości 5, dowolne blokady](zewnetrzne.md) | $s\le1/7$ | [blokady_j.py](blokady_j.py), [rozszerzenie.py](rozszerzenie.py) |

W każdym wierszu $7/2\le L\le5$. Dla $r$ różnych cykli konfiguracji
wraz ze świadkami dowodzimy
$$
 \sum_C (Y_C/D-4)\le(r-1)\frac{(L+1)s^2+1/(4L)}{D}.
$$
Stosujemy dopuszczalność tabeli, w szczególności test mas i nierówność
Ptolemeusza. Kolory określa bliższy koniec średnicy z konsekwentnym
rozstrzyganiem remisów. Każdy z wybranych cykli ma dokładnie jedną
krawędź jednobarwną. Sprawdziany uruchamiaj z tego katalogu
poleceniem `python -B -X utf8 nazwa_pliku.py`. Wystarcza biblioteka standardowa.
