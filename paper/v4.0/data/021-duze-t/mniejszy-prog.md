# 021b · Wystarczy 140 pięciokątów

**Twierdzenie.** Dla $t\ge140$ maksimum $\kappa_{\rm P}$ po niezgodnych
rozkładach na $t$ pięciokątów wynosi
$T=4t+(t-1)^2/[4(3t+1)]$. Ta sama wartość obowiązuje dla grafów spójnych.
[Rdzeń z 019](../019-piec/rodzina.md) dla $m=3$ wraz z doczepionymi
cyklami daje dolną granicę.

Zachowujemy [założenia, oznaczenia oraz wzory (1)–(5) z 021](README.md).
Ponownie zakładamy, że suma obwodów przekracza $T$.
Wykorzystamy jeden punkt najlepszego cyklu do porównania **par** punktów
na pozostałych cyklach. Użyjemy też innej kolejności wyboru S.
[Test](sprawdz_140.py) sprawdza rachunki na ułamkach.

## 1. Jeden wyróżniony punkt

Mamy $L\le3.029$. Podstawienie do nierówności
$s-3s^2>1/[L(L+1)]$ z §1 w 021 daje teraz

$$
0.145<s<0.1883,\qquad 0.17<M<H=0.235,\qquad
\ell_i\le(1+H)/2<U=0.62,\qquad \delta<M/t<0.00168.
$$

Wzory (1)–(4) z 021 pozostają prawdziwe. W uzasadnieniu (5) trzeba
zmienić stałą $0.31$. Użyjemy nieco mocniejszej wersji (4).
Dla cyklu $c,j,y,k,d,c$ piszemy $V=\ell_j+\ell_k$.
Z $b_x\ge[(1-h_y)\ell_x-h_x]_+$ dla $x=j,k$ wynika

$$
g_C\ge R+h_y+(1-U)(1-h_y)V
\ge R+(1-U)V+h_y/2,
$$

bo $(1-U)V\le2(1-U)U<1/2$. Jak poprzednio mamy też
$g_C\ge R+(1-H)\ell_y+(1-U)(h_j+h_k)$. Stąd

$$
\ell_j+\ell_k+\ell_y
\le\big(1/(1-U)+1/(1-H)\big)g_C\le14d_C. \tag{10}
$$

Wybieramy cykl $C_*=(a,j,y,k,b)$ ze stratą $\delta$,
gdzie $m_a\ge m_b$. Niech $R_*=\ell_a+\ell_b-p_{ab}$ i $g_*=g_{C_*}$.
Zmiana mas na $P,Q$ jak w §3 w 021 daje

$$
m_a+m_b\ge1/2-\sqrt{L\delta}-14\delta>0.405,\qquad
(2m_a-H)m_b\le R_*\le3\delta.
$$

Zaczynamy od $m_a\ge0.2$. Dwukrotne użycie
$m_a>0.405-3\delta/(2m_a-H)$ daje kolejno $m_a>0.374$ i $m_a>0.395$.
Stąd

$$
R_*\ge0.555m_b\ge0.2775\ell_b,\qquad
w_a=1-m_a+h_a/2<0.725. \tag{11}
$$

## 2. Przeniesienie masy z zachowaniem odległości do $a$

Pokażemy dla dowolnego wierzchołka $i$ i $0<r\le0.135$, że

$$
p_{ai}\le p_{aP_i}+r\ell_i-L h_i+L\delta/r,\qquad
h_i\le\frac{1+r}{3}\ell_i+\delta/r. \tag{12}
$$

Druga nierówność wynika z pierwszej przez trójkąt. Pierwszą wykażemy
przez przeniesienie masy jak w [022](../022-przesuniecie/README.md).
Oznaczmy bliższy koniec średnicy dla $i$ przez $P$, dalszy przez $Q$,
w razie potrzeby zamieniając nazwy po ustaleniu barw.
Zamiana nazw zachowuje wcześniejszy wybór barw, także przy remisach.
Po pominięciu $a$ na $C_*$ zostają dwa punkty każdej barwy.
W punkcie $v$ barwy $P$ mamy $p_{iv}-p_{Pv}\ge\ell_i-2\ell_v$.
W punkcie $v$ barwy $Q$ mamy $p_{iv}-p_{Pv}\ge h_i-\ell_i-h_v$.
Sumując po czterech punktach, dostajemy co najmniej $2h_i-E$, gdzie

