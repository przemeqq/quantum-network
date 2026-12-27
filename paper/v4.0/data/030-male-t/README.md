# 030 · Test przeniesienia masy od czterech pięciokątów

**Twierdzenie.** Przy założeniach i oznaczeniach
[022](../022-przesuniecie/README.md), dla $t\ge4$ i dowolnego wierzchołka
$x$ mamy
$$
h_x\le\frac{1+r}{L}\ell_x+\frac{\delta}{r},
\qquad 0<r\le\frac{2(L-2)}5.
$$
Przy $t\ge12$ pozostaje mocniejszy wynik z [024](../024-polowa/README.md).
Poniższy dowód rozszerza argument z 024 na mniejsze $t$.
Wszystkie liczby dziesiętne są dokładne. [Sprawdzian](sprawdz.py)
używa ułamków.

## 1. Stałe

Zakładamy przekroczenie $T(t)$. Wybieramy cykl $C=(c,j,y,k,d)$
o stracie minimalnej $\delta$. Stosujemy oznaczenia i nierówności
(2), (3), (6) z 024. Nie zakładamy tamtych oszacowań liczbowych.
Przypomnijmy
$$
X=\ell_c,\quad Y=\ell_d,\quad S=X+Y,\quad
V=\ell_j+\ell_k,\quad R=X+Y-p_{cd},
\qquad g=R+h_y+\sum_{i=j,k}(h_i-z_i+b_i).
$$
Z [019, §1](../019-piec/README.md)
$q=1-D<1/8-1/[L(L+1)]\le17/208$, ponieważ $3<L\le13/3$.
Stąd
$$
h_i\le\frac{\sqrt q}{1-\sqrt q}<H=0.401,\qquad
\ell_i\le(1+H)/2<U=0.701,\qquad M<0.539.
$$
W ostatniej granicy zastępujemy $q$ przez $17/208$. Funkcja
$((L+1)q+1/(4L))/(1-q)$ jest wtedy rosnąca dla $L\ge3$.
Jak w [024, §1](../024-polowa/README.md) otrzymujemy
$$
g\le\frac{L\delta}{L-2}<\frac{3t+1}{t(t+3)}M<G=0.251,\qquad
g\ge R+0.299V+h_y/2.
$$
Ostatnia nierówność wynika z $g\ge R+(1-U)(1-h_y)V+h_y$
i $(1-U)V\le2(1-U)U\le1/2$. Zatem $V<0.84$.
Ponadto dla $m=\min(X,Y)$ mamy
$R\ge Yt_c+Xt_d\ge m(S-h_c-h_d)\ge2m(m-H)$.
Wynika stąd $m<0.608$.

Tak jak w 024 zakładamy $h_x>(1+r)\ell_x/L$, bo w przeciwnym razie
teza zachodzi. Niech $a=(L-2)/r\ge2.5$. Wystarczy wykazać
$$
E=2h_x-\ell_x-B(x)+B(A)\le ag,\qquad
B(v)=\sum_{i\in C}p_{vi},
$$
gdzie $A$ jest bliższym końcem średnicy dla $x$. Wtedy
[024, §4](../024-polowa/README.md) daje tezę bez zmiany rachunku.

## 2. Barwa $x$ zgodna z $c,d$

W [024, §2](../024-polowa/README.md) otrzymaliśmy
$E\le R+2\ell_y+\eta_j+\eta_k$. Piszemy
$$
u=h_y,\quad W=h_j+h_k,\quad z=\min(h_j,h_k),\quad B_0=b_j+b_k.
$$
Z $z_j\le Xh_j$, $z_k\le Yh_k$ i ograniczenia na $m$ mamy
$$
g\ge R+u+0.299W+0.093z+B_0,\qquad u\le v(W)=G-0.299W.
$$
Z (6) i (3) z 024 mamy
$\eta_i\le U h_i+Ht_i$ oraz $(1-u)t_i\le b_i+u h_i$.
Ponadto $(1-h_i)\ell_y\le u+b_i$.
Tę ostatnią nierówność sumujemy z wagą $0.58$ dla mniejszej z $h_j,h_k$
i $0.42$ dla większej. Daje to
$$
T_0=0.42W+0.16z\le H,\qquad
E\le R+\frac{2(u+0.58B_0)}{1-T_0}+UW+\frac{H(B_0+uW)}{1-u}.
$$
Współczynnik $B_0$ jest najwyżej $1.16/(1-H)+H/(1-G)<2.5$.
Mamy też
$$
\frac2{1-T_0}\le\frac2{1-0.42W}+\frac{0.32z}{(1-H)^2}
\le\frac2{1-0.42W}+0.892z.
$$
Odejmujemy $2.5g$ i korzystamy z $u\le v(W)$,
$z\ge(W-H)_+$ oraz $0.2325-0.892G>0$. Otrzymujemy
$$
E-2.5g\le v(W)\left(\frac2{1-0.42W}
+\frac{HW}{1-v(W)}-2.5\right)_+
-0.0465W-(0.2325-0.892v(W))(W-H)_+.
$$
Prawa strona jest niedodatnia na $[0,2H]$. Sprawdzamy to na 81
przedziałach długości $0.01$. Rosnący nawias z częścią dodatnią bierzemy
na prawym końcu, pozostałe czynniki na lewym. Ostatni przedział
przedłużamy do $0.81$.

