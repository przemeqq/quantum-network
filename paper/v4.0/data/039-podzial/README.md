# 039 · Ścieżka długości co najmniej siedem z blokadą zewnętrzną

**Twierdzenie.** Przy $t=8,9$ i założeniu przekroczenia progu
$T(t)=4t+(t-1)^2/[4(3t+1)]$ z [031](../031-blokady/README.md)
nie ma nieparzystej prostej ścieżki długości co najmniej siedem
między zablokowanymi końcami, jeżeli co najmniej jedna z wybranych
blokad leży poza ścieżką. W szczególności długość ścieżki wynosiłaby
siedem, bo sama zajmuje nieparzystą liczbę cykli mniejszą niż $t$.

## 1. Podział na grupy

Używamy skali $p=d/D$ i oznaczeń $P,Q,\ell_i,h_i,t_i,x_i,L,M,\delta,e_C$
z [031, §1](../031-blokady/README.md). Końce każdej
krawędzi jednobarwnej na ścieżce mają tę samą barwę, którą nazwiemy $P$.
Każda krawędź pochodzi z innego pięciokąta dzięki [019](../019-piec/README.md).
Zapisujemy odpowiadające im cykle w kolejności ścieżki
$$
B_0,A_1,B_1,A_2,\ldots,A_k,B_k,\qquad k\ge3.
$$
Zewnętrzne końce $B_0$ i $B_k$ oznaczamy $f,g$. Każdy z nich
ma po jednym wybranym świadku, czyli wystąpieniu na pozycji wewnętrznej
$j,y,j'$ jak w 031. W cyklu ścieżki może to być tylko środkowa pozycja
$y$, bo $j,j'$ mają przeciwną barwę.

