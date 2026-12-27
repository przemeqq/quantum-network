# 003 · H2 · Ostra poprawka dla kwadratów i cykli parzystych

Niech $G$ będzie skończonym grafem prostym, którego krawędzie tworzą $t$
rozłącznych krawędziowo cykli długości $n$. Mogą one mieć wspólne wierzchołki.
Zakładamy parzyste $n\ge4$. Niech $N=nt$.

W grafie dwudzielnym maksimum $\kappa_{\rm P}(G)$ wynosi $N$. Jeżeli graf
nie jest dwudzielny, to $t\ge2$ i

$$
\kappa_{\rm P}(G)\le N-2+\frac1{N-4}.
$$

Dla **każdej** pary parzystego $n\ge4$ i całkowitego $t\ge2$ istnieje spójny przykład osiągający tę
granicę. Tym samym w klasie niedwudzielnej najmniejszy deficyt względem sumy
osobnych maksimów wynosi

$$
g_n(t)=2-\frac1{nt-4}
      =2-\frac1{nt}-\frac4{n^2t^2}+O(t^{-3}).
$$

Dla kwadratów otrzymujemy $g_4(t)=2-1/(4t-4)$. Najmniejsza wartość po
wszystkich $t\ge2$ wynosi $7/4$ dla dwóch kwadratów. To inna wielkość niż
nadwyżka pojedynczego kwadratu nad jego maksymalnym cięciem, która wynosi 0.

## Dowód

Graf dwudzielny odwzorowujemy na dwa punkty odległe o 1. Dla dowolnego
grafu pojedyncza odległość nie przekracza 1.

W przypadku niedwudzielnym wybierzmy cykl nieparzysty. Każdy stopień w $G$
jest parzysty, a po usunięciu krawędzi wybranego cyklu nadal jest parzysty.
Pozostaje nieparzysta liczba krawędzi, które da się podzielić na cykle.
Co najmniej jeden z tych cykli jest nieparzysty. Znaleźliśmy dwa cykle
nieparzyste bez wspólnej krawędzi. Każdy ma długość co najwyżej $N-3$.

Stosujemy [twierdzenie 23 Wang i in.](https://arxiv.org/html/2611.37796v1#Thmtheorem23)
z $W=N,b=2$ i $H=N/2$. Warunek na długości ma postać $m\le2H-3=N-3$.
Stąd żądana granica. Ten argument działa nawet dla dowolnego grafu o
parzystych stopniach z parzystą liczbą krawędzi, jeśli graf nie jest
dwudzielny. Nie zakładamy z góry, że MaxCut wynosi $N-2$.

## Konstrukcja dla każdego rozmiaru

Połączmy $u,v$ czterema ścieżkami o długościach $1,n-1,2,n-2$.
Każda ma własne wierzchołki wewnętrzne. Pierwsze dwie tworzą jeden $C_n$,
pozostałe dwie drugi $C_n$. Ścieżki długości 1 i 2 razem dowodzą
niedwudzielności. Pozostałe $t-2$ cykli dołączmy tylko w $u$.

Przypiszmy $u$ do A, a $v$ do B. Na ścieżkach nieparzystych i na dołączonych
cyklach stosujemy naprzemiennie A i B. Na obu ścieżkach parzystych pierwszy
wewnętrzny wierzchołek dostaje S. Pozostałe kolorujemy naprzemiennie od $v$.
Każdy S ma po jednym sąsiedzie z A i B. Otrzymujemy liczebności krawędzi
$(AB,AS,BS)=(N-4,2,2)$, bez krawędzi wewnątrz klas.

W [metryce trzech punktów](../002-cykl/README.md) wybierzmy $s=1/(N-4)$.
Wartość $(N-4)(1-s^2)+2(1+s)$ wynosi $N-2+1/(N-4)$. Trójpodział daje też
taką dolną granicę dla wykładnika rangi przez wzór $U(N-4,2,2)$.

[Dowód konieczności trójpodziału](../004-rownosc/README.md) działa dla
ogólniejszego pakowania. Z niego wynika, że równość w oszacowaniu dla
grafu niedwudzielnego zachodzi **wtedy i tylko wtedy**, gdy istnieje taki
trójpodział. To samo kryterium dotyczy wykładnika rangi przy użyciu
nierówności (1.1) Wang i in.

## Kontrola

Uruchom `python -B paper/v4.0/data/003-parzyste/check_even.py` z katalogu
głównego. Kod sprawdza 210 konstrukcji, w tym prostotę grafu, właściwy podział,
świadectwo dwóch cykli i tożsamość kwadratową mas. Dla pary kwadratów test
przechodzi przez wszystkie $\sum_{j=0}^4\binom4j^2j!=209$ częściowych bijekcji
wierzchołków. Odrzuca 152 przypadki ze wspólną krawędzią. Liczymy grafy
etykietowane, bez dzielenia przez izomorfizmy.

| Wspólnych wierzchołków | MaxCut | Liczba | $\kappa_{\rm P}$ |
|---:|---:|---:|---:|
| 0 | 8 | 1 | 8 |
| 1 | 8 | 16 | 8 |
| 2 | 8 | 8 | 8 |
| 2 | 6 | 32 | $25/4$ |

W każdym z ostatnich 32 przypadków niezależne wyszukiwanie znajduje cykle
długości 3 i 5 bez wspólnej krawędzi oraz trójpodział $(4,2,2)$.

[Packing.lean](Packing.lean) sprawdza rachunek od oszacowań wierszy, cięciw
i mas do granicy, konstrukcję liczbową i specjalizację do kwadratów.
Istnienie cykli, hipotezy geometryczne i przejście do tensorów są poza tym
plikiem. Konkretne zależności widać w deklaracjach i w poleceniach `#print axioms`.
