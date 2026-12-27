# 021 · Duże rodziny pięciokątów

Niech graf prosty będzie sumą $t$ rozłącznych krawędziowo pięciokątów.
Rozkład jest zgodny, jeśli wspólne kolorowanie A, B, S daje na każdym
cyklu jeden S i naprzemienną ścieżkę A, B po jego usunięciu.

**Twierdzenie.** Dla $t\ge10\,000$ zachodzi

$$
\boxed{\displaystyle
\max_{\text{rozkłady niezgodne}}\kappa_{\rm P}(G)
=T=4t+\frac{(t-1)^2}{4(3t+1)}.}
$$

[Konstrukcja z 005](../005-nieparzyste/pieciokaty.md) daje dolną granicę
już dla grafów spójnych. Górną udowodnimy dla wszystkich rozkładów
niezgodnych. Wykorzystamy cykl o najmniejszej stracie do ograniczenia
odległości we wszystkich cyklach. [Skrypt](sprawdz.py) sprawdza stałe
na ułamkach.

## 1. Strata i kolory

Przypuśćmy, że dla pewnej dopuszczalnej pseudometryki suma obwodów
przekracza $T$. Niech $D=d(P,Q)>0$ będzie średnicą, $p_{ij}=d(i,j)/D$,
$s=\sqrt{1-D}$, $L=3+4/(t-1)$. Dla każdego cyklu $C$ o obwodzie $Y_C$
piszemy

$$
e_C=Y_C/D-4,\qquad M=\frac{(L+1)s^2+1/(4L)}D,\qquad
d_C=M-e_C,\qquad \delta=\min_C d_C.
$$

Oznaczmy bliższy koniec średnicy dla $i$ przez $P_i$, przy remisie
wybierając $P$. To określa barwy A, B. Niech $\ell_i,w_i$ będą mniejszą
i większą odległością od $P,Q$ w skali $p$. Kładziemy

$$
h_i=\ell_i+w_i-1,\qquad m_i=\ell_i-h_i/2,\qquad
g_C=\sum_{i\in C}h_i-e_C.
$$

Test mas w skali $p$ ogranicza energię
$\mathcal E(b)=\sum_{i<j}b_i b_j p_{ij}$ przez $(\sum_i b_i)^2/(4D)$
dla $b_i\ge0$. Masy w tym samym punkcie dodajemy. Dajmy masę 1 na każdym
wierzchołku $C$ i dodatkowo po $L-2$ w $P,Q$. Z rozwinięcia
[(1) w 004](../004-rownosc/README.md) dla $z=L$ mamy

$$
L d_C=\left(\frac{(L+1/2)^2}{D}-\mathcal E(b)\right)
+\Phi/D+(L-2)g_C. \tag{1}
$$

Wszystkie składniki są nieujemne. Z $T=4tD+(t-1)DM$ wynika

$$
\sum_C d_C<M,\qquad e_C>0,\qquad 0\le\delta<M/t,\qquad g_C\le3d_C. \tag{2}
$$

Z [019, §1–2](../019-piec/README.md) średni obwód przekracza
$4+1/[L(L+1)]$, a przy $s\ge1/4$ wynosi co najwyżej $4+1/16$.
Stąd $s<1/4$ oraz $s-3s^2>1/[L(L+1)]$.
Podstawiając $L\le3+4/9999$ i sprawdzając końce przedziału, dostajemy

$$
0.164<s<0.1693,\qquad 0.196<M<H=0.205.
$$

W teście z masami $L,L,1$ na $P,Q,i$ zapas do górnej granicy
wynosi $L(M-h_i)$. Zatem $h_i\le M$. Z trójkąta i średnicy mamy

$$
0\le h_i\le\ell_i,\qquad
0\le m_i\le1/2,\qquad m_i\le\ell_i\le2m_i,\qquad
\ell_i\le(1+H)/2<U=0.603.
$$

## 2. Straty wzdłuż cyklu

Z [019, §4](../019-piec/README.md) każdy cykl ma jedną krawędź
jednobarwną $cd$. Piszemy cykl w kolejności $c,j,y,k,d,c$.
Wierzchołki $c,y,d$ mają jedną barwę, $j,k$ drugą.
Z nierówności Ptolemeusza dla $c,d,P,Q$ otrzymujemy

