# 085 · Trzy pięciokąty przy $L\ge7$, także przy $\delta>0$

**Twierdzenie.** Przy założeniach [084](../084-para-piec/README.md)
i $0<a\le1/14$ zachodzi (9) z tamtej pracy.
Dowód obejmuje wszystkie 12 układów z [027](../027-trzy-pieciokaty/README.md)
bez certyfikatów programowania liniowego.

## 1. Geometria

Dzielimy odległości przez $D$. Używamy $e_C=Y_C/D-4$, $M=M_6$ z 084,
$\ell_i,w_i,t_i=1-w_i,h_i=\ell_i-t_i,x_i=\ell_i+t_i$ z 027.
Oznaczmy $q=1/L\le1/7,\ E=2q^2,\ H=1/10,\ U=11/20,\ G=1.52q$.
Zakładamy $\sum_C e_C>2M$. Z końca 084 wszystkie $e_C>0$, każdy cykl
ma jedną krawędź jednobarwną i zachodzi jeden z trzech przypadków z 027.
Z (8) w 084 dla trójkąta $P,Q,i$ i osobno dla trzech pięciokątów,
przy $g_C=\sum_{i\in C}h_i-e_C$ w skali znormalizowanej, mamy
$$
 h_i\le M_4\le H,\qquad \ell_i\le U,\qquad
 \sum_C g_C<\frac{2L}{L-2}(3M_4-2M_6)
 =\frac{2L(a+a^2)}{(L-2)D}\le G.
$$
Użyto $\delta\le a^2$, $D\ge97/98$. Z testu na trzech punktach
$h_i^2\le4s^2\ell_i w_i\le E\ell_i$, więc $h_i-t_i\le E$.

Jak w 016 oznaczamy dla jednakowych barw $R_{ij}=\ell_i+\ell_j-p_{ij}$,
a dla przeciwnych $K_{iJ}=w_i+w_J-1-p_{iJ}$. Mamy
$$
 R_{ij}\ge\ell_i t_j+\ell_j t_i,\quad R_{ix}+R_{jx}\le2\ell_x+R_{ij},
 \qquad K_{iJ}\le\ell_i\ell_J.
$$
W cyklu $(i,J,y,Z,j)$ piszemy $\xi_i=p_{iJ}-w_i$, $b_J=1-p_{Jy}$,
analogicznie dla $j,Z$. Z Ptolemeusza
$$
 \xi_i\le\ell_i h_J-(1-x_i)t_J,\qquad
 b_J\ge t_y-\ell_y h_J+(1-x_y)t_J.
$$
Gdy $\ell_i\le1/3$, to $1-x_i\ge\ell_i$ i $\xi_i\le E\ell_i$.
Ta sama zasada daje $b_J\ge[t_J-E\ell_J]_+$ przy $\ell_J\le1/3$.

Mamy
$$
 e_C=h_i+h_j-R_{ij}+\sum(\xi_i-b_J),\qquad
 g_C=R_{ij}+h_y+\sum(h_J-\xi_i+b_J).
$$
Stąd $\ell_J\le g_C+UH<1/3$ przez $b_J\ge t_J-\ell_J h_y$
i $1-\ell_J\ge0$. Ponadto $g_C\ge 2(1-H)\ell_y-h_y$, więc
$\ell_y<1/3$. Z $1-U-\ell_y\ge0$ wynika dalej
$g_C\ge R_{ij}+x_y$. W szczególności $\ell_i+\ell_j\le1$
dla krawędzi jednobarwnej, bo w przeciwnym razie obie liczby
przekraczają $.45$ i $R_{ij}\ge2\cdot.45\cdot.35>G$.

## 2. Mieszanie testów mas

Początkowo dajemy masy $L+1,L$ na $P,Q$. Ich łączna energia może wzrosnąć
o $LM+L(L-5)\delta/D$. Będziemy stosować wektor mas $V$ tej samej sumy,
otrzymany przez przenosiny. Niech
$$
 r=3/4,\qquad z=(L-5)/2,\qquad B_0=(1+z)/L=1/2-3q/2.
