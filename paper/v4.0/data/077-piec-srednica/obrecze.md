# Obręcze dowolnej długości dla pięciokątów przy s ≤ 1/6

Przyjmijmy oznaczenia z [035](../035-obrecz-pelna/README.md).
Zakładamy dopuszczalną pseudometrykę. Obejmuje to nierówność
Ptolemeusza i test mas dla każdego rozkładu prawdopodobieństwa.
Niech $s\le 1/6$, $7/2\le L\le 5$, $M=M_L$.
Nie zakładamy związku $L$ z liczbą pięciokątów.
Niech $m=2k+1\ge 3$ różnych pięciokątów ma po jednej krawędzi jednobarwnej
i niech te krawędzie tworzą prostą obręcz. Wówczas
$$
\boxed{\sum_C e_C\le 2k M.}
$$

## 1. Wielkości z 035

Stosujemy 035, §§1–3, także dla $k=1$.
Nie korzystamy z progu łącznego obwodu. Zamiast tego zakładamy
$\sum_C e_C>2kM$. W 035 kładziemy $O=0$, $H=1/5$, $U=3/5$.
Oznaczmy $r=1/k$, $\beta=(1+r)/2$, $\lambda=1-2\beta/L$.
Po zsumowaniu po wierzchołkach $i$ i krawędziach $ij$ obręczy piszemy
$$
u=r\sum_i \ell_i,\quad v=r\sum_i h_i,\quad R=r\sum_{ij}R_{ij}.
$$
Dla każdego z dwóch wystąpień sąsiada $J$ na pięciokącie
$(i,J,y,Z,j)$ piszemy $\xi=p_{iJ}-w_i$, $b_J=1-p_{Jy}$,
$C_J=[\xi-b_J]_+$. Wzory (1)–(3) z 035 dają
$$
d_0=L(M-v)+\beta R,\quad
d=d_0-\frac r2\sum_i\sigma_i\ge0,\quad
r\sum_J C_J>2d_0/L+\lambda R,\quad
u\le \frac12+\frac v2+\frac54 R.                             \tag{1}
$$
Tutaj $\sigma_i\ge0$ to nadwyżka w wierszu od $i$ z 035, §2.
Przy $k=1$ jest ona równa zero. Pierwszą granicę w (3) z 035
stosujemy także dla $k=1$, bo w jej dowodzie przy braku jedynek
wystarcza $3H\le1$.

Z $g_C\ge R_{ij}$ oraz $(L-2)g_C\le L(M-e_C)$ dostajemy
$$
R\le rLM/(L-2)\le r/2,\qquad M\le (L+1+9/L)/35.
$$
Ostatni rachunek sprowadza się do $L^2+L+9\le35(L-2)/2$,
co wystarczy sprawdzić w końcach zakresu $L$.
W teście z 035, §2 dla $z=3$ mamy $M_3\le1/5$, skąd
$$
v\le 1/5+\beta R/3,\quad u\le 3/5+(5/4+\beta/6)R.
$$
Wystarczą następujące zakresy.

| $k$ | $r$ | górna granica $v$ | górna granica $u$ | $\mu$ |
|---|---|---|---|---|
| 1 | 1 | $2/5$ | $131/100$ | 0 |
| 2 | $1/2$ | $3/10$ | $19/20$ | 0 |
| $\ge 3$ | $[0,1/3]$ | $1/4$ | $3/5+7r/10$ | $3/4$ |

## 2. Jedno wystąpienie

Niech $C_J>0$, $l=\ell_i$, $w=w_i$, $z=t_J/\ell_J$,
$\xi/\ell_J=l-wz-e$ z $e\ge0$ jak w 035. Obie długości $l,\ell_J$
są dodatnie. Oznaczmy $E=1/9$. Wykażemy
$$
 b_J\ge[t_J-E\ell_J]_+ .                                      \tag{2}
$$
Wstępnie wystarcza $b_J\ge[t_J-H\ell_J]_+$ z 035, skąd
$z\le(l+H)/(1+w)\le 1/2$, bo $w\ge l$ i $l\le3/5$.
Gdy $\ell_J\le 1/3$, (2) wynika z 017, §2, z $s_0=1/6$.
Gdy $\ell_J>1/3$, mamy $h_J\ge\ell_J/2$. Wtedy druga granica
z 017, §2 daje przy dodatniej poprawce
$$
\frac{p_{Jy}-w_J}{\ell_J}\le
\frac{9/35-3h_J+\ell_J}{2+\ell_J}
\le\frac{9/35-\ell_J/2}{2+\ell_J}< E .
$$
Stąd w obu przypadkach
$$
 C_J/\ell_J\le l-wz-e-[z-E]_+,\qquad
 0\le z\le Z=(l+E)/(1+w)\le 4/9,\qquad \ell_J\le E/(1-z)^2\le9/25 .
$$
Ostatni krok wynika z $h_J\le 2s\sqrt{\ell_J}$.
Ponieważ $w\ge l$, otrzymujemy też $C_J\le l/8$.
Istotnie $[l(1-z)-[z-E]_+]/(1-z)^2$ przyjmuje maksimum dla $z=E$.
Wystarczy pomnożyć przez $E$.

## 3. Jedna waga dla dwóch granic

Oznaczmy
$$
 T=(L+7/2)/2-u+\mathbf 1_{k=1} l,\qquad
 D_*=L+1-u+v,\quad W=2+r-u+v.
