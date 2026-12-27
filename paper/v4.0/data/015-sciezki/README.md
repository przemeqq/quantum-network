# 015 · Ostra poprawka dla cykli nieparzystych od długości 11

Niech $t\ge2$ i niech $n\ge11$ będzie nieparzyste. Ustalamy rozkład grafu
prostego na $t$ rozłącznych krawędziowo cykli długości $n$. Zgodność oznacza
wspólne kolorowanie A, B, S z jedną pozycją S na cykl i naprzemienną
ścieżką A, B po usunięciu S. Dla $x=n-2\ge9$ zachodzi

$$
\boxed{\displaystyle \max_{\text{rozkłady niezgodne}}\kappa_{\rm P}(G)
=T=t(n-1)+\frac{(t-1)^2}{4(tx+1)}.}
$$

Maksimum pozostaje takie samo dla grafów spójnych. Osiągalność daje
[005, §6](../005-nieparzyste/README.md). Górną granicę wykażemy dla
wszystkich dopuszczalnych tabel odległości.

## 1. Sprowadzenie do ścieżki

Załóżmy, że suma obwodów przekracza $T$ na niezgodnym rozkładzie.
Stosujemy [014, §1–2](../014-obrecz/README.md). Dla średnicy $D=d(P,Q)$
piszemy $p_{ij}=d(i,j)/D$, $s=\sqrt{1-D}$, $L=(tx+1)/(t-1)\ge9$,

$$
M=\frac{(L+1)s^2+1/(4L)}D,\qquad
e_C=Y_C/D-(n-1),\qquad 0<e_C\le M,\qquad
\sum_C(M-e_C)<M. \tag{1}
$$

Tutaj $Y_C$ oznacza obwód cyklu $C$. Barwę określa bliższy koniec średnicy.
Remisy rozstrzygamy zawsze tak samo. Każdy cykl rozkładu ma dokładnie jedną
krawędź jednobarwną. Graf złożony z tych krawędzi jest dwudzielny według
[twierdzenia z 014](../014-obrecz/README.md).

Nazwijmy punkt zablokowanym, gdy na pewnym cyklu rozkładu nie jest końcem
jego krawędzi jednobarwnej. Jeżeli w każdej składowej grafu dwudzielnego
wszystkie takie punkty leżą po jednej stronie, drugiej stronie możemy nadać
S. To dałoby zgodność. Istnieje więc prosta ścieżka nieparzystej długości
w grafie krawędzi jednobarwnych

$$
f,y_1,\ldots,y_{2k},g,\qquad k\ge0,
$$

której oba końce są zablokowane. Każda krawędź pochodzi z innego cyklu
rozkładu. Nazwiemy te cykle cyklami ścieżki. Punktom $f,g$ przypisujemy
po jednym cyklu, który je blokuje. Te dwa cykle mogą się pokrywać, mogą
też należeć do cykli ścieżki. Dla cyklu $C$ zbiór przypisanych mu punktów
oznaczamy przez $F_C\subseteq\{f,g\}$. Cykle z $F_C\ne\varnothing$ spoza
cykli ścieżki nazywamy zewnętrznymi. Naszym celem jest wykazanie, że cykle
ścieżki razem z zewnętrznymi dają w (1) stratę co najmniej $M$.

## 2. Oszacowania lokalne

Zachowujemy oznaczenia $l_i,w_i$ na mniejszą i większą odległość od $P,Q$
w skali $p$. Niech

$$
h_i=l_i+w_i-1,\qquad m_i=l_i-h_i/2,\qquad t_i=l_i-h_i,\qquad H=1/8.
$$

Z $s<1/x$ i [014, §1](../014-obrecz/README.md) mamy
$0\le h_i\le\min(l_i,2s\sqrt{l_i},H)$, $m_i\le1/2$ i $l_i\le9/16$.
Dla par tej samej barwy i różnych barw stosujemy odpowiednio

