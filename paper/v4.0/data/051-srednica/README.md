# 051 · Cykl dowolnej nieparzystej długości przy średnicy od 15/16

Niech $d$ będzie dopuszczalną pseudometryką z [045](../045-wzor/README.md),
$D=\max d=1-s^2$, $0\le s\le1/4$. Dla każdego cyklu nieparzystego
o długości $m$ i obwodzie $Y_C$ mamy

$$
\boxed{\displaystyle e=\frac{Y_C}{D}-(m-1)\le H=\frac{s}{1-s}.}
$$

Równoważnie $Y_C\le(m-2)D+1+s$. Granicę osiąga
[konstrukcja trzech punktów](../002-cykl/README.md).
W [004, (1)](../004-rownosc/README.md) wybór $z=1/(2s)$ daje tę granicę
przy $m\le2z+1$. Poniżej usuwamy ograniczenie długości. Przypadek $s=0$
wynika z 004 przez przejście z $z$ do nieskończoności.
Zakładamy $s>0$, $m\ge5$, gdyż trójkąt obejmuje 004.

## 1. Krawędź jednobarwna

W skali $p=d/D$ wybierzmy $p_{PQ}=1$. Niech $\ell_i,w_i$ będą mniejszą
i większą odległością od $P,Q$, $h_i=\ell_i+w_i-1$, $t_i=1-w_i$.
Kolorujemy według bliższego końca, z remisami na rzecz $P$.
Z trójkąta i [005, (6)](../005-nieparzyste/README.md) wynika
$$
0\le h_i\le\min(H,2s\sqrt{\ell_i}),\qquad
\ell_i=h_i+t_i\le(1+H)/2\le2/3.
$$
Masy jednostkowe na $P,Q,i,j$ dają
$$
h_i+h_j\le4s^2/D+1-p_{ij},\qquad
4s^2/D=4H^2/(1+2H)\le4/15. \tag{1}
$$
Masy w nakładających się punktach zawsze dodajemy.

Na krawędzi jednobarwnej Ptolemeusz daje
$p_{ij}\le\ell_i w_j+w_i\ell_j\le(1+(h_i+h_j)/2)^2/2$,
bo $(w_i-\ell_i)(w_j-\ell_j)\ge0$. Stąd $p_{ij}<(2+H)/3$.
Istotnie, dla $H\le1/5$ wystarcza $(1+H)^2/2<(2+H)/3$.
Dla $1/5\le H\le1/3$ założenie odwrotne i (1) wymagałyby
$$
(2+H)/3\le\frac12\left(1+\frac{2H^2}{1+2H}+\frac{1-H}{6}\right)^2.
$$
Prawa strona jest wypukła i na obu końcach mniejsza od lewej.
Trzy krawędzie jednobarwne kosztują więc ponad $1-H$ w sumie strat
$1-p_{ij}$. Ponieważ ich liczba jest nieparzysta, przy $e>H$ pozostaje
dokładnie jedna taka krawędź $ab$.

## 2. Dwie krawędzie po każdej stronie

Niech $P$ oznacza koniec wskazany przez barwę $a,b$. W razie potrzeby
zamieniamy nazwy $P,Q$ już po kolorowaniu, bez zmiany rozstrzygnięć
remisów. Piszemy
$X=\ell_a\ge Y=\ell_b$ i $R=X+Y-p_{ab}$. Z Ptolemeusza
$R\ge Yt_a+Xt_b$. Niech $z=1/(2s)\ge2$.
Nadajmy masy $z-1,z,1,1$ punktom $P,Q,a,b$. W skali $p$ energia
$\sum_{i<j}u_i u_j p_{ij}$ wynosi $z(z+1)+z(h_a+h_b)-R$.
Test mas ogranicza ją przez $(z+1/2)^2/D=z(z+1)+zH$. W szczególności
$$
h_a+h_b\le1/3+R/2. \tag{2}
$$