$$
E=\begin{cases}
2(\ell_b+\ell_y)+h_j+h_k & P_a=P,\\
2(\ell_j+\ell_k)+h_y+h_b & P_a=Q.
\end{cases}
$$

W pierwszym przypadku używamy
$g_*\ge R_*+(1-H)\ell_y+(1-U)(h_j+h_k)$, w drugim
$g_*\ge R_*+(1-U)(\ell_j+\ell_k)+h_y/2$.
W obu przypadkach (11) daje $0.135 E\le g_*$.

W teście z (1) w 021 na $C_*$ przenosimy $r$ z $P$ do $i$.
Zmiana energii wynosi co najmniej
$r(Lh_i+p_{ai}-p_{aP}-E)-r^2\ell_i$.
Zapas przed zmianą wynosi co najwyżej $L\delta-(L-2)g_*$.
Ponieważ $rE\le(L-2)g_*$, dostajemy (12). Przy zbieżnych punktach
sumujemy masy. Każdy punkt sprawdzamy osobnym testem.

## 3. Para tej samej barwy

Dla punktów $c,d$ o bliższym końcu $P$ niech $X=\ell_c$, $Y=\ell_d$,
$R=X+Y-p_{cd}$, $W=Yh_c+Xh_d$, $\lambda=p_{aP}$.
Bierzemy $r=0.135$. Z Ptolemeusza i (12) otrzymujemy

$$
\lambda p_{cd}\le Yp_{ac}+Xp_{ad}
\le\lambda(X+Y)+2rXY-LW+(X+Y)L\delta/r.
$$

Dodajemy do $\lambda R\ge LW-2rXY-(X+Y)L\delta/r$ nierówność
$rR\ge r(2XY-W)$ z (3) w 021. Otrzymujemy

$$
(\lambda+r)R\ge (L-r)W-(X+Y)L\delta/r.
$$

Piszemy $A_i=[h_i-8\delta]_+$. Wówczas

$$
R\ge17 A_c A_d. \tag{13}
$$

Istotnie, przy $A_cA_d=0$ wystarczy $R\ge0$.
Poza tym przypadkiem korzystamy z $L/[r(L-r)]\le8$,
$\lambda\le0.725$ oraz $\ell_i\ge3A_i/(1+r)$ z (12).
Dostajemy

$$
R\ge\frac{3-r}{0.725+r}(YA_c+XA_d)
\ge\frac{6(3-r)}{(0.725+r)(1+r)} A_c A_d\ge17A_c A_d.
$$

Ustawmy teraz $h_c\ge h_d$. Dla $q=1,2$ mamy

$$
h_c+q h_d-R\le M+8q\delta. \tag{14}
$$

Jeśli $17A_c\ge q$, wystarcza $h_c\le M$ i (13). W przeciwnym razie
korzystamy z $A_d\le A_c$. Gdy $A_c=0$, mamy $h_c\le M$ i
$h_d\le8\delta$. Gdy $A_c>0$, pozostaje sprawdzić
$(1+q)A_c-17A_c^2+8\delta\le M$. Lewa strona jest nie większa od
$9/68+8\cdot0.00168<0.17$.

## 4. Para różnych barw

Na dowolnym cyklu $c,j,y,k,d,c$ bierzemy $x=j$ albo $x=k$.
Niech $b_x=1-p_{xy}$, a $\xi$ oznacza odpowiednio $\xi_{cj}$ lub
$\xi_{dk}$, więc $\xi\le U h_x$. Pokażemy trzy granice

$$
\begin{aligned}
b_x-\xi &\ge -10\delta,\\
b_x-\xi &\ge h_y/2-17\delta,\\
b_x-\xi &\ge h_x-39\delta. \tag{15}
\end{aligned}
$$

Z $b_x\ge(1-H)\ell_x-h_x$ i z analogicznej nierówności dla $y$
stosując (12) z $r=0.135$ otrzymujemy

