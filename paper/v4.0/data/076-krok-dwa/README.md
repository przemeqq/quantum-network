# 076 · Ostra nierówność dla obwodu przy kroku dwa

## 1. Twierdzenie

Niech $w_0,\ldots,w_{m-1}$ będzie cykliczną listą punktów
pseudometryki ptolemejskiej, $m=2k+1\ge3$. Punkty mogą się powtarzać.
Oznaczmy
$$
r_i=d(w_i,w_{i+1}),\quad \ell_i=d(w_i,w_{i+2}),\quad
Y=\sum_i r_i,\quad B=\sum_i\ell_i .
$$
Wystarczy, aby $r_i\le D$ dla każdego $i$. Wówczas
$$
\boxed{\displaystyle B\ge Y-(m-3)D.}\tag{1}
$$
Nie zakładamy testu masy ani ograniczenia pozostałych odległości.
Gdy każdy bok ma długość $D$, obwód przy kroku dwa jest co najmniej
$3D$, niezależnie od liczby pozycji.

Granica jest ostra. Weźmy trzy punkty $P,Q,S$ o odległościach
$D,u,v$ odpowiednio dla $PQ,PS,QS$, gdzie $0\le u,v\le D$
i $u+v\ge D$. Na liście $S,P,Q,\ldots,P,Q$ mamy
$Y=(m-2)D+u+v$ i $B=D+u+v$. Na trzech punktach nierówność
Ptolemeusza wynika z powtórzenia punktu w każdej czwórce.

