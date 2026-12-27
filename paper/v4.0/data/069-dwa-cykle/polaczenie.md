# Trzy kolejne krawędzie wystarczają do porównania z trójkątem

**Twierdzenie.** W [oznaczeniach 069](README.md) dla $k=1$ zachodzi
$$
F=R-lX-Y+l-1\ge0
\quad\text{przy}\quad
0\le y\le x\le 2/3,\qquad \max_i\eta_i\le 2/5.
$$
Cykle mogą się przecinać. Używamy porównania kroków 1 i 2
z [069](README.md) oraz [dwóch oszacowań algebraicznych](bez-siatki.md).
Dowód nie wymaga obliczeń komputerowych.

## 1. Warunek konieczny na każdej krawędzi

Przypuśćmy, że $F<0$. Jak w [069, §4](README.md#4-trójkąt-i-cykl-o-długich-bokach)
na krawędzi $uv$ rozważmy profile $f_i=d(a_i,b_u)$, $g_i=d(a_i,b_v)$
względem trójkąta. Oznaczamy długość krawędzi przez $d=1-\tau$.
Piszemy
$$
F_i=f_i+g_i,\quad p_i=F_i-d\ge0,\quad P=\sum_i p_i,\quad
G=\sum_i F_i-X+1-2d=P-1+x-\tau.
$$
Niech $w_i(f)=1-f_j-f_k\le\eta_i$, gdzie $\{i,j,k\}=\{1,2,3\}$,
i tak samo dla $g$. Połóżmy
$$
L_i=w_i(f)+w_i(g)=2-F_j-F_k=2\tau-p_j-p_k,\quad
z_i(f)=(-w_i(f)-\eta_i)_+.
$$
Z oszacowania na $C_*$ w 069 mamy $3G\ge x\tau\ge0$.
Suma $G$ po całym cyklu to $x+2F<x$, zatem $x>0$. Na dowolnych trzech
kolejnych krawędziach suma $P$ jest więc mniejsza niż
$x+3(1-x)+y\le 3-x=X$.

Zdefiniujmy $W(f)=\sum_i f_i(w_i(f))_+$.
Na sąsiedniej krawędzi o profilach $f,h$ i długości $1-r$
połóżmy $b_i=1-h_i$. Dodając Ptolemeusza dla trzech boków,
otrzymujemy
$$
\sum_i(1-w_i(f))b_i\le 2\sum_i f_i-X+Xr.
$$
Z trójkąta $0\le b_i\le f_i+r$. Ponieważ
$\sum_i(w_i(f))_+\le\sum_i\eta_i=x$,
$$
\sum_i b_i\le2\sum_i f_i-X+3r+W(f).
$$
Na tej krawędzi $P=\sum_i f_i-\sum_i b_i+3r\ge X-\sum_i f_i-W(f)$.
Dodajmy analogiczną granicę dla drugiego sąsiada oraz
$P=\sum_i F_i-3d$ dla środkowej krawędzi. Ich suma jest mniejsza od $X$,
więc na każdej krawędzi zachodzi
$$
3\tau<x+W(f)+W(g)\le
\min\left(x+\sum_i\eta_i F_i,\ 2x+\tfrac12\sum_i(L_i)_+\right). \tag{1}
$$
Druga granica wynika z
$(w_i(f))_++(w_i(g))_+\le\eta_i+(L_i)_+/2$.
Gdy obie liczby są dodatnie, ich suma nie przekracza $2\eta_i$.
W przeciwnym razie tylko jeden składnik może być dodatni,
a każdy jest co najwyżej $\eta_i$.

## 2. Cel lokalny

Na każdej krawędzi wykażemy
$$
\sum_i(L_i)_+\le 2x\tau+
\sum_i\left((1-g_i)z_i(f)+(1-f_i)z_i(g)\right). \tag{2}
$$
Z [069, (5)](README.md#4-trójkąt-i-cykl-o-długich-bokach)
po zsumowaniu (2) wynika $F\ge0$, wbrew założeniu.
Rozróżniamy liczbę dodatnich $L_i$. Gdy nie ma takich wyrazów,
(2) jest oczywiste. Jeżeli są co najmniej dwa, każda liczba $F_i$
występuje w sumie $F_i+F_j<2$, a $F_j\ge d$. Zatem
$F_i<1+\tau$, a z (1)
$$
\tau<2x/(3-x)\le4/7. \tag{3}
$$

## 3. Trzy dodatnie wyrazy

Gdy $x\le1/3$, mamy $P\ge1-x+\tau\ge3\tau$, bo $\tau\le y\le x$.
Wtedy $\sum_i L_i=6\tau-2P\le0$, więc nie ma trzech dodatnich wyrazów.
Pozostaje $x>1/3$. Przypuśćmy, że $\sum_i L_i>2x\tau$. Niech $D_i=f_i-g_i$.
Z trójkąta $f_j+f_k,g_j+g_k\ge1-\eta_i$.
Stąd $|D_j+D_k|\le2\eta_i-L_i$. Ponieważ dwukrotność $D_i$
jest sumą dwóch takich par pomniejszoną o trzecią,
$|D_i|\le x-\sum_i L_i/2<xd$.
Zatem $\sum_{i<j} D_iD_j\ge-x^2d^2$.
Istotnie, minimum na sześcianie przypada w wierzchołku,
bo wyrażenie jest liniowe w każdej zmiennej osobno.

Niech $\overline F=\sum_i F_i/3$ i $V=\sum_i(F_i-\overline F)^2$.
Z założenia $3\overline F<3-x\tau$. Sumując Ptolemeusza, mamy
$$
2(3-x)d\le\sum_{i<j}(F_iF_j-D_iD_j)
\le3\overline F^2-V/2+x^2d^2.
$$
Wobec tego
$$
V/2\le (3-x\tau)^2/3+x^2(1-\tau)^2-2(3-x)(1-\tau)
\le B(\tau)=-11/9+22\tau/9+16\tau^2/27.
$$
Ostatnią granicę otrzymujemy dla $x=2/3$. Wyrażenie jest wypukłe
w $x$. Różnica wartości na końcach $[1/3,2/3]$ to
$(3-6\tau+4\tau^2/3)/3\ge0$ z (3).

Ponieważ $\sum_i(\eta_i-x/3)^2\le 2x/5-x^2/3\le3/25$,
z (1) i nierówności Cauchy'ego
$$
3\tau<x(2-x\tau/3)+\sqrt{3V/25}
\le4/3-4\tau/27+\sqrt{6B(\tau)/25}.
$$
Mamy $\tau>4/9$, gdyż $B$ rośnie i $B(4/9)<0$.
Zatem $85\tau/27-4/3>0$. Jednak
$(85\tau/27-4/3)^2-6B(\tau)/25$ ma dodatni współczynnik
przy $\tau^2$ i wyróżnik $-350056/1366875<0$. To sprzeczność.

## 4. Dwa dodatnie wyrazy

Niech $L_1,L_2>0$, $L_3\le0$. Załóżmy, że $L_1+L_2>2x\tau$.
Przy $p=p_3$, $Z=-L_3$, $a=1-x$ mamy
$$
F_3=d+p,\quad F_1+F_2=2+Z,\quad Z+2p<2a\tau. \tag{4}
$$
Połóżmy $s=f_1+f_2-1$, $t=g_1+g_2-1$. Wtedy $s+t=Z$ oraz
$s,t\ge-\eta_3$. Ponieważ $|f_3-g_3|\le d$, Ptolemeusz
dla boków 13 i 23 daje
$$
\begin{aligned}
(1+a+\eta_3)d
 &\le d+p+g_3s+f_3t\\
 &\le d+p+(d+p)Z/2+d(Z+2\eta_3)/2.
\end{aligned}
$$
Zatem $ad\le p+(d+p/2)Z$. Wstawiając (4), dostajemy
$$
d(1-2\tau)<p\left(\tau-\frac{1-2\tau+p}{a}\right). \tag{5}
$$
Dla $x\le1/2$ z (3) mamy $\tau<2/5$.
Lewa strona (5) jest większa niż $3/25$,
a prawa jest co najwyżej $p(2/5-p)\le1/25$.

Pozostaje $x\ge1/2$. Przyjmijmy $F_1\ge F_2$.
Z $L_2>0$ mamy $F_1<1+\tau-p$, więc $F_2>F_3$.
W (1) największy możliwy wkład dostaniemy, przypisując
$2/5$ do $F_1$ i $x-2/5$ do $F_2$. Ponieważ $x-2/5\le2/5$,
$$
\begin{aligned}
3\tau &< x+(2/5)(1+\tau-p)+(x-2/5)(1+Z-\tau+p)\\
 &\le x(2-p+(9/5-2x)\tau)
 \le (2/3)(2-p+7\tau/15).
\end{aligned}
$$
Użyliśmy (4) i monotoniczności w $x$.
Pochodna jest dodatnia, bo $p<\tau\le4/7$ i $x\le2/3$.
Stąd $\tau<T=(60-30p)/121<1/2$.
Przy $a\le1/2$ warunek (5) wymaga
$$
(1-T)(1-2T)-p\big(T-2(1-2T+p)\big)<0.
$$
Wolno zastąpić $\tau$ przez $T$, gdyż pochodna lewej strony
jako funkcji argumentu $u$ wynosi $4u-3-5p<0$ dla $0\le u\le T$.
Lewa strona wynosi $(49232p^2-3328p+61)/14641$,
a wyróżnik licznika to $-937024$. To wyklucza (5).

## 5. Jeden dodatni wyraz

Niech $L=L_3>0$, $L_1,L_2\le0$. Przyjmijmy $f_1+g_2\le f_2+g_1$
po ewentualnej zamianie 1 i 2. Piszemy
$$
p=f_1,\quad q=g_2,\quad a=1-f_2,\quad b=1-g_1,\qquad
A=a+b,\quad M=p+q,\quad \delta=\eta_3.
$$
Zatem $L=A-M$, $M\le2-A$ i $A\le1+L/2$.
Połóżmy
$$
h=2\delta-L\ge0,\quad e=2\tau-L\ge0,\quad s=1-L/2.
$$
Pierwszy znak wynika z $w_3(f),w_3(g)\le\delta$, drugi z $L=2\tau-p_1-p_2$.

### Dodatni zapas z dwóch trójkątów

W prawej stronie (2) oprócz $2x\tau$ wystarczą dwa wyrazy
$K=(1-g_1)z_1(f)+(1-f_2)z_2(g)$. Jak w końcówce 069,
z $f_3+p\ge1-\eta_2$ i $g_3+q\ge1-\eta_1$ mamy
$$
\begin{aligned}
K &\ge b(1-a-p-\eta_1-\eta_2)+a(1-b-q-\eta_1-\eta_2)\\
  &= (1-x)A-AM+(a-b)^2+a(p-a+\delta)+b(q-b+\delta).
\end{aligned}
$$
Liczby $p-a+\delta$ i $q-b+\delta$ są nieujemne
z trójkąta i sumują się do $h$. Wszystkie trzy ostatnie wyrazy
są więc nieujemne. Gdy $A\le1-x$, mamy od razu
$K\ge(1-x)(A-M)=(1-x)L$ i $L\le K+2x\tau$.
Pozostaje $A>1-x$. Wtedy trzy ostatnie wyrazy dają
co najmniej
$$
(a-b)^2+Ah/2-|a-b|h/2\ \ge\ h(A/2-h/16).
$$

### Granica dla $A$

Ptolemeusz daje
$$
(1-\delta)d\le f_1g_2+f_2g_1
\le ((2-A)^2+M^2)/4.
$$
Podstawiając $A=M+L$, $2\delta=h+L$, $2\tau=e+L$,
otrzymujemy
$$
(2-A)M\le d h+s e. \tag{6}
$$
Z drugiej strony po uzupełnieniu kwadratu
$$
(1+L/2-A)^2\ge 2(1-\delta)d-s^2
\ge1/5+L-L^2/4-6\tau/5.
$$
Przy zaprzeczeniu (2) mamy $L>2x\tau$. Korzystając też z (1),
otrzymujemy zakres
$$
0\le L\le4/5,\quad
\tau\le\min\left(\frac L{2x},\frac{2x+L/2}{3}\right),\quad
1-x<A\le1+L/2-\sqrt{(1/5+L-L^2/4-6\tau/5)_+}. \tag{7}
$$

### Dwa porównania

W zakresie (7) obowiązują nierówności
$$
\begin{aligned}
(2-A)(A/2-1/20+L/16)&\ge s(A+x-1),\\
(2-A)x &\ge s(A+x-1).
\end{aligned} \tag{8}
$$
Ich [dowód algebraiczny](bez-siatki.md) korzysta z podstawienia
$t=L/2$, $r=1+t-A$.
Ponieważ $h\le4/5-L$ i $d\le s$, po pomnożeniu pierwszej
przez $h$, a drugiej przez $e$ mamy z (6)
$$
h(A/2-h/16)+xe\ \ge\ (A+x-1)M.
$$
Wolno podzielić przez $2-A>0$, bo $A\le1+L/2\le7/5$.
Po wstawieniu do granicy na $K$ otrzymujemy
$K+2x\tau\ge A-M=L$.
To kończy ostatni przypadek (2).

### Dodatkowe sprawdzenie (8) przy $x\ge1/3$

[Program](polaczenie.py) dzieli każdy z przedziałów
$[1/3,2/3]$ i $[0,4/5]$ na 20 równych części.
Dla prostokąta $[x_0,x_1]\times[L_0,L_1]$ zastępuje $\tau$
w (7) przez
$T=\min(L_1/(2x_0),(2x_1+L_1/2)/3)$.
W górnej granicy na $A$ bierze $L_1$ przed pierwiastkiem,
$L_0$ pod pierwiastkiem, bo $L-L^2/4$ rośnie.
Pierwiastek zaokrągla w dół do wielokrotności $1/1000$.
Niech $A_1$ oznacza wynikową górną granicę.

Sprawdzamy (8) na całym przedziale $[1-x_1,A_1]$,
pomijając przedziały puste. Po prawej stronie bierzemy
$(1-L_0/2)(A+x_1-1)$. Po lewej zastępujemy $L$ przez $L_0$
w pierwszym wierszu, a $x$ przez $x_0$ w drugim.
Wystarczy sprawdzić oba końce przedziału, gdyż po odjęciu prawej
strony dostajemy funkcję wklęsłą i funkcję liniową.