$$
R=\ell_c+\ell_d-p_{cd}
\ge2\ell_c\ell_d-\ell_c h_d-\ell_d h_c
=2m_cm_d-h_ch_d/2\ge0. \tag{3}
$$

Dla różnych barw mamy $p_{ix}\le w_iw_x+\ell_i\ell_x$.
Ponieważ $w_i\ge\ell_i$, wynika stąd

$$
\xi_{ix}=[p_{ix}-w_i]_+\le\ell_i h_x,\qquad
1-p_{ix}\ge[(1-H)\ell_i-h_i]_+.
$$

Niech $b_x=1-p_{xy}$ dla $x=j,k$ oraz
$B=b_j+b_k-\xi_{cj}-\xi_{dk}$. Sumowanie po pięciu krawędziach daje

$$
e_C\le h_c+h_d-R-B,\qquad
g_C\ge R+h_y+\sum_{x=j,k}\big((1-U)h_x+b_x\big). \tag{4}
$$

Każdy składnik sumy jest co najmniej $(1-U)(1-H)\ell_x\ge0.31\ell_x$.
Mamy też $h_y+b_j+b_k\ge(1-H)\ell_y$. W szczególności

$$
\ell_j+\ell_k+\ell_y\le g_C(1/0.31+1/(1-H))\le14d_C. \tag{5}
$$

## 3. Jeden cykl ogranicza wszystkie punkty

W tym punkcie bierzemy cykl $C$ o $d_C=\delta$ i oznaczamy końce
w taki sposób, aby $m_c\ge m_d$. Zmieniamy masy na $P,Q$ w (1)
o $u,-u$. Zmiana energii to $uA-u^2$, gdzie

$$
|A|=\left|\sum_{i\in C}(p_{Pi}-p_{Qi})\right|
=|1-2m_c-2m_d-2m_y+2m_j+2m_k|.
$$

Zapas w teście wynosi najwyżej $L\delta$. Dla $\delta>0$ bierzemy
$|u|=\sqrt{L\delta}<L-2$ ze znakiem $A$ i dostajemy
$|A|\le2\sqrt{L\delta}$. Przy $\delta=0$ dowolnie małe zmiany obu
znaków wymuszają $A=0$. Z (5) otrzymujemy

$$
m_c+m_d\ge1/2-\sqrt{L\delta}-14\delta>0.491.
$$

Najpierw $m_c\ge0.245$, zatem z (3) i $h_d\le2m_d$ wynika
$3\delta\ge R\ge(2m_c-H)m_d\ge0.285m_d$.
Stąd $m_d<0.001$ i $m_c>0.49$. Ponownie z (3) mamy
$R\ge0.775m_d\ge0.3875h_d$. W (4) także $1-U>0.3875$.
Zatem

$$
M-h_c=\delta+\sum_{i\in C\setminus\{c\}}h_i-g_C
\le\big(1+3(1/0.3875-1)\big)\delta.
$$

Wracamy do testu $L,L,1$ na $P,Q,c$. Dla dowolnego wierzchołka $i$
przenieśmy z $P_i$ do $i$ masę $r=0.017$. Energia wzrośnie o

$$
rLh_i+r(p_{ci}-p_{cP_i})-r^2\ell_i
\ge rLh_i-r(1+r)\ell_i
$$

z trójkąta. Wzrost nie przekracza $L(M-h_c)$, więc

$$
\boxed{h_i\le a\ell_i+\varepsilon,\qquad
a=0.339,\qquad \varepsilon=338\delta<0.007.} \tag{6}
$$

## 4. Koszt wyboru końca

Od teraz rozpatrujemy dowolny cykl i oznaczamy końce tak, aby
$X=\ell_c\ge Y=\ell_d$. Z (3) i (6) mamy
$R\ge2(1-a)XY-(X+Y)\varepsilon$. Wynika stąd

$$
\begin{aligned}
h_c+h_d-R&\le0.205+(2+2U)\varepsilon,\\
h_c+2h_d-R&\le M+(3+2U)\varepsilon. \tag{7}
\end{aligned}
$$

Dla pierwszej nierówności wystarczy sprawdzić
$a(X+Y)-2(1-a)XY\le0.205$ w rogach kwadratu $[0,U]^2$.
Dla drugiej, gdy $2(1-a)X\ge2a$, używamy $h_c\le M$ i (6) dla $d$.
W przeciwnym razie po użyciu (6) dla obu końców współczynnik przy $Y$
jest dodatni. Bierzemy $Y=X$ i dostajemy

