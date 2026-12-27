# 026 · Ostra poprawka od 27 pięciokątów

Niech graf prosty będzie sumą $t$ rozłącznych krawędziowo pięciokątów.
Rozkład jest zgodny, jeśli wspólne kolorowanie A, B, S daje na każdym
cyklu jeden S i naprzemienną ścieżkę A, B po jego usunięciu.

**Twierdzenie.** Dla $t\ge27$ zachodzi
$$
\boxed{\displaystyle
\max_{\text{rozkłady niezgodne}}\kappa_{\rm P}(G)
=T=4t+\frac{(t-1)^2}{4(3t+1)}.}
$$
To samo zachodzi dla grafów spójnych. Osiągalność daje
[005](../005-nieparzyste/pieciokaty.md), a przypadek $t\ge48$
obejmuje [023](../023-koszty/README.md). Pozostaje $27\le t\le47$.
Stosujemy [024](../024-polowa/README.md) także do punktu najlepszego
cyklu i zmieniamy parametr testu mas w zależności od średnicy.
[Skrypt](sprawdz.py) wykonuje wszystkie końcowe porównania na ułamkach.

## 1. Koszt dwóch sąsiednich krawędzi

Załóżmy, że dla pewnej dopuszczalnej pseudometryki suma obwodów przekracza
$T$. Przyjmujemy [oznaczenia z 023, §1](../023-koszty/README.md).
Końce średnicy $D>0$ oznaczamy $P,Q$, a $p_{ij}=d(i,j)/D$.
Barwę określa bliższy koniec średnicy, przy remisie zawsze $P$.
Piszemy $\ell_i,w_i$ na mniejszą i większą odległość do $P,Q$
w skali $p$. Niech
$$
h_i=\ell_i+w_i-1,\qquad t_i=\ell_i-h_i=1-w_i,\qquad m_i=\ell_i-h_i/2.
$$
Dla cyklu $C$ o obwodzie $Y_C$ piszemy
$$
\begin{gathered}
s=\sqrt{1-D},\quad L=3+4/(t-1),\quad u=(L-2)/2,\quad
M=((L+1)s^2+1/(4L))/D,\\
e_C=Y_C/D-4,\quad d_C=M-e_C,\quad
\delta=\min_C d_C,\quad g_C=\sum_{i\in C}h_i-e_C.
\end{gathered}
$$
Mamy $L_0=3.086\le L\le L_1=3+4/26$. Jak w 023, z (1) i z
$s-3s^2>1/[L(L+1)]$ wynika
$$
0\le(L-2)g_C\le Ld_C,\qquad \sum_C d_C<M,\qquad 0\le\delta<M/t,
\qquad 0.117<s<0.215.
$$
Podstawiamy końce przedziałów dla $s,L$. Przy $s=0.215$ funkcja
$M$ rośnie w $L$. Z testu trzech punktów i z 024 mamy
$$
\begin{gathered}
0.135<M<0.285,\qquad
0\le h_i\le\min(\ell_i,M,s/(1-s))\le H=0.274,\qquad
\ell_i\le U=0.637,\\
h_i\le\frac{1+r}{L}\ell_i+\frac{\delta}{r}\quad(0<r\le u),
\qquad h_i\le\ell_i/2+\delta/u. \tag{1}
\end{gathered}
$$

Z [019](../019-piec/README.md) każdy cykl ma jedną krawędź jednobarwną
$cd$. Na cyklu $c,j,y,k,d,c$ kładziemy
$$
\begin{gathered}
X=\ell_c,\quad Y=\ell_d,\qquad R=R_{cd}=X+Y-p_{cd},\\
z_j=p_{cj}-w_c,\quad z_k=p_{dk}-w_d,\qquad b_i=1-p_{iy}\quad(i=j,k),\\
Z=z_j+z_k-b_j-b_k,\qquad e_C=h_c+h_d-R+Z .
\end{gathered}
$$
Obowiązują [nierówności (3) z 023](../023-koszty/README.md).
W szczególności $z_j\le\min(Xh_j,t_c)$ i $z_k\le\min(Yh_k,t_d)$
oraz $R\ge Yt_c+Xt_d$. Pokażemy dla $i=j,k$ oraz $q=5.6$, że
$$
a h_i-b_i\le aq\delta\qquad (0\le a\le U). \tag{2}
$$
Wystarczy $a=U$, bo $b_i\ge0$. Z Ptolemeusza
$$
b_i\ge t_i-\ell_i h_y+(1-2m_i)t_y\ge(1-H)\ell_i-h_i.
$$

