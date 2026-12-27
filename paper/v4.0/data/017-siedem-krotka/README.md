# 017 · Dwa zablokowane końce jednej krawędzi dla siedmiokątów

Niech $t\ge2$ i niech graf będzie sumą $t$ rozłącznych krawędziowo
siedmiokątów. Niech

$$
T=6t+\frac{(t-1)^2}{4(5t+1)}.
$$

**Twierdzenie.** Jeżeli dla dopuszczalnej pseudometryki suma obwodów
przekracza $T$, to po wyborze bliższego końca średnicy żadna krawędź
jednobarwna nie ma obu końców zablokowanych. Punkt jest zablokowany, gdy
na pewnym cyklu rozkładu leży poza końcami jego krawędzi jednobarwnej.

Jest to przypadek ścieżki długości 1 w [016, §3](../016-dziewiec/README.md).
Tak jak tam rozłożymy oba koszty na wszystkie pozostałe cykle. Tutaj
wybierzemy sąsiada na podstawie dwóch wielkości. Jedna to nadwyżka sumy
odległości do końców średnicy, druga to poprawka na jego krawędzi.
Ostatnie nierówności liczbowe sprawdzamy na ułamkach.

## 1. Oznaczenia i założenie o przeszkodzie

Stosujemy [014, §1](../014-obrecz/README.md) z $x=5$. Mamy średnicę
$D=d(P,Q)>0$, $p_{ij}=d(i,j)/D$, $s=\sqrt{1-D}$ oraz

$$
r=\frac2{t-1},\qquad L=\frac{5t+1}{t-1}=5+3r,\qquad
M=\frac{(L+1)s^2+1/(4L)}D .
$$

Z założenia o sumie obwodów $Y_C$ wynika

$$
e_C=Y_C/D-6\le M,\qquad
\sum_C(M-e_C)<M,\qquad
s^2<\frac1{24}-\frac3{4L(L+1)} . \tag{1}
$$

Ostatnia nierówność to (2) z 014 dla $y=3$. Każdy siedmiokąt ma
dokładnie jedną krawędź jednobarwną. Barwę określa bliższy koniec średnicy,
z ustalonym rozstrzyganiem remisów.

Przypuśćmy, że cykl $B$ ma krawędź jednobarwną $fg$ z oboma końcami
zablokowanymi. Każdemu z $f,g$ przypiszmy jeden cykl $C\ne B$, który
go blokuje. Oba przypisania mogą wskazać ten sam cykl. Piszemy
$F_C\subseteq\{f,g\}$ dla zbioru punktów przypisanych do $C$.

Jak w [016, §1](../016-dziewiec/README.md) oznaczamy mniejszą i większą
odległość od $P,Q$ w skali $p$ przez $l_i,w_i$. Wprowadzamy

$$
h_i=l_i+w_i-1,\qquad t_i=l_i-h_i,\qquad m_i=l_i-h_i/2 .
$$

W każdym zakresie obliczeń ustalamy górne granice
$s^2\le s_0^2$, $s^2/D\le S$, $s/(1-s)\le H<1/4$. Mamy
$0\le h_i\le\min(l_i,2s\sqrt{l_i},H)$, $m_i\le1/2$ i
$l_i\le u=(1+H)/2$. Dla par tej samej barwy i różnych barw stosujemy
odpowiednio

$$
\begin{aligned}
R_{ij}&=l_i+l_j-p_{ij},&
2m_i m_j-h_i h_j/2&\le R_{ij}\le2\min(l_i,l_j),\\
K_{ij}&=w_i+w_j-1-p_{ij},&
K_{ij}&\le\min(h_i,h_j).
\end{aligned}
$$

## 2. Dwie poprawki przy każdym z f,g

Dla punktów różnych barw oznaczmy $\xi_{iJ}=[p_{iJ}-w_i]_+$.
Ptolemeusz daje

$$
p_{iJ}-w_i\le l_i h_J-(1-2m_i)t_J,\qquad
\xi_{iJ}\le\min(t_i,H l_i).
$$

Dla $l_i\le1/3$ mamy $1-2m_i\ge l_i$, więc
$\xi_{iJ}\le l_i[2h_J-l_J]_+\le4s_0^2 l_i$.
Gdy $l_i>1/3$, przenieśmy z mas $3,3$ na $P,Q$ po jednej jednostce
z bliższego końca do $i,J$. Jeśli $\xi_{iJ}>0$, to
$K_{iJ}=-\xi_{iJ}-t_J$. W teście mas przyrost energii jest najwyżej
$9s^2/D$, zatem

$$
3h_i-l_i+2h_J+\xi_{iJ}\le9S,\qquad
\xi_{iJ}\le l_i\frac{9S-3h_i+l_i}{2+l_i}.
$$

