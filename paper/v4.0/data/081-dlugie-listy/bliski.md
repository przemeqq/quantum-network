# Wzmocnienie dwóch wierszy i krótsza redukcja H55

Stosujemy oznaczenia z [obu długich list](README.md).
Poniższy argument zastępuje §§4–6 tamtego dowodu.

**Wyniki.**

1. Jeżeli $k\ge10$, $l\ge50$, to $F(A,B)\ge0$. Warunek jest symetryczny.
2. Jeśli gdziekolwiek istnieje kontrprzykład, to istnieje taki, który
   po zamianie list ma $k\le l$ i należy do jednego z zakresów
   $k=1$ dowolne $l$, $k=2$ i $l\le18$, $k=3$ i $l\le7$ lub
   $4\le k\le l\le5$.
3. Jeżeli $k\ge2$ i szukamy kontrprzykładu z tą ustaloną pierwszą listą,
   skracanie drugiej listy nigdy nie musi wychodzić poza $l\le18$.

## 1. Odległość do najbliższej pozycji

Niech $h=\min_i f_i$, gdzie $f_i=d(a_i,P)$ oraz $z_i=d(a_i,Q)$.
Jak poprzednio $d(P,Q)=1-\tau$, $r_i=d(a_i,a_{i+1})$, $X=\sum r_i$.
Wtedy
$$
\boxed{g_A(P,Q)=\sum_i(f_i+z_i)-X-1+2k\tau
\ge (k-1)h+(k-2)\tau .} \tag{10}
$$

Numerujemy listę tak, by $f_0=h$. Połóżmy $\beta_i=1-z_i$ oraz
$\alpha_i=f_i-h\ge0$. Na boku $ij$ o długości $r$ piszemy
$$
D_{ij}=f_i+f_j-h(\beta_i+\beta_j)-r+\tau,\quad
E_{ij}=(1-h)(z_i+z_j)+h-r .
$$
Z Ptolemeusza $(1-\tau)r\le f_i z_j+f_j z_i$, a z trójkąta
$z_i+z_j\ge r$. Zatem
$$
D_{ij}\ge\alpha_i\beta_j+\alpha_j\beta_i\ge0,\qquad
E_{ij}\ge\max\{0,(1-h)(1-\beta_i-\beta_j)\}.
$$
Sumujemy $D$ po bokach z parzystym początkiem $0,2,\ldots,2k$,
a $E$ po pozostałych. Na pozycji 0 występują dwa wyrazy $D$.
Wynik wynosi
$$
U=g_A-(k-1)(h+\tau)+(1-2h)\beta_0.
$$
Wystarczy $U\ge(1-2h)\beta_0-\tau$.
Z trójkąta $\beta_i\le f_i+\tau$. Jeżeli $h\ge1/2$, wystarcza $U\ge0$.
Gdy $h<1/2\le h+\tau$, mamy
$(1-2h)\beta_0\le (1-2h)(h+\tau)\le\tau$, więc też wystarcza $U\ge0$.

Pozostaje $c=1-2h-2\tau>0$. Przyjmijmy
$t_i=\min(c,(\beta_i-h-\tau)_+)\le\alpha_i$.
Na obu bokach $0j$ mamy $D_{0j}\ge\beta_0 t_j$.
Na pozostałych bokach z parzystym początkiem
$D_{ij}\ge\beta_0(t_i+t_j-c)$, bo przy dodatniej prawej stronie oba
$t$ są dodatnie i oba $\beta$ przekraczają $h+\tau\ge\beta_0$.
Na każdym boku z nieparzystym początkiem
$E_{ij}\ge\beta_0(c-t_i-t_j)$. Przy dodatniej prawej stronie
żaden $t$ nie osiąga $c$, więc $\beta_i+\beta_j\le2(h+\tau)+t_i+t_j$
oraz $1-h\ge\beta_0$. Po zsumowaniu wszystkie $t$ się redukują,
a stałe dają $U\ge\beta_0 c\ge(1-2h)\beta_0-\tau$, gdyż $2\beta_0\le1$.

## 2. Trzy pozycje i usuwanie pary

Weźmy kolejne pozycje drugiej listy. Niech
$d_j=d(b_j,b_{j+1})=1-\tau_j$, $g_j=g_A(b_j,b_{j+1})$ oraz
$L_j=d(b_{j-1},b_{j+1})$. Stosujemy (10) przy $Q=b_j$,
zaś w miejsce wiersza $P$ bierzemy średnią wierszy $b_{j-1},b_{j+1}$.
Trójkąty i Ptolemeusz użyte w (10) są liniowe w tym wierszu,
a $2h\ge L_j$ z trójkąta. Otrzymujemy
$$
(k-1)L_j+(k-2)(\tau_{j-1}+\tau_j)\le g_{j-1}+g_j.\tag{11}
$$