* Jeśli $\ell_i\le1/3$, to $1-2m_i\ge\ell_i$. Z (1) dostajemy
  $b_i\ge t_i-2\delta/(3u)\ge h_i-8\delta/(3u)\ge h_i-q\delta$.
* Jeśli $1/3<\ell_i\le0.4$ i $h_i\le0.14$, to
  $(1+U)h_i\le(1-H)/3$. Jeśli $h_i>0.14$, to
  $1-2m_i\ge0.85\ell_i$. Stosujemy (1) dla $y$ z $r=0.41$.
  Stąd $h_y-0.85t_y\le1.85\delta/0.41$ oraz
  $b_i\ge h_i-(2/u+0.4\cdot1.85/0.41)\delta\ge h_i-q\delta$.
* Jeśli $\ell_i>0.4$, to z (1) dla $r=0.28$ mamy
  $U h_i-b_i\le a_0\ell_i+(1+U)\delta/0.28$,
  gdzie $a_0=1.28(1+U)/L-(1-H)<0$.
  Dla każdej z 21 wartości $t$ zachodzi
  $0.4a_0t/0.285+(1+U)/0.28\le qU$. Wystarczy użyć
  $\delta<0.285/t$.

Jak w 023, z $R\ge Y z_j+X z_k$ dla $0\le\alpha\le1$ wynika
$$
Z_+-\alpha R\le q(X+Y-2\alpha XY)\delta,\qquad Z_+=\max(Z,0).
\tag{3}
$$
Wystarczy zastosować (2) z $a=(1-\alpha Y)X,(1-\alpha X)Y$.
W szczególności $Z_+-R\le qU\delta$ przez sprawdzenie rogów kwadratu.

## 2. Lepsze położenie punktu najlepszego cyklu

Wybieramy cykl $C_*=(a,j,y,k,b)$ o stracie $\delta$, gdzie
$m_a\ge m_b$. Niech $R_*=R_{ab}$, $g_*=g_{C_*}$ oraz $f_0=\sqrt{L\delta}<0.183$.
Z [023, §2](../023-koszty/README.md), do kroku ze zmianą mas na $P,Q$, mamy
$$
\begin{aligned}
g_*&\ge R_*+(1-H)\ell_y+(1-U)(h_j+h_k),\\
g_*&\ge R_*+(1-U)(\ell_j+\ell_k)+h_y/2,\\
m_a+m_b&\ge1/2-\sqrt{f_0^2-(L-2)g_*}-m_y.
\end{aligned}
$$
Powyższe dowody działają też po zmniejszeniu $H$ do dowolnej wspólnej
granicy na $h_i$ i przyjęciu $U=(1+H)/2$.
Ponieważ $(L-2)(1-H)>2f_0$, możemy pochłonąć $m_y$ przez różnicę
pierwiastków i otrzymać
$$
f_0^2\ge [1/2-m_a-m_b]_+^2+(L-2)R_* . \tag{4}
$$
Pokażemy, że $m_a\ge1/2-f_0$.

Najpierw wykluczamy $m_a\le0.26$. Piszemy $x=m_a$, $y=m_b$.
Mamy $R_*\ge2xy-(M+2\delta)^2/8$ jak w 023. Przy $0\le y\le x\le0.26$
minimum $[1/2-x-y]_+^2+2xy$ jest co najmniej $0.24^2$.
Istotnie, dla ustalonego $x$ minimum przypada w $y=x$ do $x=1/6$,
następnie w $y=1/2-2x$ do $x=1/4$, a dalej w $y=0$.
Wartości w tych trzech zakresach wynoszą kolejno
$(1/2-2x)^2+2x^2$, $x-3x^2$ i $(1/2-x)^2$.
Tymczasem $f_0^2+(L-2)(M+2\delta)^2/8<0.24^2$.

