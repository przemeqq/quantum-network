# 028b · Obręcze długości co najmniej 5

**Twierdzenie.** Przy [założeniach z 028](README.md) nie ma obręczy
długości $2k+1$ dla $k\ge2$ i $t\ge\max(15,7k)$. Dla długości 5 i 7
wystarcza odpowiednio $t\ge15$ i $t\ge21$.

Dla $t\ge48$ wynika to już z [dowodu 023](../023-koszty/README.md).
Na obręczy wybór zachłanny zawsze zostawia niepokrytą krawędź. Inaczej
wybrane i niewybrane końce występowałyby naprzemiennie. Dalsza część
dowodu 023 po wyborze tej krawędzi nie wymaga niezgodności rozkładu.

Niech więc $15\le t\le47$. Użyjemy oznaczeń $L,s,M,\delta,H,u$ z 028.
Przyjmijmy
$$
r=(L-2)/4,\qquad d=\delta/r,\qquad
0\le d\le E,\qquad c=\frac{1-E}{1-2E}.
$$
[Skrypt](sprawdz.py) ogranicza $s$ z góry przez zaokrąglenie większego
pierwiastka równania $s-3s^2=1/[L(L+1)]$, jak w [024](../024-polowa/README.md).
Dla tej górnej granicy oblicza $H=s/(1-s)$, $u=(1+H)/2$ oraz $E=M/(tr)$,
bo $\delta<M/t$. Wszystkie podane niżej porównania stałych sprawdza na ułamkach.

## 1. Para różnych barw

Niech $x,y$ mają różne barwy, $b=1-p_{xy}$, $X=h_x$, $Y=h_y$. Wykażemy
$$
 b\ge u(\max(X,Y)-cd). \tag{1}
$$
Z [024, (1)](../024-polowa/README.md) dla masy $(L-2)/2$ wynika
$t_x\ge X-d$, $t_y\ge Y-d$. Ptolemeusz daje
$$
 b\ge t_x+t_y-t_xt_y-(X+t_x)(Y+t_y). \tag{2}
$$
Prawa strona jest niemalejąca w obu zmiennych, bo $2t_i+h_i\le1$.

**Mniejsza wysokość do $f=0.19$.** Przyjmijmy $X\ge Y$, $Y\le f$,
$X>d$. Przy $X\le d$ wystarcza $b\ge0$. W (2) wstawiamy $t_x=X-d$,
$t_y=[Y-d]_+$. Dla $Y\le d$ prawa strona maleje z $Y$, a na $[d,f]$
jest afiniczna. Dla $Y=d$ otrzymujemy
$$
 b\ge (1-2d)X-d(1-d).
$$
To wystarcza w (1), bo $1-2d\ge u$ i $(1-d)/(1-2d)\le c$.
Dla $Y=f$ wystarczy sprawdzić
$$
 X+f-5Xf+(3(X+f)-2)d-2d^2\ge u(X-cd).
$$
Różnica stron jest afiniczna w $X\in[d,H]$. Przy $X=d$ lewa strona
wynosi $(f-d)(1-2d)-d^2=f-(1+2f)d+d^2\ge f-(1+2f)E\ge0$,
a prawa strona jest niedodatnia. Przy $X=H$ różnica jest wklęsła w $d$,
więc sprawdzamy tylko $0,E$.

**Obie wysokości powyżej $f$.** Wybieramy najlepszy pięciokąt i nazwy
stron jak w 024. Niech $x$ ma barwę $P$, a $y$ barwę $Q$.
W teście z 024 przenosimy jednocześnie po $p=(L-2)/6$ jednostek masy
z $P$ do $x$ i z $Q$ do $y$. Dla $x$ używamy [024, §2](../024-polowa/README.md)
z kosztem $2g$. Dowód w tym paragrafie nie wymaga warunku na $h_x$.
Dla $y$ używamy [024, §3](../024-polowa/README.md) z kosztem $4g$.
W tym dowodzie warunek na $h_y$ służy wyłącznie do uzyskania
$h_y\ge\ell_y/4$ dla wagi $a=4$. Mamy to z $4f\ge u$.

Wzrost energii jest co najmniej
$$
 p[L(X+Y)-(1+p)(\ell_x+\ell_y)-6g]+p^2(t_x+t_y-b).
$$
Ostatni składnik wynika z $p_{xy}-p_{Py}-p_{xQ}+1=t_x+t_y-b$.
Zapas w teście wynosi najwyżej $L\delta-(L-2)g$. Ponieważ $6p=L-2$,
$$
 t_x+t_y\ge (L-1-p)(X+Y)-L\delta/p-pb .
$$
Z $b\ge t_x-H\ell_x$ i $b\ge t_y-H\ell_y$ dostajemy
$$
 b\ge\alpha(X+Y)-\beta d,\qquad
 \alpha=\frac{(1-H)(L-1-p)-H}{2+p(1-H)},\qquad
 \beta=\frac{(1-H)Lr}{p(2+p(1-H))}.
$$
Mamy $0<\alpha<u$. Wystarczy sprawdzić
$\alpha(H+f)-\beta d\ge u(H-cd)$ dla $d=0,E$. To kończy dowód (1).

## 2. Suma na obręczy

Niech $R_{ij}=\ell_i+\ell_j-p_{ij}$ dla krawędzi obręczy, $R=\sum R_{ij}$,
$S=\sum_i h_i$. Z [014, (6)](../014-obrecz/README.md) bez przenosin
mamy $2S-R\le2kM-R/2$, bo $k\ge2$ i $L\ge3$. Ten test używa tylko
trójkątów na obręczy i testu mas. Przy każdej krawędzi oznaczamy
jej sąsiadów na pięciokącie przez $J,Z$ jak w 028. Z (1) i $\ell_i\le u$
mamy $C_J\le cd\ell_i$, analogicznie dla $Z$. Wystarczy więc udowodnić
$$
 \sum_{ij}\left[cd(\ell_i+\ell_j)-R_{ij}/2\right]
 \le(t-2k-1)\delta. \tag{3}
$$
Wtedy po dodaniu pozostałych $t-2k-1$ cykli otrzymamy
$\sum_C e_C\le(t-1)M$.

Mamy $t_i\ge[\ell_i-d]_+/2$ i $R_{ij}\ge t_i\ell_j+t_j\ell_i$.
Ponieważ $d\le E$, każdy nawias w (3) jest najwyżej
$$
 d\left[c(a+b)-\frac{a[b-E]_++b[a-E]_+}{4E}\right],
 \qquad a=\ell_i,\quad b=\ell_j .
$$
Suma jest odcinkami afiniczna w każdej zmiennej. Wystarczy sprawdzić
wartości $0,E,u$. Jeśli obie wartości są małe, nawias po wyłączeniu $d$
wynosi najwyżej $2cE$. Przy dwóch $u$ jest niedodatni z $4cE\le u-E$.
Przy jednym $u$ wynosi najwyżej $cu$ z tej samej nierówności.

Na nieparzystym cyklu przynajmniej jedna krawędź ma oba końce małe
albo oba równe $u$. Suma w (3) wynosi więc najwyżej $cd(2ku+2E)$.
Skrypt sprawdza $c(2ku+2E)\le(t-2k-1)r$ dla największego
$k=\lfloor t/7\rfloor$. Dla mniejszych $k$ nierówność pozostaje w mocy.