$$
\begin{aligned}
R_{ij}&=l_i+l_j-p_{ij},&
2m_i m_j-h_i h_j/2&\le R_{ij}\le2\min(l_i,l_j),\\
K_{ij}&=w_i+w_j-1-p_{ij},&
K_{ij}&\le\min(h_i,h_j).
\end{aligned}
$$

Ponadto dla trzech punktów tej samej barwy
$R_{iJ}+R_{jJ}\le2l_J+R_{ij}$ z trójkąta.

Dla różnych barw wprowadźmy $\xi_{iJ}=[p_{iJ}-w_i]_+$. Wtedy

$$
1-p_{iJ}\ge t_i-\xi_{iJ},\qquad
\xi_{iJ}\le \eta_i l_i,\qquad \xi_{iJ}\le l_i h_J,\qquad
\eta_i=\begin{cases}4/81&l_i\le1/3,\\1/8&l_i>1/3.\end{cases} \tag{2}
$$

To [nierówność (3) z 012](../012-krotsze/README.md), której dowód
wykorzystuje tylko $h_J\le 2s\sqrt{l_J}$ i $h_J\le H$.
Gdy $\xi_{iJ}>0$, mamy dokładnie $K_{iJ}=-\xi_{iJ}-t_J$.

Niech $cd$ będzie krawędzią jednobarwną cyklu. Po jej usunięciu pozostaje
ścieżka naprzemienna. Przy każdym końcu bierzemy poprawkę z (2) na jego
krawędzi w tej ścieżce i oznaczamy ją przez $\xi_c,\xi_d$. Wtedy

$$
e_C\le h_c+h_d-R_{cd}+\xi_c+\xi_d-\mathcal B, \tag{3}
$$

gdzie $\mathcal B$ jest sumą strat $1-p_{ij}$ na dowolnie wybranych innych
krawędziach ścieżki. Dla $i=f,g$ przez $\xi_i^0$ oznaczamy poprawkę
przy $i$ na jego skrajnym cyklu ścieżki.

### Wybór sąsiada

Jeśli przynajmniej jedna z poprawek $\xi_c,\xi_d$ jest dodatnia, wybierzmy
wśród odpowiadających dodatnim poprawkom sąsiadów taki punkt $J$, który
ma największe $h_J$. Dla $\lambda\ge4/9$ mamy

$$
\xi_c+\xi_d-\lambda R_{cd}\le\frac9{16}h_J. \tag{4}
$$

Gdy jedna poprawka zostaje pominięta, wystarczy samo (2). Przy obu
korzystamy z $h_J\le H$ i ograniczamy z góry
$l_c+l_d-\lambda R_{cd}/H$. Przy $u=m_c,v=m_d$ dostajemy

$$
u+v+u'+v'-\frac{2\lambda}H(uv-u'v'),\qquad
u'=\min(u,H/2),\quad v'=\min(v,H/2).
$$

To funkcja odcinkami afiniczna w każdej zmiennej. Wystarczy sprawdzić
obie zmienne w $0,1/16,1/2$ i $\lambda=4/9$. Maksimum wynosi $9/16$.
Gdy $u,v\le.204$ i $\lambda\ge8/9$, podstawienie $0,1/16,.204$
daje w (4) lepszą stałą $.267$.

### Rozliczanie krawędzi

Przy $J$ możemy użyć następnej krawędzi naprzemiennej ścieżki, o stracie
$b_J$. Z (2)

$$
b_J\ge\max(0,(1-\eta_J)t_J-\eta_J h_J).
$$

W szczególności dla $0\le a\le1-\eta_J$ zachodzi

$$
b_J-a t_J\ge-\frac{\eta_J}{1-\eta_J}a h_J\ge-a h_J/7 . \tag{5}
$$

Jeśli potrzebujemy też po jednej krawędzi dla punktów z $F_C$, wybieramy
różne krawędzie na ścieżce po usunięciu $cd$ oraz jej dwóch skrajnych
krawędzi. Każdemu z potrzebnych punktów przypisujemy krawędź wychodzącą
po skierowaniu ścieżki do dowolnego nieużywanego wierzchołka. Taki
wierzchołek istnieje, bo zostało $n-2\ge9$ wierzchołków, a potrzebujemy
najwyżej trzech. Jeśli $J\in F_C$, jego krawędź rozliczamy tylko raz.