Druga nierówność korzysta z $\xi_{iJ}\le l_i h_J$ i obowiązuje także
dla zerowej poprawki, bo przeniesienie tylko do $i$ daje $3h_i-l_i\le9S$.

W cyklu przypisanym do $i=f,g$ będą nam potrzebne straty na krawędzi
przy $i$. Można tam wykorzystać każdą krawędź ścieżki naprzemiennej
poza dwiema skrajnymi. Strata na takiej krawędzi przy $i$ wynosi co najmniej
$t_i-\eta_i l_i$, gdzie $\eta_i$ jest jednolitą granicą taką,
że $\xi_{iJ}\le\eta_i l_i$ dla każdego sąsiada $J$ przeciwnej barwy.

Na cyklu $B$ użyjemy **dwóch** krawędzi z każdego końca. Przy końcu $i$
weźmy kolejno $iJ,JJ'$ po usunięciu $fg$. Niech $b_J=1-p_{JJ'}$.
Mamy $b_J\ge\max(0,(1-H)l_J-h_J)$, więc

$$
\xi_{iJ}-b_J\le l_i\min\left(\eta_i,\frac{4s_0^2}{1-H}\right).
$$

Istotnie, dla $h_J\le4s_0^2/(1-H)$ wystarcza $\xi_{iJ}\le l_i h_J$.
W przeciwnym razie $s>0$ i
$b_J\ge (1-H)h_J^2/(4s_0^2)-h_J\ge h_J-4s_0^2/(1-H)$.
Wszystkie cztery krawędzie są różne. Przy
$\eta_i^0=\min(\eta_i,4s_0^2/(1-H))$ otrzymujemy

$$
e_B\le\sum_{i=f,g}(h_i+\eta_i^0 l_i)-R_{fg}. \tag{2}
$$

## 3. Wspólne rozliczenie mas

Dla każdego $C\ne B$ oznaczmy przez $cd$ jego jednobarwną krawędź,
a przez $P$ bliższy koniec średnicy dla $c,d$. Na ścieżce po usunięciu
$cd$ przy końcu $i=c,d$ piszemy $J_i$ dla jego sąsiada oraz
$\xi_i=\xi_{iJ_i}$. Wtedy

$$
e_C\le h_c+h_d-R_{cd}+\xi_c+\xi_d-\mathcal B , \tag{3}
$$

gdzie $\mathcal B$ jest sumą wybranych strat poza dwiema skrajnymi
krawędziami tej ścieżki.

Nazwy $P,Q$ są lokalne dla tego testu. Nie zmieniamy barw ani rozstrzygnięć
remisów. Zaczynamy od mas $L+1,L$ na $P,Q$. Energia $\sum_{i<j}a_i a_j p_{ij}$
może wzrosnąć o najwyżej $LM$. Przenosimy po 1 z $P$ do $c,d$ oraz
po $r$ z odpowiednich bliższych końców do **obu** punktów $f,g$.
Masy przy powtórzonych punktach dodajemy. Przyrost energii obliczamy
jak w [016, §3](../016-dziewiec/README.md). Dolna granica to

$$
L(h_c+h_d)-(L-D_*)R_{cd}-r^2R_{fg}
+\sum_{i=f,g}[Lr h_i-r(1+r)l_i-r h_i], \tag{4}
$$

gdzie $D_*=L-1-2r$ dla $f,g$ po stronie $P$ oraz $D_*=L-1$
dla $f,g$ po stronie $Q$. W drugim przypadku w (4) użyto
$K_{ci},K_{di}\le h_i$ dla $i=f,g$. Będziemy czasem zachowywać
dokładniejsze wartości.

Przydzielmy w każdym $C$ po jednej krawędzi z (3) punktom $F_C$.
W razie potrzeby przydzielamy również krawędź następnemu punktowi
$J=J_c$ lub $J=J_d$, jeśli $J\notin F_C$. Jak w 016, po odrzuceniu
dwóch krawędzi skrajnych na ścieżce zostaje pięć wierzchołków.
Kierujemy ścieżkę do jednego z nich poza zbiorem przydziałów.
Krawędzie wychodzące są różne. Dla $J$ jako końca tej krótszej
ścieżki dostajemy właśnie krawędź do następnego punktu.

W całej sumie koszt $R_{fg}$ w (4) może być zwiększony na każdym cyklu
o $r b_0 R_{fg}$, gdzie $b_0=3/2$. Istotnie,
$(t-1)r(r+b_0)=2(r+b_0)\le L$, więc całość pokrywa (2).
Po zsumowaniu (4), użyciu przypisanych strat z (3) oraz odjęciu
$L$ razy odpowiedniego składnika (2) zostaje dla każdego $i=f,g$ zapas

$$
V_i=[L(1-\eta_i-\eta_i^0)-2(1+r)]l_i-2h_i . \tag{5}
$$

