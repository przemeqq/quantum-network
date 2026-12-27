# 014 · Nieparzysta obręcz dla długości od 7

Rozważamy $t\ge2$ rozłącznych krawędziowo cykli tej samej nieparzystej
długości $n\ge7$. Kładziemy $x=n-2$ i

$$
T=t(n-1)+\frac{(t-1)^2}{4(tx+1)}.
$$

**Twierdzenie.** Jeżeli dla dopuszczalnej pseudometryki suma obwodów przekracza
$T$, to po przypisaniu każdemu wierzchołkowi bliższego końca ustalonej
średnicy zachodzą dwa warunki.

1. Każdy cykl rozkładu ma dokładnie jedną krawędź jednobarwną.
2. Graf złożony z tych krawędzi jest dwudzielny.

Przez **obręcz** rozumiemy nieparzysty cykl w tym drugim grafie.
Jej krawędzie pochodzą z różnych cykli rozkładu. Wszystkie wierzchołki
obręczy mają tę samą barwę.

Wybór pozycji S na każdym cyklu można ograniczyć do końców krawędzi
jednobarwnej. Zabrońmy S w punktach, które na którymś cyklu są poza tymi
końcami. Jeśli w każdej składowej grafu dwudzielnego punkty z zakazem S
leżą po jednej stronie, wybór drugiej strony jako S daje wspólne
kolorowanie. Po wykluczeniu obręczy pozostaje więc do zbadania przypadek
nieparzystej ścieżki między punktami z zakazem S.

## 1. Warunki początkowe

Przyjmijmy, że suma obwodów przekracza $T$. Niech $D=d(P,Q)$ będzie
średnicą, $p_{ij}=d(i,j)/D$, $s=\sqrt{1-D}$, $L=(tx+1)/(t-1)$.
Przy obwodzie $Y_C$ piszemy

$$
e_C=Y_C/D-(n-1),\qquad M=\frac{(L+1)s^2+1/(4L)}D .
$$

Jak w [012, §1](../012-krotsze/README.md), z [nierówności (1) w 004](../004-rownosc/README.md)
dla parametru $y=L$ i z definicji $T$ wynika

$$
0<e_C\le M,\qquad \sum_C(M-e_C)<M. \tag{1}
$$

Dla każdego $y\ge(x+1)/2$ prawa strona (2) ogranicza każdy $Y_C$
z osobna przez (1) z 004. Po uśrednieniu dostajemy

$$
n-1+\frac{x+1}{4L(L+1)}=\frac{T}{t}
<\frac1t\sum_C Y_C\le n-1+\frac1{4y}-(x-y)s^2. \tag{2}
$$

Podstawienie $y=(x+1)/2$ oraz $L\le2x+1$ daje

$$
s^2<\frac{7x+3}{4(2x+1)(x^2-1)}<1/x^2.
$$

Remisy przy wyborze bliższego końca rozstrzygamy zawsze tak samo.
Każdy test mas zapisujemy na wystąpieniach punktów. Jeżeli różne
wystąpienia wskazują ten sam punkt, ich odległość wynosi zero,
a ich masy się sumują.
Dla każdego punktu $i$ niech $l_i,w_i$ będą mniejszą i większą
odległością od $P,Q$ w skali $p$. Niech

$$
h_i=l_i+w_i-1,\qquad m_i=l_i-h_i/2,\qquad t_i=l_i-h_i=1-w_i .
$$

Z trójkąta i [testu trzech punktów w 005, (6)](../005-nieparzyste/README.md)
mamy $0\le h_i\le\min(l_i,2s\sqrt{l_i},s/(1-s))$ oraz
$0\le m_i\le1/2$. Dla punktów tej samej barwy Ptolemeusz daje

$$
p_{ij}\le l_iw_j+w_i l_j
=\frac{(1+h_i)(1+h_j)-(1-2m_i)(1-2m_j)}2,\qquad
R_{ij}=l_i+l_j-p_{ij}\ge 2m_i m_j-h_i h_j/2\ge0. \tag{3}
$$

### Jedna krawędź jednobarwna

Załóżmy, że pewna krawędź jednobarwna ma $p_{ij}\ge2/3$.
Dla mas $3/2,3/2,1/2,1/2$ na $P,Q,i,j$ test mas daje

$$
\bar h=\frac{h_i+h_j}2\le
\frac{4s^2/D+(1-p_{ij})/4}{3/2},\qquad p_{ij}\le(1+\bar h)^2/2.
$$