Teraz dla $0.26\le x\le0.31$ podstawiamy w (4)
$(L-2)R_*\ge k y$ z $k=(L_0-2)(2x-H)$.
Minimum po $y\ge0$ to $k(1/2-x)-k^2/4$, bo $0<k\le2(1/2-x)$.
Jest to funkcja wklęsła w $x$, a na obu końcach przekracza
$L_1\cdot0.285/27$. Otrzymaliśmy $m_a>0.31$.
Teraz $(L-2)R_*\ge2 f_0 m_b$, więc (4) daje
$m_a\ge1/2-f_0$ przez kolejne użycie różnicy pierwiastków.

### Przeniesienie przy zmiennym parametrze

Dalsze stałe ustalamy osobno dla każdego $t$ oraz przedziału
$M\in[m,n]=[i/200,(i+1)/200]$, $i=27,\ldots,56$.
To łącznie 630 przedziałów. Kładziemy
$$
\begin{gathered}
h=\min(H,n),\qquad f=\left\lceil10^5\sqrt{Ln/t}\right\rceil/10^5,
\qquad \lambda=(1+h)/2+f,\\
z=\max\left(L,\frac{n+L+1}{4Ln-1}\right),\qquad
r=\min\left(\frac{3(z-2)(1-2f-h)}8,\frac{(z-2)(1-h)}4,0.42\right).
\end{gathered}
$$
Można zaokrąglić $f$ do kolejnej jednostki $10^{-5}$ również przy
całkowitej wartości pod sufitem. Wtedy $w_a\le\lambda$ oraz
$R_*\ge(1-2f-h)m_b$.

W teście z [004, (1)](../004-rownosc/README.md) używamy parametru $z$
na $C_*$. Zapas w skali $p$ jest co najwyżej
$$
z\delta+(z-L)(zs^2-1/(4L))/D-(z-2)g_*\le z\delta-(z-2)g_* .
$$
Jeśli $z>L$, to użyliśmy
$s^2=(M-1/(4L))/(M+L+1)\le(n-1/(4L))/(n+L+1)$.

Jak w [021b, §2](../021-duze-t/mniejszy-prog.md), z bliższego końca
$P_i$ przenosimy $r$ do dowolnego punktu $i$. Nadwyżka energii wynosi
co najmniej $r(zh_i+p_{ai}-p_{aP_i}-E)-r^2\ell_i$. W zależności od
barwy $a$ mamy
$$
E=2\ell_b+2\ell_y+h_j+h_k
\quad\text{albo}\quad E=2(\ell_j+\ell_k)+h_y+h_b .
$$
Z (1) dostajemy $2\ell_b\le8m_b/3+4\delta/(3u)$.
W drugim przypadku możemy zwiększyć $h_b$ do $2\ell_b$.
Z definicji $r$ i obu granic na $g_*$ z początku §2 przy $H=h$
wynika $rE\le(z-2)g_*+4r\delta/(3u)$.
W rezultacie
$$
p_{ai}\le p_{aP_i}+r\ell_i-zh_i+(z/r+4/(3u))\delta.
$$

Stosujemy [021b, §3](../021-duze-t/mniejszy-prog.md) dla dowolnej
pary tej samej barwy $c,d$. Mnożymy ostatnią nierówność dla $c,d$
przez $Y,X$, dodajemy i używamy Ptolemeusza
$p_{aP_c}p_{cd}\le Yp_{ac}+Xp_{ad}$. Po dodaniu
$rR\ge r(2XY-Xh_d-Yh_c)$ otrzymujemy
$$
\begin{aligned}
R&\ge K\big[X(h_d-N\delta)+Y(h_c-N\delta)\big],\\
K&=\frac{z-r}{\lambda+r}\ge3,\qquad
N=\frac{z/r+4/(3u)}{z-r}\le7.6. \tag{5}
\end{aligned}
$$
Przy ujemnej prawej stronie wystarcza $R\ge0$.

