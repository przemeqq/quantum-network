# 012 · Ostra poprawka dla nieparzystych długości od 15

Niech graf prosty będzie sumą $t\ge2$ rozłącznych krawędziowo cykli tej
samej nieparzystej długości $n\ge15$. Rozkład jest zgodny, jeśli wspólne
kolorowanie A, B, S daje na każdym cyklu jeden S i naprzemienną ścieżkę
A, B po jego usunięciu. Dla $x=n-2\ge13$ zachodzi

$$
\boxed{\displaystyle \max_{\text{rozkłady niezgodne}}\kappa_{\rm P}(G)
=T=t(n-1)+\frac{(t-1)^2}{4(tx+1)}.}
$$

Maksimum pozostaje takie samo dla grafów spójnych. Osiągalność daje
[konstrukcja z 005, §6](../005-nieparzyste/README.md).
Udowodnimy górną granicę. Wystarczą jeden cykl i co najwyżej dwa inne
cykle, które uniemożliwiają wybór S na pierwszym. W teście mas będziemy
przenosić masy do kilku punktów jednocześnie.

## 1. Odległości i kolory

Przypuśćmy, że dla pewnej dopuszczalnej pseudometryki suma obwodów przekracza
$T$. Niech $D=d(P,Q)>0$ będzie średnicą, $s=\sqrt{1-D}$,
$L=(tx+1)/(t-1)$, zatem $x\le L\le 2x+1$. Dla cyklu $C$ o obwodzie
$Y_C$ piszemy

$$
e_C=\frac{Y_C-(n-1)D}{D},\qquad M=\frac{(L+1)s^2+1/(4L)}D .
$$

Z [nierówności (1) w 004](../004-rownosc/README.md) dla $z=L$ mamy
$e_C\le M$. Ponieważ $t(n-1)D+(t-1)DM=T$, zachodzi

$$
\sum_C(M-e_C)<M,\qquad e_C>0\quad\text{dla każdego }C. \tag{1}
$$

Ta sama nierówność dla $z=(x+1)/2$ daje
$Y_C\le n-1+1/[2(x+1)]-(x-1)s^2/2$. Średni obwód przekracza
$T/t\ge n-1+1/[8(2x+1)]$, skąd
$s^2<(7x+3)/[4(2x+1)(x^2-1)]<1/x^2$.

Od teraz $p_{ij}=d(i,j)/D$. Wierzchołkowi $i$ przypisujemy bliższy koniec
$P_i$ średnicy, przy remisie zawsze $P$. To określa barwy A i B.
Niech $l_i$ i $w_i$ będą mniejszą i większą odległością od $P,Q$ w skali
$p$. Wprowadzamy

$$
h_i=l_i+w_i-1,\qquad m_i=l_i-h_i/2,\qquad
\Delta_i=w_i-l_i=1-2m_i,\qquad H=1/12.
$$

Z trójkąta, średnicy i [testu trzech punktów (6) w 005](../005-nieparzyste/README.md)
mamy

$$
0\le h_i\le\min(l_i,2s\sqrt{l_i},H),\qquad
0\le m_i\le1/2,\qquad m_i\le l_i\le\min(2m_i,m_i+H/2).
$$

Gdy $P_i=P_j$, piszemy $R_{ij}=l_i+l_j-p_{ij}$. Ptolemeusz daje
$p_{ij}\le l_i w_j+l_jw_i\le (1+H)^2/2<2/3$,
bo $l_i w_j+l_j w_i=((1+h_i)(1+h_j)-\Delta_i\Delta_j)/2$.
Trzy takie krawędzie wykluczają $e_C>0$. Na każdym cyklu jest więc
dokładnie jedna krawędź jednobarwna, gdyż ich liczba jest nieparzysta.
Użyjemy też

$$
0\le R_{ij}\le2\min(l_i,l_j),\qquad
R_{ij}\ge 2m_i m_j-h_i h_j/2,\qquad
R_{ik}+R_{jk}\le2l_k+R_{ij}. \tag{2}
$$

Tutaj trzy punkty są tej samej barwy. Druga dolna granica wynika z
Ptolemeusza, pozostałe z trójkąta.

Dla różnych barw z $p_{ij}\le w_iw_j+l_i l_j$ wynika

$$
1-p_{ij}\ge l_i-h_i-\delta_{ij},\qquad
\delta_{ij}=[l_i h_j-\Delta_i(l_j-h_j)]_+\le\eta_i l_i,\qquad
\eta_i=\begin{cases}4s^2&l_i\le1/3,\\ H&l_i>1/3.\end{cases} \tag{3}
$$

