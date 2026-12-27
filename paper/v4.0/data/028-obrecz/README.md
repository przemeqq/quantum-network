# 028 · Trójkąt krawędzi jednobarwnych

**Twierdzenie.** Niech graf prosty ma ustalony rozkład na $t\ge4$ rozłącznych
krawędziowo pięciokątów. Jeżeli suma obwodów dla dopuszczalnej pseudometryki
przekracza $T=4t+(t-1)^2/[4(3t+1)]$, to dla dowolnej średnicy i ustalonego
rozstrzygania remisów graf krawędzi jednobarwnych nie zawiera trójkąta.

Badamy obręcz z [014](../014-obrecz/README.md) dla $k=1$. Na trójkącie
testujemy każdego sąsiada osobno. Dzięki temu w zmianie energii nie ma
odległości między różnymi sąsiadami. [Dłuższe obręcze](dluzsze.md)
o $2k+1$ krawędziach wykluczamy dla $k\ge2$ i $t\ge\max(15,7k)$.

## 1. Trzy pięciokąty

Niech $D=d(P,Q)$ będzie średnicą, $p=d/D$, $s=\sqrt{1-D}$, $L=3+4/(t-1)$.
Używamy oznaczeń z [022](../022-przesuniecie/README.md). Barwę określa
bliższy koniec średnicy. Dla punktu $i$ piszemy $\ell_i,w_i$ na mniejszą
i większą odległość do $P,Q$ w skali $p$, $h_i=\ell_i+w_i-1$,
$t_i=1-w_i=\ell_i-h_i$. Dla stałych $H\ge s/(1-s)$ i $u=(1+H)/2$
mamy $0\le h_i\le H$ i $\ell_i\le u$.

Dla $z\ge2$ i cyklu $C$ o obwodzie $Y_C$ piszemy
$$
M_z=\frac{(z+1)s^2+1/(4z)}{D},\quad M=M_L,\qquad
e_C=Y_C/D-4,\quad g_C=\sum_{v\in C}h_v-e_C,\quad
\delta=\min_C(M-e_C).
$$
Z [004, (1)](../004-rownosc/README.md) i założenia o sumie obwodów mamy
$$
0\le(z-2)g_C\le z(M_z-e_C),\qquad \sum_C e_C>(t-1)M .
$$
Stąd $\delta\ge\gamma=M-\min_{z\ge2}M_z\ge0$.

Przypuśćmy, że istnieje trójkąt krawędzi jednobarwnych. Po ustaleniu barw
nazwijmy $P$ bliższy koniec jego wierzchołków. Według [019](../019-piec/README.md)
każdy pięciokąt ma dokładnie jedną krawędź jednobarwną. Trzy krawędzie
trójkąta pochodzą z trzech różnych pięciokątów, każdy ma postać
$(i,J,y,Z,j)$ z $i,j,y$ po stronie $P$. Połóżmy
$$
U=\sum_i\ell_i,\quad S=\sum_i h_i,\quad
R=\sum_{ij}(\ell_i+\ell_j-p_{ij}),\quad
\Delta=L(M-S)+R,\quad X=2(M-S)+R .
$$
Sumy biegną po wierzchołkach lub krawędziach trójkąta. Ptolemeusz daje
$\ell_i+\ell_j-p_{ij}\ge t_i\ell_j+t_j\ell_i$, więc
$$
R\ge\sum_i t_i(U-\ell_i)\ge (U-S)[U-u]_+ .
$$
Nadajmy masę 1 każdemu wierzchołkowi trójkąta oraz $L-2,L$ punktom $P,Q$.
Energia wynosi $L(L+1)+LS-R$. Zapas do granicy $(L+1/2)^2/D$ to $\Delta$.
W szczególności
$$
\Delta\ge0,\qquad X=2\Delta/L+(1-2/L)R\ge0. \tag{1}
$$

Dla każdego z sześciu wystąpień sąsiada $J$ przy $i$ (także $Z$ przy $j$)
oznaczmy
$$
\xi=p_{iJ}-w_i,\quad b_J=1-p_{Jy},\quad C_J=[\xi-b_J]_+,\quad
B=\sum_J C_J .
$$
Z Ptolemeusza, jak w [022, §1](../022-przesuniecie/README.md),
$\xi\le\ell_i h_J$ i $b_J\ge[t_J-h_y\ell_J]_+$.
Trzy pięciokąty dają w sumie najwyżej $2S-R+B$, a pozostałe
$n=t-3$ dają najwyżej $n(M-\delta)$. Zatem
$$
 B>X+n\delta . \tag{2}
$$
W szczególności $U>0$. Niech $O\le n\gamma$ będzie nieujemne.
Dla każdego $z>2$ suma trzech $g_C$ jest najwyżej
$$
\frac z{z-2}(3M_z-2M-O),
$$
bo suma trzech $e_C$ przekracza $2M+O$. Niech $G$ będzie dowolną
górną granicą tej sumy $g_C$. Z definicji $g_C$ dostajemy
$$
G\ge R+\sum_y h_y+\sum_J(h_J-\xi+b_J)
\ge R+\sum_y h_y+\frac{1-u}{u}(X+O). \tag{3}
$$
Istotnie, $C_J\le u h_J$. Suma po $y$ liczy trzy wystąpienia.

## 2. Dwie granice poprawki

Wybierzmy $0\le Y\le H<1$ tak, by $h_y\le Y$ przy każdym wystąpieniu.
Niech $\theta=Y/(1-Y)$, $\rho=1-Y$. Wtedy
$b_J\ge\rho[t_J-\theta h_J]_+$. Dla $0<r\le(L-2)(1-H)/4$
zastosujmy [022, (1)](../022-przesuniecie/README.md) do $J$.
Przy $a=(1+r)/L$ i $a(1+u)\le1-H$ mamy
$$
\delta\ge r((1-a)h_J-a t_J)
\ge c h_J-ra b_J/\rho,\qquad c=r(1-a/\rho)>0 .
$$
Ponieważ $ra\ell_i\le c\rho$, wynika stąd $c C_J\le\ell_i\delta$ i
$$
 B\le 2U\delta/c . \tag{4}