Przy $m=3$ mamy $B=Y$. Dla $m=5$ teza przy ograniczeniu
wszystkich odległości przez $D$ jest
[twierdzeniem 11 Wang i in.](https://arxiv.org/html/2611.37796v1#Thmtheorem11),
bo suma odległości po wszystkich parach wynosi $B+Y$.
Poniższy dowód dla wszystkich $m\ge5$ wykorzystuje trzy pary punktów.

## 2. Usunięcie sąsiednich defektów

Przypadek $D=0$ jest oczywisty. Dzielimy odległości przez $D$
i odtąd mamy $D=1$. Załóżmy przeciwnie
$$
\lambda=3-B>x=m-Y=\sum_i(1-r_i)\ge0. \tag{2}
$$
Na cyklu przy kroku dwa każdą parę kolejnych pozycji pierwotnej
listy łączy łuk długości $k$ kroków. W sumie tych $m$ łuków każdy
bok liczymy $k$ razy. Z trójkąta $kB\ge Y=m-x$. Wstawiając
$B=3-\lambda$ i $x<\lambda$, dostajemy $(k-1)\lambda<k-1$.
Zatem $0<\lambda<1$ i $2<B<3$.

Możemy pracować na zbiorze pozycji z odległościami przeniesionymi
z punktów. Jeżeli $r_{i-1},r_i<1$, dodajemy do wszystkich odległości
od pozycji $i$ do innych pozycji liczbę
$\min(1-r_{i-1},1-r_i)>0$. Trójkąty nadal zachodzą.
W nierówności Ptolemeusza na czterech różnych pozycjach zmiana
zapasu jest iloczynem tej liczby i zapasu z trójkąta pozostałych
trzech pozycji. Zatem nierówność nadal zachodzi.
Sumy $B,Y$ rosną o tę samą wartość. Zachowujemy (2) i $r_i\le1$,
a co najmniej jedna nowa krawędź ma długość 1.
Po skończenie wielu krokach każde $r_i<1$ ma obu sąsiadów
$r_{i-1}=r_{i+1}=1$. Oznaczenia w (2) stosujemy do otrzymanej listy.

## 3. Droga od pary do jej odwrócenia

Dla całkowitego $i$ kładziemy
$$
U_i=\begin{cases}
(w_i,w_{i+1})&i\text{ parzyste},\\
(w_{i+1},w_i)&i\text{ nieparzyste}.
\end{cases}
$$
Przy przejściu $U_i\to U_{i+1}$ jedna współrzędna pozostaje stała,
a druga pokonuje odległość $\ell_i$. Po $m$ przejściach para
zamienia się miejscami. Długość drogi mierzymy sumą odległości
na obu współrzędnych.

**Każdy ruch ma długość $\ell_i\le1-\lambda$.**
Gdy $r_i=r_{i+1}=1$, pozostała droga z $U_{i+1}$ do odwróconej
pary $U_i$ kosztuje co najmniej $r_i+r_{i+1}=2$.
Gdy $r_i=1-\delta<1$, rozpatrzmy jednocześnie oba ruchy przy $U_i$,
o długościach $\ell_{i-1}=1-a$ oraz $\ell_i=1-b$.
Z pozostałej drogi dostajemy
$$
B\ge 2-a-b+1-\delta+d(w_{i-1},w_{i+2}).
$$
Ptolemeusz daje
$$
1=r_{i-1}r_{i+1}\le(1-a)(1-b)+(1-\delta)d(w_{i-1},w_{i+2}).
$$
Ponieważ $\delta\le x<\lambda<1$, po podstawieniu mamy
$$
ab\ge\delta(a+b)+(1-\delta)(\lambda-\delta). \tag{3}
$$
Z porównania każdego pojedynczego ruchu z pozostałą drogą
wiemy też, że $\ell_{i-1},\ell_i\le B-2+\delta=1-\lambda+\delta<1$.
Zatem $0<a,b\le1$. W (3) mamy $a,b>\delta$, a następnie
$$
(a-\delta)(b-\delta)\ge\delta^2+(1-\delta)(\lambda-\delta).
$$
Ponieważ $b-\delta\le1-\delta$, dostajemy $a\ge\lambda+\delta^2/(1-\delta)$.
Analogicznie dla $b$. Dowodzi to oszacowania dla wszystkich ruchów.

## 4. Trzy pary

Na drodze długości $B$ interpolujemy liniowo długość pary
między $r_i$ a $r_{i+1}$ przy ruchu o długości $\ell_i$.
W ruchu długości zero końcowe wartości są takie same.
Otrzymujemy okresową funkcję $r(t)$ o okresie $B$.

Każdą skończoną liczbę wybranych momentów możemy zrealizować
w pseudometryce ptolemejskiej. Aby podzielić ruch z $p$ do $q$
w proporcji $\theta\in[0,1]$, wstawiamy nowy punkt $z$ i nadajemy
mu odległości do każdego dotychczasowego punktu $v$, w tym do $p,q$,
$$
d(z,v)=(1-\theta)d(p,v)+\theta d(q,v).
$$
Kładziemy $d(z,z)=0$. Każdy warunek trójkąta lub Ptolemeusza
z jednym wystąpieniem $z$ jest liniowy w tym wierszu, więc zostaje
spełniony. Przy powtórzeniu $z$ warunek jest automatyczny.
Długości obu części sumują się do długości ruchu. Odległość do
nieruchomej współrzędnej zmienia się zgodnie z żądaną interpolacją.
Kolejne punkty wstawiamy w odpowiednie części już podzielonych ruchów.

Niech $s=B/3\in(2/3,1)$. Wybieramy momenty $t,t+s,t+2s$,
gdzie $0\le t\le s$. Długości trzech par oznaczmy $A_0,A_1,A_2$,
a sumę ich defektów przez $e=3-A_0-A_1-A_2$.
Średnia wartość $e$ po $t$ wynosi
$$
\frac1s\int_0^B(1-r(v))\,dv
=\frac1{2s}\sum_i (1-r_i)(\ell_{i-1}+\ell_i)
\le\frac{1-\lambda}{s}x.
$$
Z $x<\lambda=3(1-s)$ możemy więc wybrać trzy pary spełniające
$$
e<\frac{(1-s)(s+2)}{2-s}. \tag{4}
$$
Wystarcza $3(3s-2)(2-s)\le s(s+2)$, gdyż różnica prawej
i lewej strony to $2(1-s)(6-5s)\ge0$.

## 5. Nierówność sześciokąta

Oznaczmy pary przez $(z_i,z_{i+3})$ dla $i=0,1,2$.
Po dalszym czasie $s$ trzecia para dochodzi do $(z_3,z_0)$,
bo po pełnej długości $B$ współrzędne się zamieniają.
Przy indeksach modulo 6 niech
$$
u_i=d(z_i,z_{i+1}),\quad v_i=d(z_i,z_{i+2}),\quad Q_i=v_i v_{i+3}.
$$
Trójkąty wzdłuż drogi dają $u_i+u_{i+3}\le s$.
Ptolemeusz daje cztery nierówności
$$
\begin{aligned}
Q_0&\ge A_0 A_2-u_2u_5, & Q_1&\ge A_0 A_1-u_0u_3,\\
v_0v_1&\le u_0u_2+A_0u_1, & v_3v_4&\le u_3u_5+A_0u_4 .
\end{aligned}
$$

Możemy zwiększyć $u_i$ w tych granicach tak, aby
$u_i+u_{i+3}=s$ dla każdej pary przeciwległych boków.
Osłabia to wszystkie cztery warunki.
Połóżmy $u_0=s/2+p$, $u_2=s/2+q$.
Z ostatnich dwóch nierówności i średniej arytmetycznej mamy
$$
\sqrt{Q_0Q_1}\le\frac{v_0v_1+v_3v_4}{2}
\le A_0s/2+s^2/4+pq .
$$
Z (4) mamy dla dowolnych dwóch różnych indeksów
$$
A_iA_j\ge1-e>1-\frac{(1-s)(s+2)}{2-s}
=\frac{s^2}{2-s}>\frac{s^2}4 .
$$
Z pierwszych dwóch nierówności i nierówności Cauchy'ego dla
wektorów $(\sqrt{A_0 A_1-s^2/4},p)$ i $(\sqrt{A_0 A_2-s^2/4},q)$
dostajemy
$$
\sqrt{Q_0Q_1}\ge
\sqrt{(A_0 A_1-s^2/4)(A_0 A_2-s^2/4)}+pq .
$$
Odejmujemy $pq$, podnosimy do kwadratu i dzielimy przez $A_0>0$.
Wynika stąd
$$
4(1-e)\le4A_0A_1A_2\le s^2(A_0+A_1+A_2+s)=s^2(3-e+s).
$$
Pierwszy znak korzysta z $A_i\in[0,1]$.
Po przeniesieniu składników
$$
e\ge\frac{4-3s^2-s^3}{4-s^2}=\frac{(1-s)(s+2)}{2-s},
$$
co przeczy (4). Dowód (1) jest zakończony.

## 6. Dwa cykle

Niech $X,Y$ będą obwodami dwóch list długości $2k+1,2l+1$, $k,l\ge1$,
w pseudometryce ptolemejskiej o średnicy $D$. Jeżeli wszystkie
boki drugiej listy mają długość $D$, to
$$
\boxed{\displaystyle
\sum_{i,j} d(a_i,b_j)\ge lX+kY-(2kl-k-l)D.}
$$
Po podzieleniu odległości przez $D>0$ wstawiamy (1)
do [069, wzór (1)](../069-dwa-cykle/README.md). Tam $y=0$
i wszystkie $\tau_{uv}=0$, więc $3F\ge(l-1)(B+x-3)\ge0$.
Przy $D=0$ teza jest oczywista. Pozycje list mogą się pokrywać.
Równość dla każdej pary długości dają dwie listy
$S,P,Q,\ldots,P,Q$ na trzech punktach równobocznych.