Tutaj $(t-1)r=2$, a $i$ jest przypisany tylko raz. W §6 sprawdzamy
$V_i\ge0$. Zapas ten możemy wykorzystać w cyklu, do którego przypisano
$i$. Dokładniej, jeśli $U_i=Lr h_i-r(1+r)l_i-r h_i$, to

$$
V_i=(t-1)U_i+L[(1-\eta_i)l_i-h_i]-L(h_i+\eta_i^0l_i).
$$

Pierwszy wyraz pochodzi ze wszystkich testów (4), drugi z jedynego
przydziału, a trzeci z (2). W (9) wykorzystujemy $V_J$ tylko w ramach
tego przydziału. Pozostaje na każdym $C\ne B$ opłacić

$$
L(\xi_c+\xi_d)-D_*R_{cd}. \tag{6}
$$

## 4. Dodatkowa przenosina

Dla wybranej dodatniej poprawki $\xi=\xi_c$ piszemy $J=J_c$.
W przypadku $\xi_d$ zamieniamy nazwy $c,d$. Wykażemy, że można
uzyskać co najmniej $A h_J+B_*\xi$ przy stałych z §6.
Wybieramy tylko jedno wystąpienie na cykl.

Przeniesienie masy $b$ z $Q$ do $J$ daje przed kosztami z $f,g$
co najmniej

$$
b(L-1-b)h_J+b\xi-b^2t_J ,
$$

bo $K_{cJ}=-\xi-t_J$ i $K_{dJ}\le h_J$.
Jeżeli $J\notin F_C$, dostępna jest jeszcze strata
$b_J\ge\max(0,(1-H)t_J-Hh_J)$ z (3). Stąd

$$
Lb_J-a t_J\ge-\frac H{1-H}a h_J\quad(0\le a\le L(1-H)). \tag{7}
$$

### Oba punkty po stronie P

Bierzemy $b=2$. Koszt z $f,g$ to najwyżej $2rbh_J$.
Mamy $J\notin F_C$, więc (7) dla $a=4$ daje co najmniej

$$
2\left(L-1-2r-\frac2{1-H}\right)h_J+2\xi.
$$

### Oba punkty po stronie Q, J bez przydziału

Bierzemy $b=b_0$. Dla $i=f,g$ z trójkąta
$p_{iJ}\ge p_{cJ}-p_{ci}$ mamy

$$
K_{ci}+R_{iJ}\le l_J+h_i-\xi .
$$

Dla jednej jednostki z $b_0$ łączymy więc koszt z $i$ z kosztem
$rK_{ci}$ uwzględnionym w (4). Ponad $r h_i$ wystarcza
$r(l_J-\xi)$. Dla pozostałych $b_0-1$ jednostek stosujemy
$R_{fJ}+R_{gJ}\le2l_J+R_{fg}$. Łączny dodatkowy koszt to najwyżej
$2rb_0 l_J-2r\xi+r(b_0-1)R_{fg}$. Ostatni wyraz mieści się
w budżecie z §3. W (7) bierzemy $a=b_0(2r+b_0)$. Otrzymujemy
co najmniej

$$
b_0\left(L-1-\frac{2r+b_0}{1-H}\right)h_J+(b_0+2r)\xi . \tag{8}
$$

### Oba punkty po stronie Q, J z przydziałem

Nie ma dodatkowej krawędzi przy $J$. Wybieramy $0\le b\le b_0$.
W (4) odzyskujemy $r(l_J+\xi)$ z dokładnego $K_{cJ}$ zamiast $h_J$.
Koszt z $f,g$ to najwyżej $2rb l_J+rb R_{fg}$, także przy
powtórzeniu punktu, gdyż $R_{JJ}=2l_J$. Po uwzględnieniu (5)
oraz budżetu na $R_{fg}$ mamy co najmniej

$$
V_J+r l_J+b(L-1)h_J-b(2r+b)l_J+(r+b)\xi . \tag{9}
$$

W §6 sprawdzamy, że przy pewnym wyborze $b$ wyrażenie (9) jest
co najmniej $A h_J+B_*\xi$, z tymi samymi $A,B_*$ co w (8)
po osłabieniu do stałych wspólnych dla danego zakresu $r$.
Wszystkie przenosiny są możliwe, bo na każdym końcu było dość masy
nawet przy $r=2$ i $L=5+3r$.

## 5. Wybór poprawki

Gdy obie poprawki są zerowe, (6) jest niedodatnie. W przeciwnym razie
wybieramy spośród dodatnich poprawek tę, która maksymalizuje
$W=A h_{J_i}+B_*\xi_i$. Dla obu $i=c,d$ mamy

$$
\xi_i\le\frac{l_i W}{A+B_*l_i},\qquad W\le H(A+B_*u),
$$