$$
Pokażemy
$$
 C_J\le \frac{4l}{T^2}d+\frac{\sigma_i}{2L}.                 \tag{3}
$$
Dla $C_J=0$ jest to automatyczne.
W (5) z 035 stosujemy $a=2l/T$, $f=4l/T^2$, więc $a^2/f=l$.
Dolne granice na $F$ w (6), (7) z 035 łączymy z wagami
$1-\mu w,\mu w$. Otrzymujemy
$$
 F\ge L-u+2lr(1-\mu w)+\mu[(2-u+v)l-u(1-w)]
       -D_* z-[r+\mu(W-rw)]e-\mu\sigma_i .
$$
Mamy $a[r+\mu(W-rw)]\le1$ oraz $a\mu\ell_J\le1/(2L)$.
Dla $k=1,2$ wystarczy $T\ge 7/2-131/100$.
Dla $k\ge3$ w pierwszym warunku wystarcza $T\ge8/3$,
$W-rw\le2+1/6+1/4$. Drugi wynika z
$4L(3/5)(3/4)(9/25)\le (L+7/2)/2-5/6$, co sprawdzamy na końcach.
Zatem do (3) wystarczy
$$
 c-D_* z + \frac T{2l}\big(wz+[z-E]_+\big)\ge0,\quad
 c=L-u-T+2lr(1-\mu w)+\mu[(2-u+v)l-u(1-w)] .              \tag{4}
$$
Współczynnik przy $L$ po lewej wynosi co najmniej $1/2-z>0$.
Wystarczy $L=7/2$. Z odcinkowej afiniczności w $z$ wystarczą $0,E,Z$.
Wolno sprawdzić $E$ również gdy $E>Z$.

Dla $z=0$ mamy $c\ge0$. Przy $k=1$ jest to $l$, przy $k=2$
także $l$, a dla $k\ge3$ korzystamy z $1-w\le l$ oraz $u\le5/6$.
W pozostałych przypadkach po przemnożeniu przez $2l$ lub $1+w$
warunki mają postać
$$
 2l(c-D_*E)+TwE\ge0,\qquad (1+w)(c+T/2)-D_*(l+E)\ge0.       \tag{5}
$$
Gdy $Z<E$, drugi test jest wystarczający dzięki $[Z-E]_+\ge Z-E$.
W obu wystarcza $w=\max(l,1-l)$. Istotnie, przed mnożeniem pochodna
w $w$ dla $k\le2$ jest nieujemna. Dla $k\ge3$ w pierwszym teście
jej iloczyn przez $2l$ jest co najmniej
$-l^2+3lu/2+(7/2-u)/9$, co jest dodatnie w $l=0,3/5$,
a pomiędzy nimi wystarcza wklęsłość. W drugim teście pochodna przed
mnożeniem jest co najmniej $-l/2+D_*(l+E)/(1+w)^2\ge0$.

Po tych zmianach (5) jest afiniczne w $(u,v,r)$ w każdym wierszu tabeli.
W trzecim wystarczą końce $r=0,1/3$, bo górna granica $u$ jest
afiniczna w $r$. Przy ustalonych końcach zostają wielomiany stopnia
co najwyżej 3 w $l$. Sprawdzian dla przedziałów $[a,b]$ o końcach
$0,1/4,1/2,3/5$ stosuje $l=(a+bX)/(1+X)$.
Po pomnożeniu przez $(1+X)^3$ wszystkie współczynniki są nieujemne.
To dowodzi (3).

## 4. Suma

Oznaczmy $A=d_0/L$, $\theta=2/3$ dla $k=1$ i $\theta=1$ poza tym.
Z (3) oraz (1) dostajemy
$$
 \frac r2\sum_J C_J\le
 P d/L+(d_0-d)/L,\qquad
 P=\frac{4Lu}{((L+7/2)/2-\theta u)^2}.
$$
Przy $k=1$ stosujemy tu wklęsłość $l/(b+l)^2$ dla
$b=(L+7/2)/2-u\ge 7/2-131/100$ i $l\le3/5$ do trzech wierzchołków.
Każdy wierzchołek liczymy dwukrotnie. Lewa strona jest też najwyżej
$u/8$. Zatem
$$
 \frac r2\sum_J C_J-A
 \le \frac18\left[u-\frac{(7/2-\theta u)^2}{14}\right]_+ .  \tag{6}
$$
Dla $P\le1$ wystarcza pierwsza granica. Przy $P>1$ stosujemy
$\min(PA,u/8)-A\le (u/8)(1-1/P)$ i monotoniczność $P$ w $L$.

Dla $k\ge2$ nawias w (6) przy $u=3/5$ jest ujemny.
Powyżej $3/5$ stosujemy styczną w $3/5$ i
$u-3/5\le(11/8)R$. Wystarczy
$(1+29/70)(11/8)/8<2/7\le\lambda/2$.
Dla $k=1$ stosujemy styczną w tym samym punkcie do funkcji
$u-(7/2-2u/3)^2/14$. Przy $3/5\le u\le131/100$ zachodzi
$$
 \frac18\left(u-\frac{(31/10)^2}{14}+
 \frac{31}{105}(u-3/5)\right)\le \frac3{14}\frac{12}{17}(u-3/5)
 \le \lambda R/2 .
$$
Pierwszą nierówność sprawdzamy na końcach, drugą daje (1) i granica $v$.
Dla mniejszych $u$ prawa strona (6) znika.
W obu przypadkach otrzymaliśmy sprzeczność z (1).