$$
W każdym teście poniżej $V$ zawiera co najmniej $z$ masy na każdym
z $P,Q$. Przy $\delta>0$ dokładamy do $V$ wektor $z(B-A)$ z 084.
W tym paragrafie piszemy $K_*,H_*,t_*,w_*$ na odpowiednie $K,H,t,w$
z 084 **podzielone przez $D$**. Niech $\rho(v)=\langle B-A,v\rangle$
w naszej skali. Z 084 i 073 mamy
$$
 \rho(P)+\rho(Q)=H_*,\qquad -t_*\le\rho(P),\rho(Q)\le H_*+t_*,
 \qquad \rho(T)\ge -2t_*-g_T
$$
dla dowolnego trójkąta $T$ mas jednostkowych, gdzie
$g_T=\sum_{i\in T}h_i-\sum_{ij\in T}p_{ij}+2$.
Przez $P,Q$ rozumiemy też jednostkowe masy na tych punktach.
Pierwsza dolna granica wynika z trójkąta przez $P$ albo $Q$.

Jeśli
$$
 \rho(V)\ge (L-1-2r)H_*-(2+3r)t_*-F,
$$
to **przyrost energii po przenosinach do $V$ pomniejszony o $zF$
jest najwyżej $LM$**. Rzeczywiście mieszanie zwiększa energię o
$z\rho(V)+z^2(K_*-H_*)$, zaś
$$
 z\left[\tfrac L2H_*+zK_*-(2+3r)t_*\right]\ge L(L-5)\delta/D.
$$
Z (6) w 084 współczynniki w nawiasie przy $w_*,t_*$ są co najmniej
$z-L/7,6L/7-17/4\ge0$, przy $\delta/D$ co najmniej $12L/7+2z\ge2L$.
Przy $\delta=0$ pogorszenie o $zF$ jest dozwolone bez mieszania,
bo wszystkie użyte $F$ są nieujemne.

Będziemy rozkładać $V$ na trójkąty z dwiema pozycjami $i,j$ barwy $P$
i trzecią $Q$. Wtedy $g_T=R_{ij}$. Gdy zastępujemy $Q$ przez
sąsiada $J$ punktu $i$, dostajemy
$$
 g_T=R_{ij}+h_J-\xi_i-(p_{jJ}-w_j)
 \le R_{ij}+(1+\ell_j)\ell_J-\xi_i.                    \tag{1}
$$
Użyto $K_{jJ}\le\ell_j\ell_J$. Trójkąty służą tylko do obliczenia $\rho$.

## 3. Krawędź z dwoma zablokowanymi końcami

Niech $fg$ będzie taką krawędzią cyklu $C_0$. Każdemu z $f,g$ przypisujemy
jeden z pozostałych dwóch cykli, w którym jest zablokowany. Obowiązuje
$$
 e_{C_0}\le h_f+h_g+E(\ell_f+\ell_g)-R_{fg}.
$$

W każdym pozostałym cyklu z krawędzią $cd$ używamy osobnego testu.
Lokalnie $P$ jest stroną $cd$, a $S$ stroną $f,g$. Z $P$ przenosimy
po 1 do $c,d$, z $S$ po $r$ do obu $f,g$ niezależnie od przypisań.
Można dodatkowo przenieść jednostkę z $Q$ do jednego sąsiada $J$
przy $c$ lub $d$ z $\xi>0$. Przyjmijmy, że wybrano stronę $c$.
Dla braku wyboru pomijamy wszystkie wyrazy opisujące dodatkową przenosinę.

Wektor $V$ składa się z $(L-1)A$, trójkąta $c,d,Q$ lub $c,d,J$
oraz $r(f+g-2S)$. Ostatni wektor bez czynnika $r$ jest różnicą
trójkąta $f,g,\bar S$ i wektora $A+S$, więc jego $\rho$ wynosi co najmniej
$-R_{fg}-2H_*-3t_*$. Z (1) w §2 wystarczy zatem
$$
 F=R_{cd}+rR_{fg}+(1+\ell_d)\ell_J-\xi_c .