## 3. Ścieżka długości co najmniej 3

Niech $k\ge1$. Wszystkie punkty ścieżki mają ten sam bliższy koniec
średnicy, który nazwiemy $P$. Podzielmy jej krawędzie na dopasowanie
$A=\{y_1y_2,\ldots,y_{2k-1}y_{2k}\}$ oraz resztę $B$.
Niech $D_A,D_B$ oznaczają sumy odległości na tych zbiorach,
$R_A,R_B$ sumy odpowiednich $R_{ij}$, a $S$ sumę odległości po
wszystkich parach punktów ścieżki. Mamy

$$
S\ge kD_A+2D_B-l_f-l_g. \tag{6}
$$

Wśród $2k$ punktów wewnętrznych każdy wiersz odległości ma sumę co najmniej
$D_A$ z trójkąta. Pozostałe odległości obejmują z każdego z $f,g$ po jednym
oszacowaniu każdej wewnętrznej krawędzi $B$. Dwie skrajne krawędzie
$B$ liczymy bezpośrednio, a do ich powtórzenia wystarczy

$$
p_{f,y_1}+p_{g,y_{2k}}
\le p_{g,y_1}+p_{f,y_{2k}}+2p_{fg}
\le p_{g,y_1}+p_{f,y_{2k}}+p_{fg}+l_f+l_g .
$$

Dajmy masę 1 na każdym z $2k+2$ punktów i dodatkowo
$kL-k-2,kL$ na $P,Q$. Masy w tym samym punkcie dodajemy.
Łączna masa wynosi $k(2L+1)$. Przy
$\mathcal H=\sum_i h_i$, $U=\sum_i l_i$ na punktach ścieżki energia
$\sum_{i<j}a_i a_j p_{ij}$ wynosi

$$
k^2L(L+1)+kL\mathcal H-(k+2)U+S .
$$

Z (6) mamy
$S\ge(k+2)U-(k+1)(l_f+l_g)-kR_A-2R_B$.
Jeśli dodatkowo zmienimy energię o $G$ przez przenosiny mas, test mas daje

$$
2\mathcal H-R_A-R_B+\frac{2G}{kL}\le
2kM+\gamma(l_f+l_g)-
\left(1-\frac2L\right)R_A-\left(1-\frac4{kL}\right)R_B,
\quad \gamma=\frac{2(k+1)}{kL}\le\frac49 . \tag{7}
$$

### Poprawki przy punktach wewnętrznych

W każdym cyklu ścieżki uwzględniamy na razie poprawki tylko przy punktach
wewnętrznych $y_i$. Dla każdej krawędzi z taką dodatnią poprawką wybieramy
jeden punkt $J$ jak w (4). Z $Q$ przenosimy do niego $r=.8$ jednostki.
Suma przenosin $a\le.8(2k+1)$ nie przekracza $kL$.
Liczymy osobno wystąpienia tego samego punktu. Zysk wynosi

$$
G=\sum_J r\left[kL h_J-k t_J-\sum_i K_{iJ}\right]
-\frac12\sum_{J,Z}r^2R_{JZ}.
$$

Sumujemy po wszystkich $2k+2$ punktach ścieżki, a w części kwadratowej
także po przekątnej. Istotnie, $P,Q$ dają w części liniowej
$kL h_J+(k+2)t_J$ i każdy punkt ścieżki daje $-t_J-K_{iJ}$.
Jeden $K_{iJ}$ jest najwyżej $-t_J$, pozostałe są najwyżej $h_J$.
Z $R_{JZ}\le l_J+l_Z$ otrzymujemy

$$
G\ge\sum_J r\left[(kL-2k-1-a)h_J-(k-1+a)t_J\right].
$$

