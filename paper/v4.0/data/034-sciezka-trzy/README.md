# 034 · Ścieżka długości trzy i wynik dla czterech pięciokątów

**Twierdzenie o ścieżce.** Niech $4\le t\le26$. Przy założeniach
[031](../031-blokady/README.md) i przekroczeniu progu
$T(t)=4t+(t-1)^2/[4(3t+1)]$ graf krawędzi jednobarwnych nie zawiera
prostej ścieżki długości trzy między zablokowanymi punktami.

**Wniosek.** Maksimum $\kappa_{\rm P}$ dla grafu prostego z niezgodnym
rozkładem na cztery rozłączne krawędziowo pięciokąty wynosi
$$
T(4)=16+9/52.
$$
W klasie grafów spójnych wynik jest ten sam. Dolną granicę daje
[rdzeń z 019](../019-piec/rodzina.md) dla $m=3$ z dodatkowym pięciokątem.

Przy $t=4$ załóżmy przekroczenie progu. W kolorowaniu według bliższego końca
średnicy każdy pięciokąt ma dokładnie jedną krawędź jednobarwną
z [019](../019-piec/README.md). Jeżeli rozkład jest niezgodny, w grafie
tych czterech krawędzi jest nieparzysty cykl lub nieparzysta prosta
ścieżka między zablokowanymi punktami z [014](../014-obrecz/README.md).
Jedyną możliwą długością cyklu jest 3, co wyklucza
[028](../028-obrecz/README.md). Ścieżkę długości 1 wyklucza
[031](../031-blokady/README.md). Zostaje ścieżka długości 3.

## 1. Wszystkie położenia blokad

