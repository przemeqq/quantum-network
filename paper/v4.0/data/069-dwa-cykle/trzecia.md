# Dłuższy zakres dla trójkąta

Stosujemy [oznaczenia i wzór (5) z 069](README.md#4-trójkąt-i-cykl-o-długich-bokach).
Nie korzystamy z warunków (4).

**Twierdzenie.** Dla $k=1$ zachodzi H55, gdy $x\le1/3$
i każda krawędź drugiego cyklu ma $\tau\le1/3$.

Jak w 069, wystarczy na każdej krawędzi $uv$ wykazać
$$
\sum_i (L_i)_+\le 2x\tau+
 \sum_i(c_i(u)z_i(v)+c_i(v)z_i(u)), \tag{6}
$$
gdzie w tej notatce $L_i=w_i(u)+w_i(v)=2\tau-p_j-p_k$
dla $\{i,j,k\}=\{1,2,3\}$. Piszemy $d=1-\tau$,
$f_i=d(a_i,b_u)$, $g_i=d(a_i,b_v)$, $p_i=f_i+g_i-d\ge0$.
Z oszacowania na $C_*$ w 069, które nie wymaga (4), mamy
$$
P=\sum_i p_i\ge1-x+\tau+x\tau/3.
$$

## 1. Dwa lub trzy dodatnie wyrazy

Przy trzech dodatnich wyrazach mamy
$\sum_i L_i=6\tau-2P\le4\tau-2+2x\le0$, więc ten przypadek odpada.

Niech $L_1,L_2>0$ i $L_3\le0$. Przypuśćmy, że $L_1+L_2>2x\tau$.
Wtedy $P+p_3<(4-2x)\tau$, skąd
$$
p_3<(3-7x/3)\tau-1+x\le 2x/9\le 2/27.
$$
Połóżmy $s=f_1+f_2-1$, $t=g_1+g_2-1$, $e=\eta_3$.
Z trójkąta $s,t\ge-e$. Ponieważ $L_1+L_2=2(\tau-p_3)-s-t$,
mamy $s+t<2(1-x)\tau$. W szczególności oba wyrazy są mniejsze
niż $2(1-x)\tau+e$. Dodajmy Ptolemeusza dla boków 13 i 23.
$$
(2-x+e)d\le g_3(1+s)+f_3(1+t)
\le(d+p_3)(1+2(1-x)\tau+e).
$$
Stąd
$$
4/27\le (1-x)d(1-2\tau)
\le p_3(1+2(1-x)\tau+e)\le 2p_3<4/27,
$$
sprzeczność. Zatem wystarcza sam wyraz $2x\tau$.

## 2. Jeden dodatni wyraz

Niech $L=L_3>0$, więc $x>0$. Zamieniając 1 i 2, zapewnijmy
$f_1+g_2\le f_2+g_1$. Używamy zmiennych z 069,
$$
p=f_1,\quad q=g_2,\quad a=1-f_2,\quad b=1-g_1,\quad
A=a+b,\quad M=p+q.
$$
Mamy $L=A-M$ oraz $M\le2-A$. Oszacowanie dwóch wyrazów
z końca 069 przed użyciem $A\le1-x$ daje
$$
c_1(v)z_1(u)+c_2(u)z_2(v)\ge (1-x)A-AM.
$$
Korzysta ono tylko z trójkątów. Przy zaprzeczeniu (6)
otrzymujemy więc
$$
M<A-2x\tau,\qquad (1-A)M<x(A-2\tau). \tag{7}
$$
Ponieważ $A-2\tau\le M$ z $L\le2\tau$, drugi warunek
wyklucza $A\le1-x$.

Z Ptolemeusza
$$
(1-x)(1-\tau)\le f_1g_2+f_2g_1
\le U(A,M)=\frac{(2-A)^2+M^2}{4}. \tag{8}
$$
Wykażemy sprzeczność z (7). Połóżmy $A_0=1-x+2x\tau<1$.

* Dla $1-x<A\le A_0$ podstawmy w $U$ zamiast $M$
  większą wartość $x(A-2\tau)/(1-A)$.
  Jest nieujemna, rosnąca i wypukła na $[1-x,A_0]$,
  bo $1-x\ge2\tau$ oraz $1-2\tau>0$.
  Kwadrat tej funkcji też jest wypukły. Wystarczą więc
  oba końce przedziału. Wartości podstawienia to
  $1-x-2\tau$ i $1-x$.
* Dla $A_0\le A\le1+x\tau$ podstawmy $A-2x\tau$.
  Funkcja $U(A,A-2x\tau)$ maleje w tym przedziale.
  Jej wartość przy $A_0$ to znów $U(A_0,1-x)$.
* Dla $A\ge1+x\tau$ mamy $U(A,M)\le(2-A)^2/2$.
  Ta funkcja maleje do $A=2$ i przy $1+x\tau$
  zgadza się z poprzednią.

Pozostają dwa porównania, w których $b_0=1-2x-x^2\ge2/9$.
$$
\begin{aligned}
(1-x)(1-\tau)-U(1-x,1-x-2\tau)
 &= b_0/2-\tau^2\ge0,\\
(1-x)(1-\tau)-U(A_0,1-x)
 &= b_0(1/2-\tau)-x^2\tau^2\ge2/81.
\end{aligned}
$$
Pierwsze podstawienie było ścisłe, a drugi zapas jest dodatni.
To przeczy (8), więc zachodzi (6). Brak dodatnich wyrazów
w (6) nie wymaga oszacowań.