gdyż $\xi_i\le l_i h_{J_i}$. Wystarczy zatem

$$
L\left(\frac{l_c}{A+B_*l_c}+\frac{l_d}{A+B_*l_d}\right)
-\frac{D_*R_{cd}}{H(A+B_*u)}\le1 . \tag{10}
$$

Wtedy (6) nie przekracza $W$. Po zsumowaniu otrzymujemy
$\sum_{C\ne B}(M-e_C)\ge e_B$, wbrew (1).

## 6. Sprawdzenie liczbowe na ułamkach

Uruchom `python -B paper/v4.0/data/017-siedem-krotka/check_short.py`.
Program sprawdza poniższe nierówności na całych przedziałach.
Nie stosuje przybliżeń zmiennoprzecinkowych.

### Zakresy parametrów

Dla $t=2,3,4,5$ przyjmujemy $r_0=r_1=r$. Dla $t\ge6$ pokrywamy
$0\le r\le.4$ ośmioma przedziałami $[r_0,r_1]$ długości $.05$.
Niech $L_j=5+3r_j$. Z (1) przyjmujemy

$$
s_0^2=1/24-3/[4L_1(L_1+1)],\quad
S=s_0^2/(1-s_0^2),\quad H=\hat s/(1-\hat s),
$$

gdzie $\hat s$ jest górnym zaokrągleniem $s_0$ do wielokrotności
$10^{-5}$. Sprawdzamy $H<1/4$, $2(r_1+b_0)\le L_0$ oraz
$\max(4,b_0(b_0+2r_1))\le L_0(1-H)$. W §4 bierzemy

| Strona $f,g$ | $A$ | $B_*$ | Dolna granica $D_*$ |
|---|---|---|---|
| $P$ | $2(4+r_0-2/(1-H))$ | 2 | $4+r_0$ |
| $Q$ | $b_0(L_0-1-(b_0+2r_0)/(1-H))$ | $b_0+2r_0$ | $L_0-1$ |

Przy ustalonym $H$ współczynniki z §4 rosną z $r$ lub są stałe,
bo $3-2/(1-H)>0$. Program sprawdza $A,B_*>0$.

### Weryfikacja (10)

Podstawiamy $L_1$ oraz dolną granicę $D_*$. Dla $y=m_c,z=m_d$
przyjmujemy $y'=\min(y,H/2)$ i $z'=\min(z,H/2)$.
Wystarczy podstawić $l_c\le y+y'$, $l_d\le z+z'$ oraz
$R_{cd}\ge2(yz-y'z')$. W obu zmiennych dzielimy $[0,1/2]$
w wielokrotnościach $1/16$ i dodatkowo w $H/2$.
Wklęsłą funkcję $l/(A+B_*l)$ ograniczamy z góry styczną w wartości
$l=y+y'$ odpowiadającej środkowi przedziału, analogicznie dla $z$.
Po tej zamianie lewa strona jest afiniczna w każdej zmiennej osobno,
więc wystarczy sprawdzić cztery narożniki każdego prostokąta.

### Weryfikacja (5) i (9)

Dla $l_i=0$ obie nierówności są natychmiastowe.
Dla $l_i>0$ dzielimy przez $l_i$ i piszemy $z=h_i/l_i$.
Przedział $[0,1]$ pokrywamy 500 przedziałami $[z_0,z_1]$ długości $.002$.
W §2 wystarczy wybrać

$$
\eta=\min(H,1-z_0,\max(4s_0^2,E)),\qquad
\eta^0=\min(\eta,4s_0^2/(1-H)).
$$

Tutaj $E$ jest maksimum $(9S+(1-3z_0)l)/(2+l)$ na
$[1/3,\min(1/(2-z_1),H/z_0)]$. Dla $z_0=0$ zamiast $H/z_0$
wstawiamy $u$. Są to górne granice $l_i$ z $m_i\le1/2$ i $h_i\le H$.
Wystarczy sprawdzić oba końce, bo pochodna ma stały znak.
Pusty przedział pomijamy.

Program sprawdza

$$
V_i/l_i\ge V=L_0(1-\eta-\eta^0)-2(1+r_1)-2z_1\ge0 .
$$

Dla strony $Q$ w każdej parze zakresów $r,z$ wystarcza jedna z mas
$b\in\{0,.1,\ldots,1.5\}$, dla której zachodzi

$$
V+r_0+b(L_0-1)z-b(2r_1+b)-Az
-[B_*-r_0-b]_+ u z\ge0.
$$

To dolna granica na różnicę między (9) i wymaganą kwotą
$A h_J+B_*\xi$ po podzieleniu przez $l_J$, bo $\xi\le u h_J$.
Dla tego samego $b$ sprawdzamy oba końce przedziału $z$.