Istotnie, $\delta_{ij}\le H l_i$. Gdy $l_i\le1/3$, mamy
$\Delta_i\ge l_i$ i $2h_j-l_j\le4s\sqrt{l_j}-l_j\le4s^2$.

## 2. Jeden niepokryty cykl

Zabrońmy S na każdym wierzchołku, który na pewnym cyklu leży poza końcami
jego krawędzi jednobarwnej. Pozostałe wierzchołki rozpatrujemy w kolejności
nierosnących $m_i$, z dowolnym ustalonym porządkiem przy remisach.
Wybieramy S, jeśli żaden sąsiad po krawędzi jednobarwnej nie został wybrany.
Gdyby każda krawędź jednobarwna miała wybrany koniec, otrzymalibyśmy zgodność.

Ustalmy cykl $B$ z niepokrytą krawędzią $ab$. Dla $i=a,b$ oznaczmy przez
$i'$ jego sąsiada w $B$ poza $ab$ i połóżmy $q_i=h_i+\delta_{ii'}$.
Odejmując dwie straty z (3), dostajemy

$$
e_B\le q_a+q_b-R_{ab}. \tag{4}
$$

Każdemu z $a,b$ przypisujemy inny niż $B$ cykl. Przy zakazie S wybieramy
cykl, z którego wynika zakaz. Bez zakazu wybieramy cykl z krawędzią
jednobarwną do wcześniej wybranego sąsiada. Dla cyklu $C$ oznaczmy przez
$F$ zbiór przypisanych mu wierzchołków. Na jego krawędzi jednobarwnej $cd$
niech $c$ będzie wcześniejszy w porządku, który rozszerzamy też na
wierzchołki z zakazem S według tej samej reguły. Mamy
$c\notin F$, $u=m_c\ge v=m_d$. Wszystkie punkty $F$ są tej samej barwy.
Wystarczy dla każdego $C$ z $F\ne\varnothing$ wykazać

$$
e_C+\sum_{i\in F}q_i\le M+\mathbf1_{|F|=2}R_{ab}. \tag{5}
$$

Po zsumowaniu (5) i zastosowaniu (4) otrzymamy sprzeczność z (1).

Na ścieżce możemy przypisać każdemu wierzchołkowi z dowolnego właściwego
podzbioru różną krawędź przy nim. Wystarczy skierować ścieżkę ku jednemu
z pozostałych wierzchołków. Będziemy stosować (3) na tych krawędziach.
W naszych zastosowaniach wybieramy co najwyżej pięć wierzchołków.

## 3. Wspólny test mas

Nazwijmy $P$ bliższy koniec dla $c$, w razie potrzeby zamieniając nazwy
końców po ustaleniu barw. Niech $\sigma_i=1$ dla $P_i=P$, a $-1$ dla
$P_i=Q$. Zaczynamy od mas $L+1/2+z,L+1/2-z$ na $P,Q$ i przenosimy $r_i\ge0$
z $P_i$ do $i$. Dla pary przenosin definiujemy koszt

$$
K_{ij}=p_{iP_j}+p_{jP_i}-p_{P_iP_j}-p_{ij}.
$$

Przy jednakowej barwie $K_{ij}=R_{ij}$, a przy różnych
$K_{ij}=w_i+w_j-1-p_{ij}\le\min(h_i,h_j)$ z trójkąta.
Rozwinięcie testu mas
$4D\sum_{i<j}a_i a_j p_{ij}\le(\sum_i a_i)^2$ daje

$$
LM\ge \frac14-z^2+
\sum_i((L+1/2)r_i h_i+2z\sigma_i r_i m_i-r_i^2 l_i)
-\sum_{i<j}r_i r_j K_{ij}. \tag{6}
$$

Istotnie, $(L+1/2)^2s^2/D=LM-1/4$.
Wszystkie poniższe przenosiny są dozwolone.
W (6) mamy $0\le z\le.63$, a z każdego końca zabieramy najwyżej 6.

## 4. Test z masami 1 i k na końcach cd

Piszemy $k=1+\mathbf1_{d\in F}$, $I=F\setminus\{d\}$, $R=R_{cd}$.
Stosujemy ten test w dwóch zakresach

- $u\le.21$ dla każdego $F$, z $z=u+kv$,
- $u>.21$ dla $F$ po stronie $c$ i $d\notin F$, z $z=u$.