$$
3aX-2(1-a)X^2\le\frac{9a^2}{8(1-a)}<0.196<M.
$$

Niech $S_0=\ell_j+\ell_k$. Z §2 i (6) mamy

$$
B\ge(1-H-a-Ua)S_0-(2+2U)\varepsilon
\ge0.251 S_0-(2+2U)\varepsilon.
$$

Z $e_C>0$, (4) i (7) dostajemy
$0.251S_0<0.205+2(2+2U)\varepsilon<0.251$. Zatem $S_0<1$.
Dla $x=j,k$ mamy $w_x\le 1-(1-a)\ell_x+\varepsilon$.
Tak samo ograniczamy $w_y$. W iloczynie $w_xw_y$ koszt obu błędów
jest najwyżej $2\varepsilon$, bo najpierw używamy $w_y\le1$ przy
błędzie od $x$, a potem $1-(1-a)\ell_x\le1$ przy błędzie od $y$.
Z Ptolemeusza otrzymujemy

$$
b_x\ge (1-a)(\ell_x+\ell_y)
 -(1+(1-a)^2)\ell_x\ell_y-2\varepsilon.
$$

Po zsumowaniu i odjęciu obu $\xi$ mamy

$$
\begin{aligned}
B+(4+2U)\varepsilon
&\ge (1-a-Ua)S_0+\big(2(1-a)-(1+(1-a)^2)S_0\big)\ell_y\\
&\ge a\max(S_0,\ell_y). \tag{8}
\end{aligned}
$$

W ostatnim kroku odejmujemy kolejno $aS_0$ i $a\ell_y$.
Obie funkcje są afiniczne w każdej zmiennej z osobna i nieujemne
w czterech rogach $[0,1]\times[0,U]$.

## 5. Jeden niepokryty cykl

Stosujemy [wybór zachłanny z 012, §2](../012-krotsze/README.md),
tym razem w kolejności nierosnących $\ell_i$ z ustalonym porządkiem
przy remisach. Zabrońmy S w punktach występujących na jakimkolwiek
cyklu jako $j,y,k$. Z pozostałych wybieramy kolejno do S każdy punkt,
którego żaden sąsiad po krawędzi jednobarwnej nie został wybrany.
Gdyby każda taka krawędź miała wybrany koniec, uzyskalibyśmy zgodność.
Wybieramy wierzchołki pierwotnego grafu. Dwa różne wierzchołki
mogą zajmować tę samą pozycję w pseudometryce.

Ustalmy cykl $C_0$ z niepokrytą krawędzią $fg$. Z (4) i (8) mamy

$$
e_{C_0}\le h_f+h_g+(4+2U)\varepsilon. \tag{9}
$$

Każdemu z $f,g$ przypiszmy cykl, z którego wynika zakaz S, albo przy
braku zakazu cykl z krawędzią jednobarwną do wcześniej wybranego sąsiada.
Oba przypisania omijają $C_0$. Dla każdego użytego cyklu $C$ niech $F_C$
będzie zbiorem przypisanych mu punktów. Oznaczamy końce jego krawędzi
jednobarwnej tak, by $c$ był wcześniejszy w pełnym porządku. Wówczas
$\ell_c\ge\ell_d$ i $c\notin F_C$. Punkty $F_C$ mają tę samą barwę,
więc $F_C\subseteq\{d,y\}$ albo $F_C\subseteq\{j,k\}$.

W obu przypadkach (6) i (8) dają
$\sum_{i\in F_C}h_i\le h_d+B+(6+2U)\varepsilon$.
Z (4) i (7) otrzymujemy

$$
e_C+\sum_{i\in F_C}h_i\le M+(9+4U)\varepsilon.
$$

Sumujemy po co najwyżej dwóch użytych cyklach i dodajemy (9).
Każdy z co najmniej $t-3$ pozostałych cykli ma stratę co najmniej
$\delta$. Wobec $(22+10U)\cdot338<t-3$ mamy

$$
\sum_C d_C\ge M-(22+10U)\varepsilon+(t-3)\delta\ge M.
$$

To przeczy (2) również dla $\delta=0$ i kończy dowód.