$$
b_x\ge1.02\max(h_x,h_y)-15\delta. \tag{16}
$$

To już daje pierwszą granicę w (15) po przemnożeniu przez $0.61$
i użyciu $b_x\ge0$. Zachowując $h_y$ zamiast $H$ w nierówności
$b_x\ge\ell_x-h_x-\ell_x h_y$ oraz stosując (12) z $r=0.1$, mamy

$$
b_x\ge1.72h_x-0.62h_y-28\delta. \tag{17}
$$

Potrzebujemy jeszcze wspólnej granicy dla $h_x+h_y$.
Dodajmy nierówności Ptolemeusza dla $x,y,a,P$ i $x,y,a,Q$.
Po wstawieniu (12) dla $x,y$ dostajemy

$$
\begin{aligned}
(1+h_a)p_{xy}&\le p_{ax}(1+h_y)+p_{ay}(1+h_x),\\
(1+h_a)b_x&\ge (L-0.725)(h_x+h_y)+2Lh_xh_y\\
&\quad-r\big(\ell_x(1+h_y)+\ell_y(1+h_x)\big)
-2(1+H)L\delta/r .
\end{aligned}
$$

W drugiej linii użyliśmy (11) i $p_{aP_x}+p_{aP_y}=1+h_a$.
Podstawiamy $\ell_i\le(b_x+h_i)/(1-H)$ dla $i=x,y$.
Współczynnik $2L-2r/(1-H)$ przy $h_xh_y$ jest dodatni.
Przenosimy składniki z $b_x$ na lewą stronę. Otrzymujemy

$$
(1+H)\left(1+\frac{2r}{1-H}\right)b_x
\ge\left(3-0.725-\frac r{1-H}\right)(h_x+h_y)
-2(1+H)L\delta/r.
$$

Dla $r=0.135$ oraz $r=0.08$ daje to odpowiednio

$$
b_x\ge1.25(h_x+h_y)-34\delta,\qquad
b_x\ge1.45(h_x+h_y)-63\delta. \tag{18}
$$

Łączymy (16) z pierwszą nierównością (18) z wagami $0.9,0.1$.
Używamy $0.918\max(h_x,h_y)\ge0.495h_x+0.375h_y$.
To daje drugą granicę (15). Łączymy (17) z drugą nierównością (18)
z wagami $0.7,0.3$. Współczynniki przy $h_x,h_y$ wynoszą
$1.639,0.001$, a koszt to $38.5\delta$. To daje trzecią granicę (15).

## 5. Wybór S według $h_i$

Stosujemy [§5 z 021](README.md), tym razem w kolejności nierosnących
$h_i$. Ustalamy niepokrytą krawędź $fg$ cyklu $C_0$ oraz przypisujemy
jej końcom inne cykle tak jak tam. Z (4) w 021 i pierwszej granicy (15)

$$
e_{C_0}\le h_f+h_g+20\delta .
$$

Na cyklu $C$ z przypisanymi punktami $F_C$ oznaczamy wcześniejszy koniec
krawędzi jednobarwnej przez $c$. Zatem $h_c\ge h_d$, a $F_C$ zawiera się
w $\{d,y\}$ albo w $\{j,k\}$. W każdym przypadku mamy

$$
e_C+\sum_{i\in F_C}h_i\le M+57|F_C|\delta. \tag{19}
$$

W pierwszym przypadku stosujemy (14) z $q=2$ i drugą granicę (15)
dla obu $x$. Łączny koszt wynosi $(16+2\cdot17)\delta=50\delta$.
W drugim przypadku bierzemy $q=1$, trzecią granicę (15) dla punktów
przypisanych i pierwszą dla pozostałych. Koszt to
$(8+39+10)\delta=57\delta$ przy jednym punkcie lub
$(8+2\cdot39)\delta=86\delta$ przy obu.

Sumujemy (19) po użytych cyklach i dodajemy granicę dla $C_0$.
Poza nimi zostaje co najmniej $t-3$ cykli. Stąd

$$
\sum_C d_C\ge M-(20+2\cdot57)\delta+(t-3)\delta\ge M.
$$

Sprzeczność z (2) w 021 kończy dowód.