$$

Po podzieleniu przez $L$ przyrost energii pomniejszony o $zF$
jest co najmniej
$$
 h_c+h_d-\tfrac12 R_{cd}-qr(r+1+z)R_{fg}
 +\sum_{i=f,g}r[h_i-q((1+r)\ell_i+t_i)]
 + h_J-D_d\ell_J+B_0\xi_c, \qquad D_d=\tfrac12+B_0\ell_d. \tag{2}
$$
Jeśli wybrany $J$ jest przypisany temu cyklowi, dodajemy do (2)
jeszcze $qr[(1-\ell_d)\ell_J+\xi_c]$. Ten zwrot obowiązuje również
w teście **bez** dodatkowej przenosiny, gdy wskazujemy tę samą
dodatnią poprawkę.

Sprawdźmy (2). Przenosiny do $c,d$ dają przed podzieleniem
$L(h_c+h_d)-R_{cd}$. Koszt między $f,g$ to $r^2R_{fg}$.
Dla $S=P$ pozostały wkład $i=f,g$ wynosi co najmniej
$r[Lh_i-(1+r)\ell_i-R_{cd}]$ przez trójkąt z §1.
Dla $S=Q$ wynosi $r[(L+1)h_i-(1+r)\ell_i-K_{ci}-K_{di}]$,
gdzie $K_{ci}+K_{di}\le(\ell_c+\ell_d)\ell_i\le\ell_i$.
Gdy $i=J$, dokładna wartość $K_{cJ}=-\xi_c-t_J$ daje wskazany zwrot.
Dodatkowa przenosina daje co najmniej
$Lh_J-(1+\ell_d+2r)\ell_J+\xi_c-rR_{fg}$.
Istotnie koszty z $f,g$ ogranicza $r(2\ell_J+R_{fg})$
z trójkąta dla $S=Q$, a dla $S=P$ wystarcza $2r\ell_J$.
Po odjęciu $zF$ używamy $q(1+2r+z)=1/2$.

### Rozliczenie końców

Punktowi przypisanemu na $J$ lub $Z$ przydzielamy jego krawędź do $y$,
a punktowi na $y$ jedną z dwóch krawędzi, omijając krawędź do wybranego
sąsiada, gdy taki jest. Dwa przypisania w tym samym cyklu mają tę samą
barwę i zajmują wtedy $J,Z$. Wszystkie przydziały są zatem rozłączne.
Każdy z nich daje stratę co najmniej $t_i-E\ell_i$.

Przy sumowaniu obu testów $2qr(r+1+z)\le1$. Po odjęciu odpowiedniego
składnika $e_{C_0}$ z obu wkładów $i$ w (2) i doliczeniu przydziału
zostaje co najmniej
$$
 V_i=v\ell_i+B_0 t_i,\qquad v=\tfrac12-\tfrac{21}8 q-4q^2>0.
$$
Wystarczy dla każdego z dwóch cykli pokryć
$\xi_c+\xi_d-\tfrac12 R_{cd}$. Pokażemy, że przy dodatniej $\xi_c$
możemy uzyskać co najmniej
$$
 W_c=(.45-.5\ell_d)h_J+.2\xi_c .                         \tag{3}
$$
Dla $\xi_d>0$ analogicznie, wybieramy tylko jedną stronę.
Przy $J$ bez przypisania jego krawędź do $y$ daje dodatkowo $b_J$.
Z $D_d\le.775<1-E$ oraz $b_J\ge[t_J-E\ell_J]_+$ mamy
$h_J-D_d\ell_J+b_J\ge (1-D_d/(1-E))h_J$, co wystarcza do (3).

