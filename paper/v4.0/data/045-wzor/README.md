# 045 · Dokładna luka dla cykli jednej długości

Rozważamy skończony graf prosty z **ustalonym rozkładem** na $t$ cykli
tej samej długości $n\ge4$. Wierzchołki mogą się pokrywać, krawędzie
są rozłączne. Piszemy $\kappa_{\rm P}$ dla maksimum sumy długości krawędzi
po pseudometrykach spełniających Ptolemeusza i test mas
$4\sum_{i<j} w_i w_j d_{ij}\le(\sum_i w_i)^2$ przy wszystkich $w_i\ge0$.
Niech $U_n$ oznacza wartość jednego cyklu.

**Zgodność** dla parzystego $n$ oznacza dwudzielność. Dla nieparzystego
$n$ oznacza jedno wspólne kolorowanie A, B, S, w którym na każdym cyklu
jest dokładnie jeden S, a po jego usunięciu barwy na ścieżce zmieniają
się naprzemiennie. Dla każdego zgodnego rozkładu $\kappa_{\rm P}=tU_n$.
W tabeli maksymalizujemy $\kappa_{\rm P}$ **w klasie grafów z ustalonym
niezgodnym rozkładem**. Wartość dla konkretnego grafu może być mniejsza.

## Twierdzenie

Niech $t\ge2$ i $x=n-2$. Wtedy

| Warunek | $U_n$ | Największe $\kappa_{\rm P}$ przy braku zgodności | Najmniejsza strata $tU_n-\kappa_{\rm P}$ |
|---|---:|---:|---:|
| Parzyste $n\ge4$ | $n$ | $nt-2+1/(nt-4)$ | $2-1/(nt-4)$ |
| Nieparzyste $n\ge5$, $(n,t)\ne(5,2)$ | $n-1+1/(4x)$ | $t(n-1)+(t-1)^2/[4(tx+1)]$ | $t/(4x)-(t-1)^2/[4(tx+1)]$ |
| $n=5$, $t=2$ | $49/12$ | $8$ | $1/6$ |

Wszystkie trzy maksima osiągają **grafy spójne**.
W szczególności najmniejsza dodatnia strata po wszystkich $t$
wynosi $7/4$ dla kwadratów, $3/20$ dla pięciokątów i
$1/(2x)-1/[4(2x+1)]$ dla nieparzystych $n\ge7$.
Dla parzystych $n\ge4$ wynosi $2-1/(2n-4)$. W pięciokątach minimum
wypada przy $t=3$, w pozostałych długościach przy $t=2$.