Druga nierówność wynika z (3). Gdy $s^2\le1/32$, mamy $\bar h<.142$,
co wyklucza $p_{ij}\ge2/3$. Gdy $s^2>1/32$, koniecznie $x=5$ i $t=2$.
Istotnie, dla $x\ge7$ wystarcza $s^2<1/x^2$, a dla $x=5,t\ge3$
w (2) mamy $L\le8$ i możemy wziąć $y=3$. Dla $x=5,t=2$
otrzymujemy $s^2<38/1056$, więc $\bar h<.156$ i $p_{ij}<.669$.
Trzy jednobarwne krawędzie dałyby wówczas $e_C<.007$ i
$Y_C\le6D+.007$. Drugi cykl daje najwyżej $6.05$ z (2) dla $y=5$
zastosowanego do jego obwodu. Suma byłaby mniejsza niż 12.

W obu przypadkach trzy krawędzie jednobarwne są wykluczone. Liczba takich
krawędzi jest nieparzysta, więc wynosi jeden.

## 2. Obręcz i jej sąsiedzi

Przypuśćmy, że mamy obręcz o $2k+1$ wierzchołkach. Nazwijmy $P$ jej
bliższy koniec średnicy. Dla każdej krawędzi $ij$ obręczy weźmy odpowiadający
jej cykl rozkładu $C$. Po usunięciu $ij$ zostaje naprzemienna ścieżka.
Niech $J$ będzie sąsiadem $i$ na tej ścieżce i niech $J'$ będzie kolejnym
punktem po $J$. Tak samo postępujemy od końca $j$. Użyte cztery krawędzie
ścieżki są różne. Przy każdym końcu $i$ zapisujemy