Dla cyklu $B=(u,j,y,j',v)$ piszemy
$$
\phi(u,j,y)=p_{uj}+p_{jy}+\ell_u-2.
$$
Wtedy
$$
e_B=\phi(u,j,y)+\phi(v,j',y)-(\ell_u+\ell_v-p_{uv})
\le \phi(u,j,y)+\phi(v,j',y).
$$
Ostatni krok to trójkąt z $P$. **Tylko** dla $B_1,\dots,B_{k-1}$
zastępujemy $e_B$ przez sumę dwóch takich składników. Do $e_{A_i}$
dodajemy po jednym składniku od każdego sąsiedniego $B$ przy wspólnym
końcu z $A_i$. Na brzegu bierzemy odpowiednio całe $e_{B_0}$ lub
$e_{B_k}$. Otrzymane sumy oznaczamy $G_i$. Każda zawiera jeden cykl $A$
i dwie strony. Łącznie $\sum G_i$ ogranicza od góry sumę $e_C$
po $2k+1$ cyklach ścieżki.

## 2. Rozliczenie blokad

Wprowadzamy dwie funkcje
$$
Z(v)=\frac7{10}t_v+\frac14 h_v,\qquad
Z'(v)=t_v+\frac1{10}h_v .
$$
Zwykle stosujemy $Z$ do obu końców. Jeżeli oba świadki leżą na **tym samym**
cyklu zewnętrznym $C=(c,j,y,j',d)$, muszą zajmować $j,j'$.
Odwracamy zapis $C$ tak, by $x_c\ge x_d$. Końcowi na $j$ przypisujemy
$Z$, a końcowi na $j'$ przypisujemy $Z'$. Tylko w tym przypadku używamy $Z'$.

Odejmujemy od każdej grupy skrajnej funkcję przypisaną jej końcowi.
Dodajemy ją w miejscu wybranego świadka. Jeśli świadkiem jest $y$
na rozdzielonym $B_i$, obie sąsiednie grupy dostają po połowie.
Świadków na cyklach zewnętrznych rozliczamy w całości na ich cyklach.
Nie uwzględniamy żadnych dodatkowych wystąpień. Po zsumowaniu grup
i cykli zewnętrznych wszystkie te zmiany się znoszą.

Niech $H$ będzie kwotą po zmianie, czyli odpowiednio $G_i$ lub $e_C$
z powyższymi poprawkami. W każdym wierszu sprawdzamy
$$
H-bM+a\delta/10\le0. \tag{1}
$$

| Obiekt i miejsce świadka | Kod | $b$ | $a$ |
|---|---|---:|---:|
| Cykl zewnętrzny, jeden świadek na $j$ lub $y$ | `j`, `y` | 1 | −1 |
| Cykl zewnętrzny, oba na $j,j'$ | `jj` | 1 | −5 |
| Grupa wewnętrzna, bez świadka | `plain` | 2 | 5 |
| Grupa wewnętrzna, świadek na $A$ lub na połowie $B$ | `A`, `B` | 2 | 3 |
| Grupa skrajna, bez świadka, odejmujemy $Z$ lub $Z'$ | `l`, `lr` | 2 | 0 |
| Grupa skrajna, świadek na $A$ lub na całym $B$ | `lA`, `lB` | 2 | −4 |
| Grupa skrajna, świadek na połowie $B$ | `lC` | 2 | −2 |

W wierszach z jednym świadkiem na cyklu zewnętrznym możemy przez odwrócenie
umieścić $j'$ na $j$. Przy świadku w grupie skrajnej zawsze odejmujemy $Z$
jej końca. Może to być ten sam punkt co świadek. Wolno go skopiować
przy zachowaniu zerowej odległości między kopiami jak w [027, §1](../027-trzy-pieciokaty/README.md).
Punkty o wspólnym obrazie zachowują wszystkie nierówności, bo ich masy
w teście sumują się w pierwotnym punkcie.

**Suma współczynników $a$ jest nieujemna.** Mamy co najmniej jedną grupę
wewnętrzną. Jeżeli oba świadki leżą poza ścieżką, to dostajemy co najmniej
$5-5$ lub $5-2$. Inaczej jeden świadek leży poza ścieżką i daje $-1$.
Drugi może leżeć na całym cyklu w grupie skrajnej, co daje co najmniej
$5-4-1$. Jeśli obciąża grupę wewnętrzną, daje ona $3$ zamiast $5$,
a jedyna możliwa dodatkowa strata wynosi $2$ przy sąsiedniej grupie
skrajnej. Dostajemy co najmniej $3-2-1$. Przy dwóch grupach wewnętrznych
z połową świadka mamy co najmniej $3+3-1$.

Niech $u$ będzie liczbą różnych cykli zewnętrznych z wybranymi świadkami.
Sumując (1) i używając $\delta\ge0$, otrzymujemy dla $2k+1+u$ cykli
sumę co najwyżej $(2k+u)M$. Każdy pominięty cykl daje najwyżej $M$.
Stąd $\sum_C e_C\le(t-1)M$, sprzecznie z przekroczeniem progu.

## 3. Sprawdzanie nierówności (1)

[Sprawdzian](sprawdz.py) odtwarza cele według tabeli. Dla każdej grupy
punkty 0 i 1 są końcami krawędzi jednobarwnej w $A$. Przy grupie
skrajnej pełny cykl $B$ ma końce 0 i 2, gdzie 2 jest końcem ścieżki.
W grupie wewnętrznej kod `B` ma świadka przy 0. Dla cyklu zewnętrznego
0 i 1 oznaczają $c,d$. Cyfra 0 oznacza $x_0\ge x_1$, a 1 odwrotnie.
W `plain`, `A`, `y`, `jj` wystarcza pierwszy porządek po odwróceniu.
W innych przypadkach sprawdzamy oba. Razem jest 18 drzew dla każdego $t$.

Stosujemy [weryfikator z 031](../031-blokady/sprawdz.py), dodatkowe
wiersze [037](../037-oplaty/README.md) i
[pełny zakres przeniesienia masy](../036-dlugie-greedy/dziewiec.md).
W `delta` z parametrem 0 i w `sup` używamy $r=(Z_0-2)/2$ dla
parametru testu $Z_0>2$. Punkt wyróżniony w projekcji z 031
to większy według przyjętego porządku spośród 0 i 1.
Każdy węzeł dzieli domknięty przedział na dwa pokrywające go przedziały.
W każdym liściu sprawdzamy nieujemne wymierne mnożniki ograniczeń,
a następnie resztę przez średnicę lub projekcję. Oddzielny rachunek
`check_groups` sprawdza liczbę przekazanych połówek i sumę współczynników
$a$ dla wszystkich położeń po ustaleniu, który koniec jest blokowany z zewnątrz.
[Dane](certyfikat.json.gz) obejmują 36 drzew i 1302 liście.
W 1185 liściach stosujemy ograniczenia przedziałowe od razu, w 81 po
dodaniu $F/5000$, a w 36 projekcję. Mamy tu tylko jeden wyróżniony
punkt $S$, zatem $F=M-h_S+\delta+\sum_{i\ne S}\ell_i\ge0$, gdzie
suma biegnie po pozycjach grupy innych niż $S$. Pierwszą różnicę
ogranicza od dołu przez zero test mas $L,L,1$ na $P,Q,S$.

    python -B -X utf8 paper/v4.0/data/039-podzial/sprawdz.py