Przy każdym $J$ bierzemy stratę $b_J$ z (5).
Żaden z tych punktów nie należy do $F_C$, bo ma barwę przeciwną do $P$.
Ponieważ $a\le1.6k+.8$ oraz $L\ge9$, mamy

$$
\frac{2r(k-1+a)}{kL}\le\frac78,\quad
\frac{2r}{kL}\left(kL-2k-1-a-\frac{k-1+a}7\right)\ge\frac9{16}.
$$

W drugiej nierówności wystarcza podstawienie $k=1,L=9$ po wstawieniu
górnej granicy na $a$. Zatem $2G/(kL)+\sum b_J$ pokrywa prawe strony (4).
Oba współczynniki przy $R_A,R_B$ w (7) są co najmniej $4/9$.

### Poprawki przy f i g

Po zsumowaniu (3) na cyklach ścieżki i zastosowaniu (7) mamy najwyżej
$2kM$ oraz po jednej dodatkowej wielkości

$$
q_i=\gamma l_i-h_i+\xi_i^0,\qquad i=f,g. \tag{8}
$$

Wynika to z pojedynczego wystąpienia $h_f,h_g$ w sumie (3), a podwójnego
w (7). Gdy punkt przypisano cyklowi ścieżki, jego dodatkowa krawędź
z §2 daje stratę co najmniej $(1-\eta_i)l_i-h_i\ge q_i$.

Dla cyklu zewnętrznego $C$ udowodnimy $e_C+\sum_{F_C}q_i\le M$.
Niech $cd$ będzie jego krawędzią jednobarwną, a $P$ jej bliższym
końcem średnicy. Nazwy $P,Q$ wolno ustalić na nowo w tym osobnym teście.
Dodatkowa krawędź każdego $i\in F_C$ daje po opłaceniu $q_i$ zapas

$$
(1-\gamma-2\eta_i)l_i\ge(11/36)l_i .
$$

Zaczynamy od mas $L+1,L$ na $P,Q$ i przenosimy po 1 z $P$ do $c,d$.
Test mas daje $LM\ge L(h_c+h_d)-R_{cd}$.
Gdy jest dodatnia poprawka, do wybranego $J$ z (4) przenosimy 1 z $Q$.
Zysk jest co najmniej $(L-2)h_J-t_J$, bo wynosi dokładnie
$Lh_J-t_J-K_{cJ}-K_{dJ}-l_J$.
Jeśli $J\in F_C$, zapas $L(11/36)l_J$ pokrywa $t_J$.
W przeciwnym razie używamy $Lb_J$ i tracimy najwyżej $h_J/7$ z (5).
W obu przypadkach wystarcza $L-2-1/7\ge(9/16)L$ i (4) dla
$\lambda=1-1/L$. Bez dodatniej poprawki wystarcza pierwszy test.
To dowodzi oszacowania dla cyklu zewnętrznego.

Łącznie $2k+1$ cykli ścieżki i $b$ cykli zewnętrznych dają najwyżej
$(2k+b)M$. To przeczy (1).

## 4. Ścieżka długości 1

Jedyny cykl ścieżki ma krawędź jednobarwną $fg$. Oba punkty muszą być
przypisane do cykli zewnętrznych. Z (3) ten cykl daje najwyżej
$h_f+\xi_f^0+h_g+\xi_g^0-R_{fg}$. Wystarczy zatem dla każdego cyklu
zewnętrznego $C$ z $F=F_C$ wykazać

$$
e_C+\sum_{i\in F}(h_i+\xi_i^0)\le M+\mathbf1_{|F|=2}R_{fg}. \tag{9}
$$

Niech $cd$ będzie krawędzią jednobarwną $C$ i $P$ jej bliższym
końcem średnicy. Ponownie użyjemy mas $L+1,L$ na $P,Q$ i przeniesiemy
po 1 z $P$ do $c,d$. Dodatkowo do każdego $i\in F$ przenosimy po 2
z jego bliższego końca średnicy. Po tych przenosinach może dojść
jeszcze jedna z $Q$ o masie najwyżej $1.5$. Wszędzie wystarcza $L\ge9$.