Na ścieżce po usunięciu $ab$ rozważmy od obu końców dwie pierwsze
krawędzie $iJ,JJ'$ dla $i=a,b$. Są to cztery różne krawędzie.
Przy danym $i$ piszemy $x=\ell_i$, $y$ dla drugiej z liczb $X,Y$
oraz $h=h_J$, $t=t_J$, $\xi=p_{iJ}-w_i$, $\beta=1-p_{JJ'}$.
Średnica i Ptolemeusz dają
$$
\xi\le t_i,\qquad
\xi\le xh-(w_i-x)t\le xh-[1-2x]_+t. \tag{3}
$$
Tu $[u]_+=\max(u,0)$. Używamy tylko stron z $\xi>\beta$.
Na pozostałych podstawiamy w dalszych wzorach $h=t=\xi=\beta=0$,
co zwiększa lub zachowuje oszacowanie obwodu. Zatem
$$
e\le h_a+h_b-R+\sum_{i=a,b}(\xi_i-\beta_i),\qquad
NR\ge Y[X+Y-1/3]_+ +(X-Y)\xi_b,\qquad N=1+Y/2. \tag{4}
$$
Druga nierówność wynika z $R\ge Y(t_a+t_b)+(X-Y)t_b$,
$t_b\ge\xi_b$ i $t_a+t_b\ge\max(0,X+Y-1/3-R/2)$ na mocy (2).

## 3. Ograniczenia przy sąsiedzie

Na obu stronach trójka $(h,t,\beta)$ należy do wielościanu
$$
\begin{gathered}
0\le h\le1/3,\quad t\ge0,\quad 0\le\beta\le2h/3,\\
h+3t/2\le4/15+5\beta/2,\qquad
3t\le h+4\beta,\qquad t\le1/45+25\beta/11.
\end{gathered}\tag{5}
$$
Sprawdźmy stronę z $\xi>\beta$. Pierwszy wiersz wynika z (3).
Dla $L=h+t$, $h'=h_{J'}$, $t'=t_{J'}$ mamy z Ptolemeusza i (1)
$$
t-\beta\le Lh'-(w_J-L)t'\le Lh',\qquad h+h'\le4/15+\beta.
$$
Ponieważ $L\le2/3$, otrzymujemy pierwszą nierówność drugiego wiersza.
Jeżeli $L\le1/3$, to $w_J-L\ge L$, a $\ell_{J'}\ge4(h')^2$,
więc $t-\beta\le L(h'-t')\le L(2h'-4(h')^2)\le L/4$.
Jeżeli $L>1/3$, to $h+\beta\ge(1-h')L\ge2L/3$ i $\beta\le2h/3$
dają $h>2/15$. Stąd $h'\le4/15-h/3<1/4$ i znów $t-\beta\le L/4$.
To dowodzi drugiej nierówności. Wreszcie
$$
(11/15+h)t\le h(4/15-h)+(1+L)\beta.
$$
Wystarczy $45h(4/15-h)\le11/15+h$ i $(1+L)/(11/15+h)\le25/11$.

## 4. Przeniesienie mas

Ustalmy $\tau=3/2$ dla $X+Y\le3/4$, a $\tau=13/10$ w przeciwnym razie.
Na każdej używanej stronie przenosimy z $Q$ do $J$ masę $r=\tau x$.
Łącznie przenosimy najwyżej $2\le z$. Dla drugiej strony piszemy
$q=\tau y$, nawet gdy nie jest używana.

Niech $G$ będzie zmianą energii testu z §2. Wykażemy
$$
G\ge\sum_{i=a,b}r\left[
(z-r-q)h-(r+q/2)t-(1-q/2)y(h+t)+(1+q/2)\xi
\right]. \tag{6}
$$
Przy $i=a$ piszmy $K_{bJ}=w_b+w_J-1-p_{bJ}$.
Z Ptolemeusza $p_{bJ}\ge w_b w_J-y\ell_J$ dostajemy
$K_{bJ}\le y\ell_J$. Zmiana od samego przeniesienia do $J$ wynosi
$r(zh+\xi-K_{bJ})-r^2\ell_J$. Dla $i=b$ stosujemy symetryczny wzór.
Jeżeli obie strony są używane, oznaczmy drugiego sąsiada przez $U$.
Wyraz mieszany to $-rq(\ell_J+\ell_U-p_{JU})$. Z trójkąta
$p_{JU}\ge p_{aJ}-p_{aU}$ mamy
$$
\ell_J+\ell_U-p_{JU}\le\ell_J+h_U-\xi_a-K_{aU}.
$$
Uśrednijmy tę granicę i analogiczną z $b$. Po zebraniu składników
współczynnik przy $K_{bJ}$ wynosi $-r(1-q/2)\le0$.
Podstawiamy $K_{bJ}\le y(h+t)$ i analogicznie po drugiej stronie.
To daje (6). Przy jednej używanej stronie dostajemy najpierw (6)
z $q=0$. Zwiększenie $q$ nie poprawia prawej strony, bo
$-2h-t+y(h+t)+\xi\le0$ z (3). Nieużywana strona wnosi zero.

## 5. Sprawdzenie wielomianów

Test mas po przeniesieniu i (4) dają
$$
z(e-H)\le z\sum_i(\xi_i-\beta_i)-(z-1)R-G. \tag{7}
$$
Po wstawieniu (6) prawa strona maleje słabo ze wzrostem $z$ przy
ustalonych pozostałych danych, gdyż $\xi\le xh\le rh$.
Wstawiamy $z=2$, mnożymy przez $N$ i korzystamy z (4).
Dla strony $a$ połóżmy $M=0$, a dla strony $b$ połóżmy $M=X-Y$.
Współczynnik przy $\xi$ wynosi
$$
T=N(2-r(1+q/2))-M\ge0.
$$
Dla strony $b$ wystarcza $2-9Y/4-(X-Y)\ge1/2$, a dla $a$ mamy
$r,q\le1$. Możemy użyć górnego ograniczenia (3). Oznaczmy
$$
\begin{aligned}
A&=Tx-Nr\big(2-r-q-(1-q/2)y\big),\\
B&=Nr\big(r+q/2+(1-q/2)y\big)-T[1-2x]_+,\\
F_i&=Ah+Bt-2N\beta.
\end{aligned}\tag{8}
$$
Do dowodu $e\le H$ wystarczy więc
$$
F_a+F_b\le Y[X+Y-1/3]_+ . \tag{9}
$$

[Skrypt](sprawdz.py) sprawdza (9) na ułamkach zwykłych.
Dla ustalonych $X,Y$ wystarczy dziewięć wierzchołków ograniczonego
wielościanu (5) po każdej stronie, bo (8) jest liniowe w $(h,t,\beta)$.
Skrypt wyznacza je z wszystkich trójek liniowo niezależnych równań ścian.
Obszar $0\le Y\le X\le2/3$ tniemy prostymi $X=1/2$, $Y=1/2$,
$X+Y=1/3$ i $X+Y=3/4$. Otrzymane wielokąty dzielimy na trójkąty.
Na każdym z nich różnica prawej i lewej strony (9) jest wielomianem
$f$ stopnia najwyżej czwartego. Na prostej zmiany $\tau$ sprawdzamy
obie wartości z odpowiednich stron.

Dla wierzchołków trójkąta $P_1,P_2,P_3$ używamy współrzędnych
barycentrycznych i wielomianu jednorodnego
$g(u)=m^4 f(\sum_j u_jP_j/m)$, gdzie $m=\sum_j u_j$, $g(0)=0$.
Dla $\alpha\in\mathbb N^3$ o sumie 4 skrypt sprawdza
$$
\sum_{0\le v\le\alpha}(-1)^{\sum_j v_j}
\left(\prod_j\binom{\alpha_j}{v_j}\right)g(v)\ge0.
$$
To różnica skończona rzędu $\alpha$ w zerze. Z jednomianów stopnia
czwartego zostaje tylko $u^\alpha$ z mnożnikiem $\prod_j\alpha_j!$.
Wszystkie współczynniki $g$ są zatem nieujemne, co daje (9) na całym
trójkącie. Test obejmuje 10 trójkątów, 81 par wierzchołków
i 15 współczynników na każdą parę.

Uruchom `python -B paper/v4.0/data/051-srednica/sprawdz.py`.