Po usunięciu $cd$ przydzielamy krawędzie do $c,d$ oraz $I$.
Przez $\delta_c,\delta_d$ oznaczamy wyrazy (3) na krawędziach przy
$c,d$. Niech $E=\delta_c+\delta_d$, powiększone o $\delta_{dd'}$
z cyklu $B$, jeśli $k=2$. Wtedy

$$
e_C+\sum_F q_i\le h_c+k h_d-R+E+
\sum_I[2h_i-(1-2\eta_i)l_i]. \tag{7}
$$

W (6) dajemy $r_c=1,r_d=k$. Dla $i\in I$ po stronie $c$ dajemy
$r_i=2$. Koszt pary należącej do $F$ to $4R_{ab}$, który pokrywa
$LR_{ab}$ w (5). Przy $k=2$ pozostaje koszt z $c$ najwyżej $4l_i$.
Przy $k=1$ koszt z $c,d$ jest najwyżej $4l_i+2R$ z (2).
Łącznie z $r_i^2 l_i$ wystarcza $8l_i\le L(1-2\eta_i)l_i$, a za
każde dodatkowe $2R$ zmniejszamy współczynnik przy $R$ o 2.

Gdy $I$ jest niepusty i po przeciwnej stronie, mamy $k=1$. Dajemy $r_i=2.37$.
Koszty z $c,d$ to najwyżej $2r_i h_i\le L(r_i-2)h_i$, a
$r_i(r_i+2z)<8<L(1-2\eta_i)$. Ewentualny koszt pary w $I$
wynosi $2.37^2R_{ab}\le LR_{ab}$.

Zatem w $L$ razy różnicy prawej i lewej strony (5) pozostaje do sprawdzenia
nieujemność

$$
\frac14-z^2+2z(u+kv)-u-k^2v-(k-1)h_d+\lambda R-LE, \tag{8}
$$

gdzie można przyjąć $\lambda=L-5$ dla $k=1$ i $\lambda=L-2$ dla $k=2$.
Wyraz z $h_d$ wynika z
$(h_c+k h_d)/2-l_c-k^2l_d=-u-k^2v-(k-1)h_d$ dla $k=1,2$.
Wzmocnimy (8) dodatkowymi przenosinami w tym samym teście.

### 4.1. Pokrycie E dla małych u

Przy $u\le.21$ w każdym wyrazie $E$ zachodzi $l_i<.252$ i
$\Delta_i\ge2l_i$. Wśród przeciwległych sąsiadów z tych wyrazów
wybierzmy $J$ z największym $h_J-2(l_J-h_J)$.
Jeśli ta wartość jest dodatnia, to

$$
E\le\alpha[h_J-2(l_J-h_J)],\qquad
\alpha=\begin{cases}.504&k=1,\\.76&k=2.\end{cases}
$$

Przenosimy $r_J$ z $Q$ do $J$. Niech $A$ będzie sumą mas dotąd
przeniesionych z $P$. Stosujemy następujące wartości.
Jeżeli $I$ jest pusty, stosujemy pierwszy wiersz.

| Przypadek | $A$ co najwyżej | $z$ co najwyżej | $r_J$ |
|---|---:|---:|---:|
| $k=2$ | 5 | .63 | 2.5 |
| $k=1$, $I$ po stronie $c$ | 6 | .42 | 2.5 |
| $k=1$, $I$ po stronie przeciwnej | 2 | .42 | .67 |

Jedynie w ostatnim wierszu trzeba pokryć dodatkowy koszt $r_Jr_iR_{iJ}$
dla $i\in I$. Jest on co najwyżej $2r_Jr_i l_i$, także gdy $i=J$
i rozdzielamy masę na dwie części. Wystarcza
$2.37(2.37+.84+2\cdot.67)<13(1-2H)$.
Ponieważ $2m_J=2(l_J-h_J)+h_J$, pozostały wkład do (6)
podzielony przez $L$ jest co najmniej

$$
r_J\left(1-\frac{A+r_J+z}{L}\right)h_J
-\frac{r_J(r_J+2z)}L(l_J-h_J)\ge E.
$$

Ostatnią nierówność sprawdzamy w trzech wierszach przy $L=13$.
Dla niedodatniego maksimum $E=0$ i pomijamy przenosiny.
Pozostaje (8) bez $-LE$. Dla $k=1$ wynosi ona
$(.5-u-v)^2+(L-5)R\ge0$.

### 4.2. Małe u oraz k = 2

Pozostaje wykazać

$$
.25-u-4v+(u+2v)^2+(L-2)R-h_d\ge0. \tag{9}
$$

Użyjemy pary ograniczeń $L-2\ge a$ oraz $s\le b_0$ z tabeli.
Gdy $L<15$, musi być $x=13$. Średni obwód przekracza
$n-1+(x+1)/[4L(L+1)]$. Z nierówności (1) w 004 dla parametru $y$
mamy $Y_C\le n-1+1/(4y)-(x-y)s^2$. Dla $L<14$ wybór $y=9$
daje $s^2<1/360$, a dla $L<15$ wybór $y=8$ daje $s^2<1/300$.
W pozostałym przypadku wystarcza $s\le1/13$.

Z (2) oraz $h_i\le2s\sqrt{l_i}$ mamy

$$
R\ge2uv-b_0^2(u+v+H),\qquad
h_d\le b_0^2+b_0\sqrt{b_0^2+4v}
\le b_0^2+b_0\left(.28+\frac{b_0^2+4v}{1.12}\right).
$$

Wstawmy te oszacowania do (9), korzystając z $(L-2)R\ge aR$.
Dostajemy dolną granicę $Q=c_0-pu-qv+(u+2v)^2+2auv$, gdzie

$$
c_0=.25-ab_0^2 H-b_0^2-b_0(.28+b_0^2/1.12),\qquad
p=1+ab_0^2,\qquad q=4+ab_0^2+4b_0/1.12 .
$$

| Zakres | $a$ | $b_0$ | $Q(.21,0)$ większe niż | $c_0-(p+q)^2/(4(9+2a))$ większe niż |
|---|---:|---:|---:|---:|
| $13\le L<14$ | 11 | .053 | .057 | .007 |
| $14\le L<15$ | 12 | .061 | .049 | .011 |
| $15\le L$ | 13 | $1/13$ | .033 | .005 |

Minimum na trójkącie $0\le v\le u\le.21$ wypada na brzegu, bo
wyznacznik hesjanu to $16-(4+2a)^2<0$. Na $v=0$ funkcja maleje
z $u$, a na $u=.21$ rośnie z $v$. Ostatnia kolumna ogranicza od dołu
wartości na $u=v$ przez dopełnienie kwadratu.

### 4.3. Duże u oraz F po stronie c bez d

Niech $J$ będzie sąsiadem $c$ poza $d$. Przy przydzielaniu krawędzi
rezerwujemy też jedną dla $J$. Przenosimy $r_J=2.5$. Dotychczas
przeniesiono najwyżej 6 po stronie $c$. Po podzieleniu przez $L$
dodatkowy wkład wraz ze stratą na krawędzi przy $J$ jest co najmniej

$$
\left[2.5\left(1-\frac{6+2.5+1}{13}\right)-H\right]h_J
+\left[1-H-\frac{2.5\cdot3.5}{13}\right](l_J-h_J)
\ge\frac{13}{24}h_J\ge\delta_c .
$$

W (8) pozostaje więc
$(.5-u)^2-(1-2u)v+(L-5)R-L\delta_d$.
Stosujemy $R\ge(2u-H)v$ i $\delta_d\le2\eta_d v$.
Wystarcza $(L-5)(2u-H)\ge1-2u+2L\eta_d$.
Dla $l_d\le1/3$ podstawiamy $u\ge.21$, $\eta_d\le4/169$.
Dla $l_d>1/3$ mamy $u\ge v\ge7/24$ oraz $\eta_d=H$.
W obu przypadkach wystarcza sprawdzenie przy $L=13$ po podzieleniu przez $L$.

## 5. Duże u w pozostałych przypadkach

Pozostają dwa przypadki przy $u>.21$. Albo $d\in F$, albo całe $F$
jest po przeciwnej stronie niż $c$.
Niech $N=\{d,j\}$ będzie zbiorem obu sąsiadów $c$ w $C$.
W tym punkcie $I=F\setminus N$, $f_i=\mathbf1_{i\in F}$,
$\Delta=1-2u$, $\nu_i=p_{cP_i}$. Mamy
$\nu_d=l_c$, $\nu_j=w_c=1-u+h_c/2$.
Usuwamy $c$ i przydzielamy różne krawędzie ścieżki do $N\cup I$.
Z (3) otrzymujemy

$$
e_C+\sum_F q_i\le h_c+\sum_{i\in N}(p_{ci}-\nu_i)
+\sum_{i\in N\cup I}[(1+f_i)h_i-(1-(1+f_i)\eta_i)l_i].
$$

Bierzemy masę 1 na $c$ oraz $L-\Delta/2,L+\Delta/2$ na $P,Q$.
Przenosimy $r_i$ z $P_i$ do $i$ dla $i\in N\cup I$. Tym razem suma
mas wynosi $2L+1$. Po rozwinięciu testu zachodzi

$$
LM\ge Lh_c+\frac{\Delta^2}4+
\sum_{i\in N\cup I}
\left[Lr_i h_i+r_i(p_{ci}-\nu_i-\sigma_i\Delta m_i)-r_i^2 l_i\right]
-\sum_{i<k}r_i r_k K_{ik}.
$$

Dla $i\in N$ stosujemy Ptolemeusza do części z mnożnikiem $L-r_i>0$,

$$
p_{ci}-\nu_i\le \nu_i h_i+\sigma_i\Delta l_i .
$$

Dla $i\in I$ korzystamy z $p_{ci}-\nu_i\ge-l_i$.
Po odjęciu $L(e_C+\sum_F q_i)$ i pominięciu $\Delta^2/4$ pozostaje
dolna granica $\sum_i(A_i h_i+B_i l_i)-\sum_{i<k}r_i r_k K_{ik}$,
gdzie

$$
\begin{array}{c|l|l}
 & A_i&B_i\\ \hline
i\in N&
L(r_i-1-f_i-\nu_i)+r_i(1+h_c)/2&
L(1-\sigma_i\Delta-(1+f_i)\eta_i)-r_i^2\\
i\in I&
L(r_i-2)-r_i/2&
L(1-2H)-r_i(r_i+1+\sigma_i\Delta)
\end{array}
$$

Przyjmijmy

$$
r_d=\frac{1+f_d+l_c}{1+1/(2L)},\qquad
r_j=\frac{1+f_j+\nu_j}{1-(r_d-1/2)/13},\qquad
r_i=\begin{cases}2.53&d\in F,\\2.38&d\notin F\end{cases}
\quad(i\in I).
$$

Wartości w tabeli wynikają z $l_c\le u+1/24$, $\nu_j\le1-u+1/24$.
Wystarcza masy na obu końcach, gdyż $L-\Delta/2\ge12.5$ i $|F|\le2$.

| Przypadek | Górna granica $r_d$ | Górna granica $r_j$ |
|---|---:|---:|
| $d\in F$ | 2.542 | 2.18 |
| $d\notin F,\ j\in F$ | 1.542 | 3.09 |
| $d,j\notin F$ | 1.542 | 2 |

Mamy $A_d\ge0$, $A_j\ge r_j r_d$, co pokrywa koszt pary $d,j$.
Dla $i\in I$ niech $k$ będzie punktem $N$ po przeciwnej stronie.
Z tabeli $A_i\ge r_i r_k$ i
$B_i\ge13\cdot(5/6)-2.53\cdot4.11>0$, gdyż $0\le\Delta\le.58$.
Wszystkie pary różnych barw są rozliczone.

Dla $B_d\ge0$ wystarczy

$$
13(2u-2\eta_d)\ge
\frac{(2+u+1/24)^2}{(1+1/26)^2},
$$

ponieważ $r_d^2/L$ maleje z $L$. Różnica stron jest wklęsła w $u$.
Dla $\eta_d\le4/169$ wystarczy sprawdzić $.21$ i $.5$, dla
$\eta_d=H$ wystarczy $7/24$ i $.5$.

Wszystkie koszty par wewnątrz $F$ pokrywa składnik $LR_{ab}$ w (5)
przy $|F|=2$, gdyż iloczyn mas nie przekracza $3.09^2$.
Jeżeli $d\in F$ lub $j\in F$, rozliczono już każdą parę i wystarcza
$B_j\ge13(1-2H)-3.09^2>0$.

Pozostaje $d,j\notin F$, czyli $F=I$ po stronie $j$.
Z (2) koszt par z $j$ to najwyżej
$2.38r_j(2l_j+\mathbf1_{|F|=2}R_{ab})$.
Dla dwóch punktów $F$ wystarcza $2.38^2+2.38r_j<13$.
Przy $l_j$ potrzebujemy

$$
r_j^2+2\cdot2.38r_j\le13(1+\Delta-H).
$$

Dla $u\le.43$ używamy $r_j\le2$ i $\Delta\ge.14$.
Dla $u>.43$ wzór na $r_j$ daje $r_j\le1.76$ i wystarcza $\Delta\ge0$.
To kończy dowód (5) i twierdzenia.