W (3) dla każdego $i\in F$ przypisujemy jedną krawędź według §2.
W sumie z $h_i+\xi_i^0$ otrzymujemy więc składnik najwyżej

$$
2h_i-(1-2\eta_i)l_i .
$$

W dalszym rachunku porównujemy obie strony (9) pomnożone przez $L$.
Stosujemy test mas, w którym energia początkowych mas $L+1,L$
może wzrosnąć o najwyżej $LM$. Koszt wzajemny przenosin do $f,g$,
jeśli obie występują, to $4R_{fg}$. Pokrywa go $LR_{fg}$ w (9).

### 4.1. Punkty F po stronie P

Każda przenosina do $i\in F$ wnosi przed kosztami z innymi punktami
$2L h_i-2l_i$. Koszt z $c,d$ wynosi
$2(R_{ci}+R_{di})\le4l_i+2R_{cd}$ z trójkąta.
Po odjęciu $L$ razy lewej strony (9) zostaje dolna granica

$$
(L-1-2|F|)R_{cd}-L(\xi_c+\xi_d)
+\sum_{i\in F}[L(1-2\eta_i)-6]l_i .
$$

Każdy składnik sumy jest co najmniej $2h_i$.
Dla $l_i\le1/3$ wystarcza $9(1-8/81)-6>2$, a dla większego $l_i$
stosujemy $l_i\ge(8/3)h_i$.

Gdy jest dodatnia poprawka, wybieramy $J$ jak w (4) i przenosimy
$r=1.5$ z $Q$ do $J$. Przed kosztami z $F$ przybywa co najmniej
$r(L-1-r)h_J-r^2 t_J$. Koszt z każdym $i\in F$ to
$2r K_{iJ}\le3\min(h_i,h_J)$. Po użyciu zapasu $2h_i$ wystarczy
zapłacić $h_J$ za każdy $i$. Punkt $J$ ma przeciwną barwę niż $F$,
więc dostępne jest także $Lb_J$. Z (5) otrzymujemy łącznie co najmniej

$$
[1.5(L-2.5)-2-2.25/7]h_J\ge(9/16)Lh_J.
$$

To wystarcza z (4), bo $L-1-2|F|\ge(4/9)L$.

### 4.2. Punkty F po stronie Q

Tym razem przenosina do $i\in F$ wnosi przed kosztami z innymi punktami
$2L h_i+2h_i-6l_i$. Po uwzględnieniu $c,d$ otrzymujemy zapas

$$
B_i=[L(1-2\eta_i)-6]l_i+2h_i-2K_{ci}-2K_{di}
\ge[L(1-2\eta_i)-6]l_i-2h_i\ge0. \tag{10}
$$

Pozostaje więc wykazać, że pokryjemy $L(\xi_c+\xi_d)$ z
$(L-1)R_{cd}$, z zapasów $B_i$ oraz z ewentualnej dodatkowej
przenosiny do jednego sąsiada $J$ z dodatnią poprawką.

Niech $i$ oznacza koniec $cd$ przy wybranym $J$, a $j$ drugi koniec.
Piszemy $\xi=\xi_i$. Dodatkowa przenosina $r$ z $Q$ do $J$ wnosi
przed kosztami z $F$ co najmniej

$$
r(L-1-r)h_J+r\xi+r(h_J-h_j)_+-r^2t_J,
$$

gdyż $K_{iJ}=-\xi-t_J$ oraz $K_{jJ}\le\min(h_J,h_j)$.
Koszty z $F$ to $2r\sum_{a\in F}R_{aJ}$, co z trójkąta daje najwyżej
$4r l_J+2r\mathbf1_{|F|=2}R_{fg}$. To działa także dla $J\in F$,
bo $R_{JJ}=2l_J$. Składnik z $R_{fg}$ łącznie z wcześniejszym
$4R_{fg}$ mieści się w $LR_{fg}$.