Przy $J$ z przypisaniem używamy $V_J$ i zwrotu z (2).
Uśredniamy dwie nierówności, przyjmując test z dodatkową przenosiną
z wagą $\theta=.8-.6\ell_d$ i test bez niej z wagą $1-\theta$.
Piszemy $d'=\ell_d$, $v'=v+qr(1-d')$. Wystarczy sprawdzić
$$
 v'+B_0\ge\theta D_d,\quad
 v'+\theta(1-D_d)\ge .45-.5d',\quad qr+\theta B_0\ge.2.
$$
Pierwsza różnica jest najmniejsza przy $q=1/7$ i wtedy jest co najmniej
$.035-d'/28+(6/35)d'^2$.
Dla drugiej używamy $v'\ge.15-3d'/28$ i $D_d\le.5+.5d'$.
Różnica jest co najmniej $.10-(.2+3/28)d'+.3d'^2>0$.
W trzeciej wystarczą końce $q=0,1/7$, gdyż $\theta\ge.47$.

### Wybór strony

Niech $c'=\ell_c,d'=\ell_d$ oraz
$$
 T=5(c'[d'-.1]_++d'[c'-.1]_+)\le R_{cd}/(2H).
$$
Jeśli obie długości są najwyżej $.3$, wybieramy dodatnią poprawkę
o największym $h_J$, powiedzmy przy $c$. Wówczas wystarczy
$.8c'+1.5d'-.45\le T$. Jeśli $c'\ge.3$, wybieramy poprawkę
przy $c$, gdy jest dodatnia. Wystarczy
$d'+[.8c'+.5d'-.45]_+\le T$.
Gdy $c'\ge.3$ i $\xi_c\le0<\xi_d$, wystarcza test bazowy,
bo ostatnia nierówność daje $\xi_c+\xi_d\le d'H\le TH\le R_{cd}/2$.
Oba warunki wynikają z podstawienia końców odcinków o punktach
podziału $0,.1,.3,.55$, bo po odjęciu $T$ lewe strony są osobno
wypukłe w każdej zmiennej na tych odcinkach. Gdy nie ma dodatniej
poprawki, nie trzeba wyboru. To wystarcza do pokrycia przez (3)
i daje $\sum_C e_C\le2M$.


## 4. Trójkąt i ścieżka długości trzy

Na trójkącie przenosimy z $P$ po jednostce do wszystkich trzech
wierzchołków. Na ścieżce $f,i,j,g$ przenosimy z $P$ po jednostce
do $i,j$ oraz po $r$ do $f,g$. Punktami głównymi są odpowiednio
trzy wierzchołki i dwa wewnętrzne. Niech $u,v$ będą sumami $\ell,h$
na punktach głównych, $R$ sumą $R_{ab}$ na krawędziach między nimi.
Na ścieżce kładziemy $R'=R_{fi}+R_{jg}$, $m=\ell_f+\ell_g$,
$h=h_f+h_g$, na trójkącie $R'=m=h=0$. Na ścieżce oba końce są
zablokowane na pozycjach $y$ w różnych cyklach, więc $m\le G$.

Do obliczenia $\rho$ w §2 używamy następujących trójkątów z trzecią
pozycją $Q$.

* Na trójkącie każda z trzech krawędzi dostaje wagę $1/2$.
  Pozostaje $(L-2)A+Q/2$.
* Na ścieżce krawędź $ij$ dostaje wagę $1-r$, dwie pozostałe po $r$.
  Pozostaje $(L-1-2r)A+rQ$.

W obu przypadkach $
\rho(V)\ge (L-1-2r)H_*-(2+3r)t_*-F$
przy $F=R/2$ dla trójkąta i $F=(1-r)R+rR'$ dla ścieżki.
Możemy też przenieść jedną dodatkową jednostkę z $Q$ do sąsiada $J$
przy dowolnym punkcie głównym $i$. Zastępujemy $Q$ przez $J$ na
dwóch krawędziach przy $i$, których wagi sumują się do 1.
Z (1) wystarczy zwiększyć $F$ o $(1+n)\ell_J-\xi_i$, gdzie $n$
jest ważoną sumą długości $\ell$ na drugich końcach tych krawędzi.

Wkład do energii po podzieleniu przez $L$, pomniejszony o $qzF$,
jest bez dodatkowej przenosiny co najmniej
$$
 V_0=v+rh-qr(1+r)m-q(1+z\alpha)R-qr(2+z)R',