Przy $l\ge2$ usuńmy pozycje $j,j+1$. Jak w poprzednim dowodzie
$e_j=d_{j-1}+d_{j+1}-d_j-d(b_{j-1},b_{j+2})$ i
$$
F(A,B)-F(A,B')=g_j-k e_j .
$$
Ptolemeusz daje
$$
(1-\tau_j)e_j\le L_j L_{j+1}
 -(\tau_j-\tau_{j-1})(\tau_j-\tau_{j+1}).
$$
Z trójkąta $e_j\le L_j+\tau_j-\tau_{j-1}$.
Dodajemy $\tau_j e_j$ i dostajemy
$$
e_j\le L_jL_{j+1}+\tau_jL_j+\tau_{j+1}(\tau_j-\tau_{j-1})
\le L_jL_{j+1}+L_j(\tau_j+\tau_{j+1}).
$$
Uśredniamy z odbiciem. Po dodaniu nieujemnego iloczynu ćwiartki sum
defektów mamy $e_j\le M_jM_{j+1}$, gdzie
$M_j=L_j+(\tau_{j-1}+\tau_j)/2$.
Z (11) dla $k\ge3$, a dla $k=2$ także z $g_j\ge2\tau_j$ z 073,
$$
M_j\le a_k(g_{j-1}+g_j),\qquad
a_2=5/4,\quad a_k=1/(k-1)\quad (k\ge3).
$$

Niech $p_j=g_{j-1}+g_j$. Jeżeli $p_j=0$, to $e_j\le0$
i $g_j=\gamma_A=0$. W przeciwnym razie, jeśli wszystkie $p_j>0$,
$$
\sum_jg_j(1/p_j+1/p_{j+1})=n,\qquad
\sum_j p_jp_{j+1}(1/p_j+1/p_{j+1})=4\sum_j g_j .
$$
Zatem dla pewnego $j$ mamy
$k e_j\le(4ka_k^2\sum_i g_i/n)g_j$.
Przy $F<0$, $k,l\ge2$ mamy $\sum_i g_i=2F+2k-2+x<2k-2+x$
oraz z 073
$$
x<1+\frac{2k-1}{4(k-1)(l-1)-1}=:X_0(k,l).
$$
Oznaczmy $\rho(k,l)=4ka_k^2(2k-2+X_0(k,l))$. Jeżeli
$2l+1\ge\rho(k,l)$, to dla pewnej pary
$$
F(A,B)-F(A,B')\ge\left(1-\rho(k,l)/(2l+1)\right)\gamma_A .\tag{12}
$$
Spadek jest nieujemny nawet przy $\gamma_A=0$.

## 3. Zakresy długości

Dla $k\ge3$ wyrażenie $\rho$ maleje w obu argumentach. Wystarczy użyć
$$
\rho(k,l)=4\frac{k}{k-1}\left(2+\frac{X_0(k,l)}{k-1}\right),\qquad
X_0(k,l)=1+\frac{2+1/(k-1)}{4(l-1)-1/(k-1)} .
$$
Bezpośrednie podstawienie daje
$$
\rho(2,19)<39,\quad\rho(3,8)<17,\quad
\rho(4,6)<13 .
$$
Stąd wyniki 2 i 3 ze wstępu. Przy $k=1$ nie używamy tej redukcji.

## 4. Zakres bezwarunkowy

W §§2–3 poprzedniego dowodu można teraz zastąpić stałą 12 przez
$C_k=\tfrac{11}2(k/(k-1))^2$ i dopuścić każde $k\ge2$ w lemacie
o rozkładzie. Dla $g=\gamma_A$ stosujemy (10), wybierając na początek
pozycję najbliższą jednemu z końców pary minimalizującej. Po ewentualnej
zamianie końców $c_0\le2h+\tau$. Wtedy
$$
W=g+c_0+\tau\le g+2h+2\tau\le
g\big(1+2/(k-1)+1/(k-1)^2\big).
$$
Ostatni krok korzysta z (10) i $\tau\le g/(2k-2)$.
Gdy $C_k g\ge1$, wystarcza uśrednienie z poprzedniego dowodu.
Inaczej $W<2/11<1/4$, więc $u_0>1/2>u_m$ i cały dowód (2)
od wzoru (3) działa bez zmian. Zliczanie współczynników wymaga
jedynie $m\ge5$. W szczególności mamy
$$
F(A,B)\ge(k-1-C_l)\gamma_B-l C_k\gamma_A .
$$

Gdyby dla $k\ge10$, $l\ge50$ zachodziło $F<0$, stosowalibyśmy
(12) aż do $l'=5$. Przy $k\ge10$, $j\ge6$ mamy
$\rho(k,j)\le\rho(10,6)<9.5$.
Dla $l'=5$ zachodzi $k-1\ge9>C_5$.
Suma spadków pokrywa całą stratę, gdyż
$$
\sum_{j=6}^{50}\left(1-\frac{9.5}{2j+1}\right)
>34>5C_{10}\ge5C_k .
$$
Pierwszą nierówność można sprawdzić na liczbach wymiernych.
To wyklucza $F<0$ i kończy dowód.