**Gdy $J\notin F$**, bierzemy $r=1.3$. Po odjęciu $4r l_J$
i dodaniu $Lb_J$ mamy co najmniej

$$
(L-9)h_J+3.15 h_J+1.3\xi+1.3(h_J-h_j)_+. \tag{11}
$$

Istotnie, przy $L=9$ do sprawdzenia zostaje
$3.51h_J-6.89t_J+9b_J\ge3.15h_J$.
Dla $l_J\le1/3$ wystarczy (5) i $3.51-6.89\cdot4/77>3.15$.
Dla $l_J>1/3$ mamy $t_J\ge(5/3)h_J$, więc
$9b_J\ge(63/8)t_J-(9/8)h_J$ wystarcza.
Zwiększenie $L$ wnosi co najmniej $(L-9)h_J$.

**Gdy $J\in F$**, bierzemy $r=.5$. Krawędź przy $J$ została już
przydzielona w (10). Używamy pełnego $B_J$ z $K_{iJ}=-\xi-t_J$,
co poprawia dolną granicę w (10) o $2(l_J+\xi)$.
Po odjęciu $4r l_J$ dostajemy co najmniej

$$
(L-9)h_J+\frac{10}3 h_J+2.5\xi+.5(h_J-h_j)_+. \tag{12}
$$

Przy $L=9$ część bez ostatnich dwóch składników wynosi co najmniej
$[9(1-2\eta_J)-4]l_J-.25h_J-2.25t_J$.
Gdy $l_J\le1/3$, współczynnik przy $l_J$ jest większy niż $4.11$.
Gdy $l_J>1/3$, wynosi $2.75$, więc wystarcza $t_J\ge(5/3)h_J$.
Wzrost $L$ daje w sumie z (10) co najmniej $(L-9)h_J$.

### 4.3. Wybór J w przypadku 4.2

Oznaczmy końce tak, by $u=m_c\ge v=m_d$. Dla $u\le.204$ użyjmy
wyboru z (4) i $\lambda=8/9$. Wtedy

$$
L(\xi_c+\xi_d)-(L-1)R_{cd}\le .267 L h_J.
$$

Wystarcza każda z granic (11), (12). Jeżeli obie poprawki znikają,
nie potrzeba przenosin.

Dla $u>.204$ zachodzi

$$
R_{cd}\ge(2u-H)v,\qquad
\xi_d\le 2Hv,\qquad 8R_{cd}\ge9\xi_d .
$$

Jeśli $\xi_c=0$, to wystarcza. W przeciwnym razie wybieramy sąsiada $J$
przy $c$. Ponieważ $\xi_c\le l_c h_J\le h_J$, wystarczy sprawdzić
pozostały rachunek przy $L=9$. Istotnie, $\xi_d\le8R_{cd}/9$,
więc przyrost lewej strony jest co najwyżej
$(L-9)(\xi_c+\xi_d-R_{cd})\le(L-9)h_J$.
Gdy $u\le.33$, stosujemy
$l_c\le.33+1/16$ i

$$
(9-1.3)l_c<3.15,\qquad (9-2.5)l_c<10/3.
$$

Gdy $u>.33$, mamy jeszcze
$8R_{cd}-9\xi_d\ge(8u-1.625)h_d$.
Po dodaniu dodatniej części z (11) albo (12) otrzymujemy więc
dodatkowo co najmniej $\min(8u-1.625,r)h_J$.
Dla $.33<u\le.38$ wystarczają

$$
7.7(.38+1/16)<3.15+1,\qquad
6.5(.38+1/16)<10/3+.5.
$$

Dla $u>.38$ mamy $8u-1.625>1.3$, a
$7.7\cdot9/16<3.15+1.3$ i $6.5\cdot9/16<10/3+.5$.
To kończy dowód (9). Wraz z cyklem o krawędzi $fg$ otrzymujemy
ponownie stratę co najmniej $M$, wbrew (1).