Dla **pojedynczego cyklu** poprawka do maksymalnego cięcia jest znana
z [Wang i in., wniosek 17](https://arxiv.org/html/2611.37796v1#Thmtheorem17).
Wynosi zero dla długości parzystych i $1/[4(n-2)]$ dla nieparzystych.
To inna różnica niż strata w ostatniej kolumnie.

## Dowód i zależności

Każda pojedyncza suma jest co najwyżej $U_n$. Przy zgodności osiągamy
je jednocześnie, używając [dwóch lub trzech punktów](../002-cykl/README.md).
Z [004](../004-rownosc/README.md) wynika też konieczność zgodności dla
nieparzystego $n$. Dla parzystego $n$ cały wynik daje [003](../003-parzyste/README.md),
w tym przykład osiągający maksimum dla każdego $t$.

Dla nieparzystego $n$ oznaczmy
$$
T_n(t)=t(n-1)+\frac{(t-1)^2}{4(t(n-2)+1)}.
$$
Osiągalność przy $n\ge7$ daje [005, §6](../005-nieparzyste/README.md).
Dla $n=5$ i $t\ge3$ wystarczy [spójny rdzeń z 019](../019-piec/rodzina.md)
z $m=3$ i $t-3$ dodatkowymi cyklami stykającymi się z nim w jednym
wierzchołku. Dla $t=2$ [bezpośredni dowód](../005-nieparzyste/pieciokaty.md)
daje $8$, a nie $T_5(2)=8+1/28$.

### Długości nieparzyste od siedmiu

Przypuśćmy, że suma obwodów przekracza $T_n(t)$. Kolorujemy według
bliższego końca wybranej średnicy z ustaloną regułą dla remisów.
Według [014](../014-obrecz/README.md) każdy cykl ma jedną krawędź
jednobarwną, a graf $H$ tych krawędzi jest dwudzielny.
Zakazujemy koloru S w punktach, które w choć jednym cyklu leżą poza
końcami jego krawędzi jednobarwnej. Jeśli każda składowa $H$ ma wszystkie
zakazy po jednej stronie, wybieramy jako S drugą stronę, a w składowych
bez zakazów dowolną z dwóch stron. Pozostawiamy barwy pozostałych
wierzchołków. Każdy cykl traci jeden koniec swojej jedynej krawędzi
jednobarwnej. To daje zgodność.

W niezgodnym rozkładzie istnieje więc prosta nieparzysta ścieżka w $H$
między zablokowanymi końcami. Wykluczają ją dla $n\ge9$
[016](../016-dziewiec/README.md), a przy $n=7$ odpowiednio
[017](../017-siedem-krotka/README.md) dla długości jeden i
[018](../018-siedem-dluga/README.md) dla długości co najmniej trzy.

### Pięciokąty

Przypuśćmy teraz, że suma obwodów przekracza $T_5(t)$ przy $t\ge3$.
Barwę wyznacza bliższy koniec średnicy $P,Q$. Przy wszystkich remisach
wybieramy ten sam koniec $P$.
[019](../019-piec/README.md) daje jedną krawędź jednobarwną na cykl.
Każda krawędź $H$ odpowiada innemu cyklowi rozkładu, więc każda
prosta ścieżka ma długość co najwyżej $t$.

| Liczba pięciokątów | Argument |
|---|---|
| $3$ | [027](../027-trzy-pieciokaty/README.md) wyklucza wszystkie 12 przypadków. |
| $4,\ldots,9$ | Poniższe rozbicie na cykle i ścieżki. |
| $10,11$ | [043](../043-wybor/README.md) wyklucza niepokrytą krawędź przy wyborze zachłannym. |
| $12,\ldots,26$ | [036](../036-dlugie-greedy/README.md) stosuje ten wybór i cztery rodzaje świadków. |
| $27,\ldots,47$ | [026](../026-lokalizacja/README.md) lokalizuje dopuszczalne odległości. |
| $48,\ldots$ | [023](../023-koszty/README.md) rozlicza koszt wyboru dla wszystkich większych $t$. |

Przy $4\le t\le9$ [035](../035-obrecz-pelna/README.md) wyklucza
każdy nieparzysty cykl w $H$, w tym trójkąt przez [028](../028-obrecz/README.md).
Stosujemy tę samą redukcję do ścieżek co dla $n\ge7$.
Wybieramy po jednym wystąpieniu blokującym każdy koniec.
Blokada jest wewnętrzna, gdy leży na cyklu przypisanym krawędzi ścieżki.
W przeciwnym wypadku jest zewnętrzna.

| Długość ścieżki $m$ | Obie blokady wewnętrzne | Co najmniej jedna zewnętrzna |
|---|---|---|
| 1 | Niemożliwe w jednym cyklu | [031](../031-blokady/README.md) |
| 3 | [034](../034-sciezka-trzy/README.md) | [034](../034-sciezka-trzy/README.md) |
| 5 | $t=5$ w [041, §1–2](../041-piec-krawedzi/README.md), $t\ge6$ w [040](../040-sciezka-wewnetrzna/README.md) | $t\ge6$ w [041, §3](../041-piec-krawedzi/README.md) |
| 7 | $7\le t\le9$ w [040](../040-sciezka-wewnetrzna/README.md) | $t=8,9$ w [039](../039-podzial/README.md) |
| 9 | $t=9$ w [040](../040-sciezka-wewnetrzna/README.md) | Wymaga $t\ge10$ |

Każdy wiersz zajmuje co najmniej $m$ pięciokątów, z blokadą zewnętrzną
co najmniej $m+1$. Dwie blokady na tym samym cyklu zewnętrznym rozliczamy
łącznie. Zestawienie wyczerpuje wszystkie długości nieparzyste do dziewięciu.
Osobny [dowód dla dziewięciu](../043-wybor/dziewiec.md) daje tę samą
wartość metodą zachłanną. W każdym zakresie otrzymujemy sprzeczność.

### Minimum i rozwinięcie

Po odjęciu $T_n(t)$ od $tU_n$ dla długości nieparzystych otrzymujemy
$$
\frac{2x+1}{4x^2}-\frac{(x+1)^2}{4x^2(tx+1)}
=\frac{2x+1}{4x^2}-\frac{(x+1)^2}{4x^3t}+O_n(t^{-2}).
$$
Wyrażenie po lewej rośnie z $t$. Dla $n=5$ porównujemy jeszcze
$3/20$ przy $t=3$ z $1/6$ przy $t=2$. Dla parzystych $n$ wzrost
jest bezpośredni i pierwszy wyraz poprawki do granicy 2 to $-1/(nt)$.

Dowody łączą rozumowanie pisemne z dokładnymi certyfikatami wymiernymi.
[Program](../../check.py) sprawdza rachunki. Tylko wybrane
fragmenty mają dodatkowo dowód w Lean. Nie twierdzimy, że Lean
obejmuje wszystkie kroki powyższego twierdzenia.