$$
\xi=[p_{iJ}-w_i]_+,\qquad b_J=1-p_{JJ'}\ge0.
$$

Indeksujemy te wielkości wystąpieniami. Ten sam punkt może wystąpić kilka
razy. Ptolemeusz dla różnych barw daje

$$
p_{iJ}-w_i\le l_i h_J-(1-2m_i)t_J\le l_i h_J . \tag{4}
$$

Po odjęciu strat na czterech krawędziach ścieżki mamy

$$
e_C\le h_i+h_j-R_{ij}+\sum_{\text{oba końce}}(\xi-b_J).
$$

Wystarczy zatem udowodnić

$$
2\mathcal H-R+\sum_J(\xi-b_J)\le2kM,\qquad
\mathcal H=\sum_i h_i,\quad R=\sum_{ij\ \text{na obręczy}}R_{ij}. \tag{5}
$$

Tutaj $i$ przebiega wierzchołki obręczy. Wtedy $2k+1$ cykli rozkładu
straci łącznie co najmniej $M$, wbrew (1).

## 3. Test mas na obręczy

Niech $S$ będzie sumą odległości po wszystkich parach wierzchołków obręczy,
a $U=\sum_i l_i$. Z samych trójkątów wynika

$$
2S\ge(k+1)(2U-R).
$$

Istotnie, w wierszu odległości z $i$ bierzemy obie krawędzie przy $i$.
Pozostałe $2k-2$ wierzchołki łączymy w pary wzdłuż obręczy.
Odległość każdej pary jest najwyżej sumą odległości do $i$.
Po zsumowaniu każda krawędź występuje $k+1$ razy przez symetrię obrotową.

Nadajmy masę 1 każdemu wierzchołkowi obręczy, a na $P,Q$ połóżmy
odpowiednio $k(L-1)-1,kL$. Łączna masa wynosi $k(2L+1)$.
Energia $\sum_{u<v}a_u a_v p_{uv}$ wynosi

$$
k^2L(L+1)+kL\mathcal H-(k+1)U+S.
$$

Jeśli dodatkowo przeniesiemy część masy z $Q$ i oznaczymy zmianę energii
przez $G$, test mas i granica na $S$ dają

$$
2\mathcal H-R+\frac{2G}{kL}
\le2kM-\left(1-\frac{k+1}{kL}\right)R. \tag{6}
$$

Chcemy pokryć poprawki z (5) zmianą energii i ostatnim składnikiem (6).

## 4. Podział poprawki i przenosiny

Niech $L_0\le L$ i $H\ge s/(1-s)$ będą stałymi z §6.
Piszemy $u=(1+H)/2$, $\lambda=1-2/L_0$ oraz

$$
C_{ij}=[l_i+l_j-\lambda R_{ij}/H]_+ .
$$

Dla wystąpienia $J$ przy końcu $i$ niech $p=l_i C_{ij}/(l_i+l_j)$.
Przy zerowym mianowniku przyjmujemy $p=0$. Litera $p$ bez indeksów
oznacza tu współczynnik z przedziału $[0,u]$. Na obu końcach razem

$$
\sum_{\text{oba końce}} \big(\xi-\min(\xi,p h_J)\big)
\le H(l_i+l_j-C_{ij})\le\lambda R_{ij}. \tag{7}
$$

To wynika z (4). Zatem w (5) wystarczy opłacić $\min(\xi,p h_J)$.
Pomijamy wystąpienia z $\xi=0$ lub $p=0$, a także ich nieujemne straty.
Na każde pozostałe wystąpienie przenosimy z $Q$ do $J$ masę $r=\tau p$,
gdzie $\tau=79/50$. Niech $a$ będzie sumą przenosin, a $a_i$ sumą
przenosin dla obu wystąpień przy $i$. W §6 sprawdzamy $a\le kL$ oraz
$a_i\le2\tau u\le2$.

Dla wierzchołka obręczy $i$ i punktu drugiej barwy $J$ piszemy
$K_{iJ}=w_i+w_J-1-p_{iJ}$. Trójkąt daje $K_{iJ}\le h_J$.
Gdy $J$ wybrano właśnie przy $i$, mamy dokładnie
$K_{iJ}=-\xi-t_J$. Dla dowolnego innego wystąpienia $Z$ z trójkąta
$p_{JZ}\ge p_{iJ}-p_{iZ}$ otrzymujemy

$$
R_{JZ}=l_J+l_Z-p_{JZ}\le l_J+h_Z-\xi-K_{iZ}. \tag{8}
$$

Ta sama nierówność zachodzi także dla $Z=J$, z $R_{JJ}=2l_J$.

Rozwijamy zmianę energii. W części liniowej wkład z $P,Q$ wynosi
$kL h_J+(k+1)t_J$, a każdy z $2k+1$ punktów obręczy daje $-t_J-K_{iJ}$.
W sumie podwójnej wliczamy przekątną.

$$
G=\sum_J r_J\left[kL h_J-k t_J-\sum_i K_{iJ}\right]
-\frac12\sum_{J,Z}r_Jr_Z R_{JZ}.
$$

Po wstawieniu (8) współczynnik przy $-K_{iJ}$ w nawiasie zmienia się
z 1 na $1-a_i/2\ge0$. Przy ustalonym $J$ korzystamy z dokładnej wartości
dla jego końca $i$, dla pozostałych z $K\le h_J$. Pozostaje

$$
G\ge\sum_J r_J\left[
\left(k(L-2)-\frac{a+a_i}2\right) h_J+
\left(1+\frac{a-a_i}2\right)\xi-
\left(k-1+\frac{a+a_i}2\right)t_J
\right]. \tag{9}
$$

## 5. Strata na kolejnej krawędzi

Dobierzemy $\rho,\theta\ge0$ tak, by $b_J\ge\rho(t_J-\theta h_J)$.
Z (4) zastosowanej do $J,J'$ mamy $b_J\ge t_J-Hl_J$.
Dla $L_0\ge5.6$ bierzemy $\rho=1-H$, $\theta=H/(1-H)$.

Dla $L_0<5.6$ użyjemy

$$
\eta=\frac92\left(\frac H{1+H}\right)^2,\quad
\theta=\frac{\eta}{1-\eta},\qquad
\rho=\min\left(1-\eta,1-\frac{H}{1-5H/2}\right).
$$

Jeżeli $l_J\le.4$, to $1-2m_J\ge l_J/2$, więc z (4) i
$h_{J'}\le2s\sqrt{l_{J'}}$ wynika