## 3. Późniejszy koniec

Na dowolnym cyklu oznaczamy końce tak, aby $h_c\ge h_d$.
Udowodnimy dla $C_1=10.2$ nierówność
$$
E_1=h_c+2h_d-R+Z_+-M\le C_1\delta. \tag{6}
$$
Jak w [023, §3](../023-koszty/README.md) mamy $h_c+h_d-R/L\le M$.
Kładziemy $a=2K/3$, $P_0=N+q/a$ oraz $S=C_1-q(2U-4U^2/3)>1/u$.

### Małe $h_d$

Zakładamy $h_d\le P_0\delta$. Przy $h_d\le S\delta$ wystarcza
$E_1\le h_d+Z_+-2R/3$ i (3) dla $\alpha=2/3$.
Pozostaje $S<P_0$ i $\delta>0$. Załóżmy wbrew (6), że
$E_1>C_1\delta$ i napiszmy $d'=h_d/\delta\in[S,P_0]$.
Wtedy z (3) mamy
$$
h_c>M+(C_1-qU-2d')\delta\ge P_0\delta,
$$
bo $3P_0+qU\le t+C_1$. Wstawiając (5) do
$E_1\le h_d+q(X+Y)\delta-2R/3$, mamy przy $X$ współczynnik
nieujemny, a przy $Y$ niedodatni. Używamy
$X\le U$ i $Y\ge2\delta(d'-1/u)$ z (1).
Ponieważ $C_1-qU-P_0-2d'\le0$, dostajemy
$$
\frac{E_1}{\delta}\le d'+U(q-a(d'-N))
-2am\left(1+\frac{C_1-qU-P_0-2d'}t\right)(d'-1/u).
$$
Prawa strona jest wypukła w $d'$ i na obu końcach przedziału nie przekracza
$C_1$. To przeczy założeniu.

### Duże $h_d$

Gdy $h_d\ge P_0\delta$, stosujemy parabolę z §3 w 023.
W każdym przedziale wystarcza jedna z następujących par
$$
(\theta,r_0)\in\{(0.4,0.30),(0.7,0.34),(0.7,0.42),(0.5,0.38)\}.
$$
Niech $A=(1+r_0)/L$, $B=1/r_0$. Wybieramy parę z $B\le P_0$.
Łącząc definicję $E_1$ z testem mas, dostajemy
$$
E_1\le\theta(h_c-M)+(1+\theta)h_d-(2+\theta)R/3+q(X+Y)\delta .
$$
Po użyciu (5) oba współczynniki przy $X,Y$ są niedodatnie z definicji
$P_0$. Wstawiamy dolne granice z (1) dla $r_0$.
Piszemy $x=h_c/M$, $y=h_d/M$, $v=\delta/M$. Tak jak w 023,
w składnikach o łącznie niedodatnim znaku zastępujemy czynnik $M$
przez jego dolną granicę $m$. Dostajemy
$$
\begin{aligned}
E_1/M\le{}&\theta(x-1)+(1+\theta)y
-\alpha\big((x-Bv)(y-Nv)+(y-Bv)(x-Nv)\big)\\
&+\beta v(x+y-2Bv),\\
\alpha={}&m(2+\theta)K/(3A),\qquad \beta=m q/A .
\end{aligned}
$$
Na $P_0 v\le y\le x\le1$ wystarczy sprawdzić $x=1$ oraz $x=y$.
Dla $x=1$ wyrażenie jest afiniczne w $y$, więc wystarczą $y=P_0v$
i $y=1$. Ten drugi punkt leży już na przekątnej $x=y$.
Na przekątnej maksymalizujemy parabolę w $y-Bv$.
Wystarczają zatem dwie nierówności
$$
\begin{aligned}
(1+\theta)P_0
-\alpha((1-Bv)(P_0-N)+(P_0-B)(1-Nv))
+\beta(1+(P_0-2B)v)&\le C_1,\\
(1+2\theta)Bv-\theta+
\frac{(1+2\theta+2(\alpha(N-B)+\beta)v)^2}{8\alpha}&\le C_1 v .
\end{aligned}
$$
Pierwsza pochodzi z wyłączenia czynnika $v$ przy $x=1,y=P_0v$.
Sprawdzamy obie dla $v=0,1/t$ z uwagi na wypukłość.
[Skrypt](sprawdz.py) w każdym z 630 przedziałów znajduje parę,
która spełnia obie nierówności na obu końcach.

## 4. Trzy wewnętrzne punkty

Kładziemy $\rho=R_{jk}=\ell_j+\ell_k-p_{jk}$.
Udowodnimy nierówności
$$
\begin{aligned}
e_C+h_j&\le M+10\delta,\\
e_C+h_y&\le M+10\delta,\\
e_C+h_j+h_k-\rho&\le M+11\delta \qquad(\ell_j,\ell_k\le1/3).
\end{aligned} \tag{7}
$$
Pierwsza obejmuje też $k$ po odwróceniu kierunku cyklu.
Stosujemy [023, §4](../023-koszty/README.md) z dokładnie tymi samymi
masami w trzech wierszach. Zmienimy tylko oszacowanie wyrażeń z $z_i$
i wagi przy końcowym dodawaniu nierówności. W oznaczeniach tego
paragrafu 023 symbole $u,v,w$ dotyczą przenoszonych mas.

W pierwszym wierszu wprowadzamy
$G(X)=\max(X,(X-H)/H)$. W drugim i trzecim wystarcza $G(X)=X$.
W każdym przypadku
$$
(L-u)z_j-(L-1-w)Y t_c
\le \big((L-u)X-(L-1-w)Y G(X)\big)h_j .
$$
Gdy $G(X)=X$, wynika to z $z_j\le t_c$, $z_j\le Xh_j$ oraz
$L-u\ge(L-1-w)Y$. Gdy $G(X)>X$, korzystamy z
$t_c\ge X-H\ge G(X)h_j$ oraz $z_j\le Xh_j$.
Tak samo postępujemy dla $k$.

Zatem w funkcji $F$ z 023 zastępujemy składnik
$X_i(1-r_i/L-(L-1-w)X_{i'}/L)$ przez
$$
(1-r_i/L)X_i-(L-1-w)X_{i'}G(X_i)/L .
$$
Nadal mamy $M-e_C\ge F$ dla zmienionej funkcji. Sprawdzamy współczynniki
dla $L=L_0,L_1$. W pierwszym wierszu bierzemy
$X,Y\in\{0,H/(1-H),U\}$, w pozostałych $X,Y\in\{0,U\}$.
Na każdym z uzyskanych prostokątów $F$ jest afiniczna osobno
w $X,Y,1/L$. Gdy jedna ze zmiennych $X,Y$ jest zerem, najgorszy jest
drugi argument równy $U$. W wierszach 2 i 3 korzystamy też z symetrii
względem zamiany $j,k$.

Jawne wagi są w tabeli `weights` w [skrypcie](sprawdz.py) w jednostkach
$1/10000$. Pierwszy znak `x`, `y`, `b` oznacza kolejno wiersze 1, 2, 3,
a pozostałe dwa wskazują $X,Y$. Litera `p` oznacza $H/(1-H)$.
Wagi odnoszą się kolejno do poniższych wyrażeń.

1. Dla każdego $i=j,k,y$ bierzemy $h_i-\ell_i$ oraz trzy wyrażenia
   $h_i-(1+r)\ell_i/L_0$ dla $r=0.25,0.40,0.54$.
2. Dla każdego $i=j,k$ bierzemy
   $(1-H)\ell_i-h_i-b_i$, $(1-H)\ell_y-h_y-b_i$, $\ell_i-h_i-Uh_y-b_i$.
3. Tylko w trzecim wierszu dla $i=j,k$ dodajemy
   $\ell_i-h_i+\ell_y/3-2h_y/3-b_i$. Jak w 023, te wyrażenia są
   niedodatnie przy $\ell_i\le1/3$.
4. Na końcu bierzemy $\rho-2\ell_j,\rho-2\ell_k$.

Wszystkie wyrażenia są niedodatnie oprócz tych z parametrem $r$,
które są co najwyżej $\delta/r$ na mocy (1).
W każdym przypadku suma ważona ma wszystkie współczynniki co najmniej
takie jak odpowiednio $h_j-F$, $h_y-F$ albo $h_j+h_k-\rho-F$.
Porównujemy dziewięć nieujemnych zmiennych jak w 023.
Suma wag przy wyrażeniach z $r$ podzielonych przez odpowiadające im
$r$ jest co najwyżej odpowiednio $10,10,11$. To dowodzi (7).

## 5. Jeden niepokryty cykl

Stosujemy [wybór zachłanny z 023, §5](../023-koszty/README.md).
Zabrońmy S w punktach występujących na którymś cyklu jako $j,y,k$.
W kolejności nierosnących $h_i$, przy ustalonym porządku dla remisów,
wybieramy do S każdy dozwolony punkt, którego żaden sąsiad po krawędzi
jednobarwnej nie został wybrany. Przy niezgodności zostaje cykl $C_0$
z niepokrytą krawędzią $fg$.

Każdemu z $f,g$ przypisujemy cykl, z którego wynika zakaz, albo
przy braku zakazu cykl z krawędzią jednobarwną do wcześniej wybranego
sąsiada. Żaden nie zostaje przypisany $C_0$. Na użytym cyklu $C$
wcześniejszy koniec jego krawędzi jednobarwnej oznaczamy przez $c$.
Wtedy $h_c\ge h_d$, a przypisane punkty leżą w $\{d,y\}$ albo w $\{j,k\}$.

Przy dwóch różnych użytych cyklach (6) i (7) dają
$e_C+h_i\le M+C_1\delta$ dla przypisanego punktu $i$.
Z (3) mamy $e_{C_0}\le h_f+h_g+qU\delta$.
Zatem
$$
\sum_C d_C\ge M+(t-3-2C_1-qU)\delta\ge M .
$$

Przy jednym użytym cyklu wystarczy $e_C+e_{C_0}\le M+25\delta$.

* Gdy $\ell_f\ge1/3$ lub $\ell_g\ge1/3$, możemy przyjąć
  $\ell_f\ge1/3$. Jeśli $h_f\le N\delta$, korzystamy z
  $e_C+h_g\le M+C_1\delta$. W przeciwnym razie mamy
  $h_g-R_{fg}\le N\delta$ i używamy $e_C+h_f\le M+C_1\delta$.
  Wynika to z (5) dla $h_g\ge N\delta$ oraz z $R_{fg}\ge0$ dla $h_g<N\delta$.
  Na $C_0$ mamy $Z\le2qU\delta$. Koszt wynosi najwyżej
  $(C_1+7.6+2qU)\delta$.
* Gdy $\ell_f,\ell_g\le1/3$ i $\{f,g\}=\{j,k\}$, wystarcza ostatni
  wiersz (7) oraz $Z\le2qU\delta$ na $C_0$. Koszt wynosi
  $(11+2qU)\delta$.
* Gdy $\ell_f,\ell_g\le1/3$ i $\{f,g\}=\{d,y\}$, na $C$ mamy
  $z_k\le2\delta/(3u)$ i $b_k\ge t_y-2\delta/(3u)$ przez (1)
  oraz $1-2m_i\ge\ell_i$ dla $i=d,y$. Stąd
  $h_y+z_k-b_k\le10\delta/(3u)$. Ponadto $z_j-b_j\le qU\delta$.
  Z (6) po pominięciu $Z_+$ dostajemy
  $h_c+2h_d-R\le M+C_1\delta$. Na $C_0$ możemy teraz skorzystać
  z $Z-R_{fg}\le qU\delta$. Łączny koszt to co najwyżej
  $(C_1+10/(3u)+2qU)\delta$.

Wszystkie trzy koszty są co najwyżej $25\delta$.
W każdym przypadku uzyskaliśmy $\sum_C d_C\ge M$,
wbrew założeniu z §1. To kończy dowód.