## 3. Barwa $x$ przeciwna do $c,d$

Używamy [024, §3](../024-polowa/README.md) do wzoru (7) włącznie.
W tym kroku wystarcza $(1+r)/L\ge1/a$, co wynika z $a\ge2$.
Niech $b=1/\max(S,1/a)$. Zachowujemy w rachunku składnik z $h_y$.
Z $g\ge R+(1-V)h_y+V-z_j-z_k$ jak w (8) z 024 otrzymujemy
$$
E-ag\le -(a-b)R+(1-a+aV)h_y
+F(X)\ell_j+F(Y)\ell_k,\quad F(w)=2-a+(a-b)w-bw^2.
$$
Przy ustalonym $b$ możemy we współczynniku przy $h_y$ i w $F$
zastąpić $a$ przez $2.5$, bo $V<1$, $X,Y<1$. Składnik $-(a-b)R$
zachowujemy. Z §1 mamy $h_y\le2(G-0.299V)$, więc
$$
(2.5V-1.5)h_y\le5(V-0.6)_+(G-0.299V)<0.022.
$$
Jeżeli $S\le0.4$, to $2.5\le b\le a$ i $F(w)\le-0.5$. Dla $V\le0.6$
wszystkie składniki są niedodatnie. Przy $V>0.6$ składnik $-0.5V$
pokrywa $0.022$.

Dla $S\ge0.4$ mamy $b=1/S$ i
$$
R\ge R_0(S)=(S-U)_+(S-2H)_+,\qquad
V\le V_0(S)=\frac{G-R_0(S)}{0.299}.
$$
Pierwsza granica wynika z $R\ge m(S-h_c-h_d)$ i $m\ge S-U$.
Na każdym z 101 przedziałów $[s,s+0.01]$ pokrywających $[0.4,2U]$
pomijamy przypadek $V_0(s)<0$. Dla pozostałych oznaczmy $s'=s+0.01$,
$w=\min(U,(2.5s'-1)/2)$. Oba współczynniki $F$ są najwyżej
$$
f=-0.5+2.5w-w(1+w)/s',
$$
bo jest to maksimum na $[0,U]$ dla $S=s'$.
Jeżeli $f<0$ i $V\le0.6$, teza jest natychmiastowa. W pozostałych
przypadkach sprawdzian potwierdza
$$
(2.5-1/s)R_0(s)\ge0.022+
\begin{cases}
fV_0(s)&f\ge0,\\
0.6f&f<0.
\end{cases}
$$
Stąd również po tej stronie średnicy zachodzi $E\le ag$.

## 4. Inny parametr w teście mas

Dla dowolnego $Z>2$ połóżmy $M_Z=((Z+1)q+1/(4Z))/D$.
Ten sam cykl $C$ ma największy obwód przy każdym wyborze parametru.
Mamy $\delta_Z=M_Z-e_C=\delta+M_Z-M\ge0$ z [004, (1)](../004-rownosc/README.md).
Zachodzi
$$
h_x\le\frac{1+r}{Z}\ell_x+\frac{\delta_Z}{r},
\qquad 0<r\le\frac{2(Z-2)}5.
$$
Stałe w §1 nadal obliczamy dla pierwotnego $L$. Przy
$h_x>(1+r)\ell_x/Z$ bierzemy $a=(Z-2)/r$. Dowód $E\le ag$ wymaga
tylko $a\ge2.5$ i $(1+r)/Z\ge1/a$. W teście z parametrem $Z$
przenosimy $r$ z $A$ do $x$. Zapas przed przeniesieniem jest najwyżej
$Z\delta_Z-(Z-2)g$. Wzrost energii jest co najmniej
$r(Zh_x-(1+r)\ell_x)-(Z-2)g$. Porównanie daje wynik.