Dla dowolnego $4\le t\le26$ niech ścieżka ma kolejne wierzchołki $0,1,2,3$.
Oznaczmy odpowiadające cykle przez $C_0,C_1,C_2$. Wszystkie cztery
wierzchołki ścieżki mają tę samą barwę. W zapisie $(c,j,y,j',d)$
z krawędzią jednobarwną $cd$ tylko pozycja wewnętrzna $y$ ma barwę
$c,d$. Na cyklach ścieżki wyłącznie ona może blokować końce 0 i 3.
Ponadto $C_0$ nie może blokować 0, a $C_2$ nie może blokować 3.
Wybieramy po jednej blokadzie dla obu końców. Pozostałe wspólne
punkty możemy zapisać osobno jak w [027, §1](../027-trzy-pieciokaty/README.md).

| Położenie | Zablokowanie 0 | Zablokowanie 3 | Przypadki bez opłat |
|---|---|---|---:|
| `inner` | $C_2$ | $C_0$ | 1 |
| `head` | $C_1$ | $C_0$ | 2 |
| `joint` | $C_3$ na $j$ | $C_3$ na $j'$ | 2 |
| `middle` | $C_1$ | $C_3$ na $j$ lub $y$ | 6 |
| `far` | $C_2$ | $C_3$ na $j$ lub $y$ | 6 |
| `outer` | $C_3$ na $j$ lub $y$ | $C_4$ na $j$ lub $y$ | 9 |

W dwóch pierwszych wierszach wystarczą trzy cykle. Ostatni wiersz
wymaga $t\ge5$. Gdy oba końce są zablokowane na $C_3$,
zajmują pozycje $j,j'$ ze względu na zgodność ich barw. Gdy na $C_3$
wybraliśmy jedyną zewnętrzną blokadę, przez odwrócenie ścieżki możemy przyjąć,
że jest to blokada 3. Podobnie w `head` przez odwrócenie ścieżki
przyjmujemy, że $C_1$ blokuje 0. To wyczerpuje możliwości.

Porządek wybieramy według nierosnących $x_i=\ell_i+t_i$ jak w 031.
Pierwsza cyfra 0 oznacza $x_1\ge x_2$, a 1 odwrotnie.
W `inner` i `joint` wystarcza $x_1\ge x_2$, bo można odwrócić
ścieżkę. W `joint` jedyna cyfra oznacza więc porządek $x_c,x_d$
w $C_3$ ustawionym tak, aby 0 było na $j$ i 3 na $j'$.
W `middle` i `far` końcówki `j0`, `j1` oznaczają oba porządki
$x_c,x_d$ przy blokadzie 3 na $j$. Przy blokadzie na $y$ wystarczy
`y0`, gdyż można odwrócić zapis $C_3$. Przy porównywaniu $c,d$
cyfra 0 oznacza $x_c\ge x_d$.

W `outer` dopisujemy końcówki w kolejności $C_3,C_4$. Gdy oba
końce mają ten sam rodzaj blokady, przez odwrócenie ścieżki możemy
przyjąć $x_1\ge x_2$. Daje to cztery przypadki dla pary $j,j$
i jeden dla $y,y$. Dla pary mieszanej przyjmujemy blokadę 0 na $j$
i 3 na $y$. Zostają oba porządki na $12$ i oba na $cd$ w $C_3$,
czyli cztery przypadki.

## 2. Oszacowanie pominiętych cykli

Dla $m$ użytych cykli, w oznaczeniach [031, §1](../031-blokady/README.md),
przekroczenie progu wymaga
$$
\sum_{i=0}^{m-1}e_{C_i}-(m-1)M-(t-m)\delta>0. \tag{1}
$$
To wynika z $e_C\le M-\delta$ dla każdego pominiętego cyklu.
Stosujemy (1) dla wszystkich przypadków przy $t=4,5$ oraz dla
`inner`, `head` i `joint` w całym zakresie.

Przy $6\le t\le26$ w pozostałych przypadkach korzystamy
z [037](../037-oplaty/README.md). Jeżeli cykl zewnętrzny $B$
blokuje punkt $v$ na pozycji $j$ lub $y$, to
$$
e_B\le M-Z(v),\qquad Z(v)=\frac12t_v+\beta h_v,\qquad
\beta=\begin{cases}7/20 & t=6,7,\\1/4 & t\ge8.\end{cases}
$$
Niech $V=\{3\}$ w `middle` i `far`, a $V=\{0,3\}$ w `outer`.
Każdemu $v\in V$ odpowiada inny cykl zewnętrzny.
Oszacowanie z 037 zastępuje dla niego granicę $M-\delta$. Dostajemy
$$
\sum_{i=0}^2 e_{C_i}-2M-(t-3-|V|)\delta-\sum_{v\in V} Z(v)>0. \tag{2}
$$
W `middle` i `far` wystarczają teraz po dwa porządki na $12$,
bez końcówek opisujących $C_3$. Zamiast dziewięciu przypadków
`outer` mamy jeden `dual0` z $x_1\ge x_2$ przez odwrócenie ścieżki.
W sumie jest dziesięć przypadków dla każdej wartości $t\ge6$.

## 3. Kontrola certyfikatów

[Sprawdzian](sprawdz.py) buduje niezależnie od danych opis cykli,
barwy, porządki i lewą stronę (1) lub (2). Następnie przekazuje
drzewa do [weryfikatora z 031](../031-blokady/sprawdz.py).
Stosujemy nierówności z [031, §§2–3](../031-blokady/README.md).
Wiersze `tm` i `cmin` to $t\delta\le M$ oraz $(t-1)\delta\le e_C$.
Obie wynikają z $\sum_C e_C>(t-1)M$ oraz $e_C\le M-\delta$.
Na danej gałęzi z $x_a\ge x_b$ możemy też zastosować do $x_b$
znaną górną granicę $x_a$, a do $x_a$ znaną dolną granicę $x_b$.

Punktem $S$ jest wcześniejszy koniec krawędzi $12$.
W każdym uwzględnionym w (1) cyklu zewnętrznym wyróżniamy również
wcześniejszy koniec jego krawędzi $cd$. Wszystkie wyróżnione punkty
odwzorowujemy na $S$. We wzorze na $F$ z 031 dodajemy sumę odległości
tych punktów do $S$ i sumujemy $\ell_i$ tylko po pozostałych punktach.
Do uśrednienia współczynników wystarczy jeden wyróżniony punkt
przeciwnej barwy, jeśli taki istnieje.

Certyfikaty powstały tą samą metodą co w 031. W każdym liściu
lewa strona (1) lub (2) jest niedodatnia, co daje sprzeczność.

| $t$ | Drzewa | Liście zamknięte przez średnicę | Przez trzy punkty |
|---|---:|---:|---:|
| [4](cztery.json.gz) | 17 | 201 | 17 |
| [5](piec.json.gz) | 26 | 1225 | 26 |
| [6–26](od-szesciu.json.gz) | 210 | 1491 | 211 |

Z katalogu głównego uruchom

    python -B -X utf8 paper/v4.0/data/034-sciezka-trzy/sprawdz.py