$$
gdzie $\alpha=1/2$ na trójkącie, $\alpha=1-r$ na ścieżce.
Dla ścieżki wykorzystano dokładnie rachunek 018, §2 dla $k=1$,
z pominięciem nieujemnego składnika $q(2r-r^2)R_{fg}$.
Na trójkącie samo rozwinięcie energii daje $Lv-R$ przed mieszaniem.
Dodatkowa przenosina zwiększa tę dolną granicę o
$$
 W_J=h_J-D_0\ell_J+B_0\xi_i,\qquad
 D_0=q[1+u-\ell_i+rm+z(1+n)] .
$$
Użyto $K_{iJ}=-\xi_i-t_J$ oraz $K_{jJ}\le\ell_j\ell_J$
dla pozostałych przenosin z $P$. Stąd
$$
 V_0+d\le M,\qquad d=\max(0,\max_J W_J).
$$

Wzdłuż ścieżki na każdym z dwóch cykli blokujących koniec $a$
odkładamy z obu strat $b_J$ po $t_a-E\ell_a$. Pozostała część
$b'_J=b_J-t_a+E\ell_a$ spełnia
$$
 b'_J\ge(1-x_a-\ell_a)t_J\ge(1-2G)t_J.
$$
Użyto $h_J-t_J\le E$ i $\ell_a\le x_a\le g_C\le G$
dla cyklu $C$ blokującego $a$. Na pozostałych cyklach $b'_J=b_J$.
Przy końcach $f,g$ stosujemy $\xi_a\le E\ell_a$.
Po zsumowaniu i wstawieniu $V_0\le M-d$ dostajemy
$$
 \sum_C e_C\le 2M-2d-\tfrac12 R
       +\sum_{J}[\xi_i-b'_J]_+,                             \tag{4}
$$
gdzie sumujemy tylko wystąpienia przy punktach głównych.
Istotnie $1-2q(1+z\alpha)\ge1/2$, $1-2qr(2+z)\ge0$,
a pozostałe wyrazy na ścieżce to
$$
 (3-2r)h+[2qr(1+r)-2+3E]m
 \le[-1/2+21q/8+6q^2]m\le0.
$$

Potrzebujemy jeszcze dwóch ograniczeń na $u$. Z 035 i 040, (3)
oraz (4) odpowiednio, albo bezpośrednio przez podstawienie
$x_i\in\{0,H,1\}$ w nierówności
$\sum x_i-\sum (x_ix_j-\min(x_i,H)\min(x_j,H))/(1-H)\le1$,
mamy $u\le1/2+v/2+R/(1-H)$.
Dla każdej krawędzi głównej $ij$ trójkąt $i,j,Q$ w (8) z 084
daje $h_i+h_j\le M_4+R_{ij}$. Zatem
$$
 u\le .575+1.37R\quad\text{na trójkącie},\qquad
 u\le .55+1.62R\quad\text{na ścieżce}.                    \tag{5}
$$



### Pojedyncza poprawka

Dla $C_J=[\xi_i-b'_J]_+>0$ oznaczmy $l=\ell_i$, $k=1-2G\ge.565$.
We wszystkich przypadkach
$$
 t_J\le\frac{E}{1-E}h_J+\frac{\xi_i-C_J}{k}.
$$
Dla $b'_J=b_J$ wynika to z $b_J\ge t_J-E\ell_J$ oraz $k\le1-E$,
dla pozostałych z $b'_J\ge k t_J$. Zatem
$$
 d\ge W_J\ge
 (1-D_0/(1-E))h_J-(D_0/k-B_0)\xi_i+(D_0/k) C_J .
$$
Ponieważ $D_0\ge B_0$ oraz $\xi_i\le l h_J$, otrzymujemy
$$
 d\ge (A_i-D_0 l/k)h_J+(D_0/k) C_J,\qquad
 A_i=1-D_0/(1-E)+B_0l.                                  \tag{6}
$$
Na trójkącie można w (6) przyjąć $k=1-E$. Pokażemy $A_i\ge D_0 l/k$
i $A_i\ge a_i>0$, gdzie
$$
 a_i=
 \begin{cases}
 .5-.25u+.75l&\text{na trójkącie},\\
 .45-.125u+.625l&\text{na ścieżce}.
 \end{cases}
$$
Wtedy z $h_J\ge C_J/l$ wynika $C_J\le l d/a_i$. Ta granica obowiązuje
też przy $C_J=0$.

Na trójkącie $n=(u-l)/2$ i
$D_0=.5+.25(u-l)-q(1.5+.25(u-l))$.
Z $E(.5+.25(u-l))\le.3q$ wynika
$D_0/(1-E)\le.5+.25(u-l)-1.2q$.
W szczególności $A_i\ge a_i$ dzięki $1.2\ge1.5l$.
Ponadto $A_i-D_0l/k\ge.5-.25(u-l)(1+l)>0$,
bo $u-l\le1.1$, $l\le.55$.

Na ścieżce przyjmijmy, że $i$ sąsiaduje z $f$.
Piszemy $p=u-l\le.55$, zatem $n=.25p+.75\ell_f$ i
$$
 \begin{aligned}
 D_0&=.5+.125p+q(-1.5+.375p)
       +(.375-1.125q)\ell_f+.75q\ell_g\\
 &\le.5+.125p+q(-1.5+.625p)
       +(.375-.375q)\ell_f+.75q\ell_g\\
 &\le.5+.125p-.586q-.57q^2,\qquad
 D_0/(1-E)\le.5+.125p-.49q .
 \end{aligned}
$$
Pierwsza nierówność dodaje $q(.25p+.75\ell_f)\ge0$.
Druga używa $m\le1.52q$ oraz $.75q\le.375-.375q$.
Ostatnia wynika z
$.096q+.57q^2\ge 2q^2\cdot.57$.
Stąd $A_i\ge .5-.125p+.5l-.335q\ge a_i$.
Także $A_i-D_0 l/k\ge 1-.57-(.57/.565-2/7)\cdot.55>0$.

### Suma poprawek

Piszemy $S=\sum_i\ell_i/a_i$ po punktach głównych.
Jeśli $S\le1$, to suma w (4) nie przekracza $2d$.
Gdy $S>1$, łączymy granice $C_J\le\ell_i d/a_i$ i $C_J\le\ell_i H$
z wagami $1/S$ oraz $1-1/S$. Ponieważ każdy punkt występuje dwa razy,
wystarczy
$$
 u-u/S\le2.5R .                                             \tag{7}
$$
Z wklęsłości funkcji $l/(A+Bl)$ dla $A,B>0$, przy ustalonym $u$,
dostajemy $u/S\ge .45+.1875u$ na ścieżce i $u/S\ge.5$ na trójkącie.
Na ścieżce wystarcza (5), bo $.8125(.55+1.62R)-.45\le2.5R$.

Na trójkącie z $\max\ell_i\le.5$ zachodzi $u-2.5R\le.5$.
Istotnie wystarczy wstawić $R\ge\sum_{ij}(\ell_i[\ell_j-H]_+
+\ell_j[\ell_i-H]_+)$ i sprawdzić $\ell_i\in\{0,.1,.5\}$ przez
osobną afiniczność na każdym przedziale. To daje (7).
Jeżeli natomiast $\ell_i\ge.5$ dla pewnego $i$, to $R\ge.4(u-\ell_i)$.
Z (5) i $R\le G$ mamy $u<.88$, więc
$a_i-\ell_i=.5-.25(u+\ell_i)>0$.
Dwie poprawki przy $i$ są najwyżej $2d$ łącznie, pozostałe
najwyżej $2H(u-\ell_i)\le R/2$.

W każdym przypadku (4) daje sprzeczność, co kończy dowód.

## 5. Sprawdzenie

[Skrypt](sprawdz.py) sprawdza rachunek stałych i wartości
w narożnikach. Z katalogu głównego projektu wykonaj

    python -B -X utf8 paper/v4.0/data/085-piec-male-a/sprawdz.py

Dla $5\le L\le7$ korzystamy z [086](../086-piec-duze-a/README.md).