$$
To wystarcza dla $t\ge61$. Istotnie, z [019, §2](../019-piec/README.md)
mamy $s<1/4$, gdyż $1/[L(L+1)]>1/16$. Można wziąć $H=Y=1/3$,
$u=2/3$, $r=1/6$. Wtedy $a\le7/18$, $c\ge5/72$, więc $nc\ge4\ge2U$,
wbrew (2).

Do drugiej granicy wystarczą warunki
$$
 A=L-U-S\theta\ge u,\qquad
 (A+2u)(1-u)\ge2u S(1+\theta). \tag{5}
$$
Ustalmy $J$ przy $i$ z $C_J>0$. Dla punktu trójkąta $v$ piszemy
$K_{vJ}=w_v-t_J-p_{vJ}$. Odwrotna nierówność Ptolemeusza
$p_{vJ}\ge w_vw_J-\ell_v\ell_J$ daje $K_{vJ}\le\ell_v h_J+h_v t_J$.
Przy $v=i$ znamy dokładną wartość $K_{iJ}=-\xi-t_J$.

W teście z §1 przenieśmy z $Q$ do $J$ masę
$q=(A+2\ell_i)/(2(1+\theta))$. Mamy $0<q\le L$ z $U\ge\ell_i$.
Zmiana energii nie przekracza $\Delta$, więc
$$
\begin{aligned}
\Delta
&\ge q(L h_J-t_J-\sum_v K_{vJ})-q^2\ell_J\\
&\ge q((L-U+\ell_i-q)h_J+\xi-(S+q)t_J)\\
&\ge q\left((q(1+\theta)-\ell_i)h_J+C_J+
              (1-(S+q)/\rho)b_J\right).
\end{aligned}
$$
W ostatnim kroku użyliśmy $\xi=C_J+b_J$ oraz $t_J\le\theta h_J+b_J/\rho$.
Ponieważ $q(1+\theta)-\ell_i=A/2>0$, możemy podstawić
$h_J\ge(C_J+b_J)/\ell_i$. Współczynnik przy $b_J$ w nawiasie wynosi
$(q(1-\ell_i)-S\ell_i)/(\rho\ell_i)\ge0$. Wynika to z (5)
i wklęsłości $(A+2x)(1-x)-2x S(1+\theta)$ na $[0,u]$. Dostajemy
$$
 C_J\le \frac{4(1+\theta)\ell_i}{(A+2\ell_i)^2}\Delta .
$$
Funkcja $x/(A+2x)^2$ jest wklęsła na $[0,u]$, bo $A\ge u$.
Każdy punkt trójkąta ma dwa wystąpienia. Z nierówności Jensena wynika
$$
 B\le 2F\Delta,\qquad F=\frac{4(1+\theta)U}{(A+2U/3)^2}. \tag{6}
$$

## 3. Sprawdzenie przedziałowe dla $4\le t\le60$

Z (2), (4) i (6) koniecznie $nc<2U$ oraz $X+o<2f\Delta$ dla obu par
$$
(f,o)=(F,O),\qquad (f,o)=\left(F\left(1-\frac{nc}{2U}\right),0\right).
$$
Według (1) dla każdej pary muszą zachodzić
$$
 Lf>1,\qquad 2(Lf-1)(M-S)+(2f-1)R>o . \tag{7}
$$
[Skrypt](sprawdz.py) wyklucza (7) na ułamkach zwykłych.

Według [019, §2](../019-piec/README.md) mamy $0.01<s<0.30$
i $1/8-s^2>1/[L(L+1)]$. Dzielimy zakres $s$ na przedziały $[a,b]$
o długości $0.01$. Przyjmujemy $H=b/(1-b)$ i $r=(L-2)(1-H)/4$.
Wartość $\gamma$ jest najmniejsza w punkcie przedziału najbliższym
$1/(2L)$. Dla $s\le1/4$ wynosi $(2Ls-1)^2/(4LD)$, potem rośnie,
bo minimum $M_z$ wypada w $z=2$. Daje to dolną granicę $O$.
Dla każdego z parametrów $z$ w skrypcie funkcja $3M_z-2M$ jest ilorazem
funkcji afinicznych w $s^2$ z dodatnim mianownikiem. Wystarczą oba końce.
Do $G$ bierzemy najmniejszą z otrzymanych górnych granic.

Zaczynamy od $0\le U\le3u$, $0\le S\le3H$. W każdym prostokącie
sprawdzamy $S\le U$, $S\le M+G/L$, dolne granice $R,X$ z §1 i górną
granicę $Y$ z (3), ograniczoną dodatkowo przez $H$. Po sprawdzeniu (5)
ograniczamy $F$ z góry, używając dolnej granicy $A$ i górnej $U$.
Przy ustalonym $A$ funkcja $U/(A+2U/3)^2$ rośnie do $3A/2$.
Dlatego przy podstawianiu górnej granicy $U$ sprawdzamy też
$2U/3\le A$. Obie wartości $f$ możemy zwiększyć, bo $\Delta\ge0$.
W (7) podstawiamy górną granicę $M-S$, a dla $R$ dolną lub górną $G$
zależnie od znaku $2f-1$. Jeśli przedział jest zbyt szeroki, dzielimy
dłuższy bok na pół.

Uruchom `python -B paper/v4.0/data/028-obrecz/sprawdz.py`.