$$
p_{JJ'}-w_J\le l_J(3h_{J'}-l_{J'})/2\le(9/2)s^2l_J\le\eta l_J.
$$

Stąd $b_J\ge\max(0,(1-\eta)t_J-\eta h_J)$. Dla $l_J>.4$
mamy $t_J\ge(1-5H/2)l_J$ i wystarcza $b_J\ge t_J-Hl_J$.

Oznaczmy

$$
d=k-1+(a+a_i)/2,\quad
A=k(L-2)-(a+a_i)/2-\theta d,\quad B=1+(a-a_i)/2.
$$

Wystarczą trzy nierówności

$$
2\tau u d\le kL\rho,\qquad A\ge0,\qquad
\tau(A+pB)\ge kL/2. \tag{10}
$$

Istotnie, pierwsza i $b_J\ge0$ pozwalają zastąpić w (9) wyraz
$-d t_J$ przez $-d\theta h_J$ po dodaniu do $2G/(kL)$ straty $b_J$.
Pozostałe dają

$$
\frac{2\tau p}{kL}(A h_J+B\xi)\ge\min(\xi,p h_J),
$$

bo $A,B\ge0$. Po zsumowaniu, z (6), (7) oraz
$\lambda\le1-(k+1)/(kL)$ otrzymujemy (5).

## 6. Skończone sprawdzenie stałych

Podzielmy $5\le L<6.2$ na 120 przedziałów długości $.01$.
Ich lewy i prawy koniec oznaczamy przez $L_0,L_1$. Tutaj $x=5$.
Z (2) dla $y=3$ wynika $s<1/6$, więc można wziąć $y=1/(2s)$
(gdy $s=0$, poniższa granica zachodzi wprost). Otrzymujemy

$$
s\le \frac{1+\sqrt{1-30/(L_1(L_1+1))}}{10}.
$$

Do $H$ podstawiamy wynikającą stąd granicę na $s/(1-s)$ zaokrągloną
w górę do $.0001$. Dwa ostatnie przedziały to $[6.2,7)$ z $H=.21$
oraz $[7,\infty)$ z $H=1/4$. W pierwszym wystarczy (2) przy $x=5$,
$y=3$, $L\le7$. W drugim wystarcza $s<1/x$.

### Suma mas

Dla $m_i,m_j$ wstawmy do $C_{ij}$ granicę na $R_{ij}$ z (3)
oraz $h_i/2\le\min(m_i,H/2)$ i analogicznie dla $j$. Powstaje funkcja

$$
F(y,z)=\left[y+z+y'+z'-\frac{2\lambda}H(yz-y'z')\right]_+,
\qquad y'=\min(y,H/2),\quad z'=\min(z,H/2).
$$

Jest wypukła w każdej zmiennej osobno na $[0,H/2]$ oraz $[H/2,1/2]$.
Maksimum sumy po obręczy można więc ograniczyć, ustawiając po kolei
każde $m_i$ w jednym z punktów $0,H/2,1/2$. Nadajmy im etykiety 0, 1, 2.
Niech $P_*$ będzie największą z dziewięciu wartości $F$ na tych punktach,
a $T_*$ największą sumą trzech wartości na trójkącie z dowolnymi etykietami.

Zachodzi

$$
a\le \tau\sum C_{ij}\le \tau[(2k-2)P_*+T_*]. \tag{11}
$$

Gdy pewna krawędź ma obie etykiety 2, wystarcza
$T_*\ge2P_*+F(1/2,1/2)$, co sprawdza program. W przeciwnym razie
nieparzysta liczba krawędzi ma oba końce z etykietami w $\{0,1\}$.
Każda daje najwyżej $2H$. Dla co najmniej trzech korzystamy z $T_*\ge6H$.
Przy jednej takiej krawędzi razem z dwiema sąsiednimi ma ona sumę
jak na trójkącie, bo oba zewnętrzne końce mają etykietę 2.

### Końce przedziałów

W (10) wystarczy przyjąć $L=L_0$, górną granicę $a$ z (11) oraz
$a_i=\tau(p+u)$. Istotnie, obie masy pogarszają ograniczenia, gdyż
$p\le u<1$. Zwiększanie $L$ przy stałych $H,\lambda,\theta,\rho$
poprawia wszystkie trzy nierówności. Dla ustalonego $k$ sprawdzamy
$p=0,u$. Trzecia różnica stron jest wklęsła w $p$, pozostałe są liniowe.
Po podzieleniu przez $k$ wszystko jest afiniczne w $1/k$, wystarczą
więc 0 i 1. Tak samo sprawdzamy $a\le kL$.

Uruchom `python -B paper/v4.0/data/014-obrecz/check_rim.py`.
Program używa ułamków zwykłych. Sprawdza 122 przedziały, łącznie 488
zestawów końców, oraz granice użyte w (11).
