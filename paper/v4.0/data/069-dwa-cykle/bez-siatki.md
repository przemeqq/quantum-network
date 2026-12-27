# Porównanie dwóch wyrażeń bez podziału na 400 pól

Poniższy rachunek daje [nierówności (8)](polaczenie.md#dwa-porównania)
bez sprawdzianu komputerowego. Zakładamy (7) oraz $0<x\le2/3$. Wszystkie ułamki
dziesiętne są dokładne.

Niech $t=L/2\in[0,2/5]$, $s=1-t$ i $r=1+t-A$.
Z (7) mamy $0\le r<x+t$ oraz
$$
r^2\ge\max\left\{
U(t)=\frac15+2t-t^2-\frac{6t}{5x},\quad
V(t)=\frac15+\frac85 t-t^2-\frac45 x
\right\}.
$$
Różnice lewej i prawej strony w dwóch wierszach (8) wynoszą
$$
\begin{aligned}
P(r)&=s(0{,}45-0{,}375t-x)+r(0{,}95+0{,}125t)-r^2/2,\\
Q(r)&=(s+x)r-st.
\end{aligned}
$$

## Granice dla $r$

* Gdy $x\ge3/5$, mamy $U(t)\ge1/5-t^2$
  i $V(t)\ge8t/5-t^2-1/3$. Dla $t\le1/3$ używamy pierwszej
  granicy, a od $1/3$ drugiej. W obu zakresach
  $r^2\ge4/45>0{,}295^2$.
* Gdy $x\le3/5$, funkcja $U$ maleje, a $V$ rośnie na $[0,2/5]$.
  Spotykają się dla $t_*=2x^2/(3-x)\in[0,3/10]$.
  Mamy $V(t_*)>0{,}24^2$. Istotnie, dla $u=x-7/20$
  zachodzi
  $$
  625(3-x)^2\big(V(t_*)-0{,}24^2\big)
  =\frac{12479}{1600}-\frac{96}5u+
   u^2\left(\frac{9253}2-6000u-2500u^2\right).
  $$
  Przy $-7/20\le u\le1/4$ pierwsze dwa wyrazy dają łącznie
  więcej niż 2, a nawias jest dodatni. Zatem $r>0{,}24$.

## Oba porównania

Funkcja $P$ jest wklęsła. Wystarczą wartości przy $x+t$
i przy dolnej granicy $r_0$ równej $0{,}24$ lub $0{,}295$.
Dla $r=x+t$ mamy $A=1-x$ i pierwsza prawa strona w (8)
jest zerem, a lewa jest dodatnia.
Przy $r_0\le0{,}3$ dwa ostatnie wyrazy w $P$ dają co najmniej
$0{,}8r_0$. Ponieważ $t=1-s$,
$$
s(x-0{,}45+0{,}375t)\le\frac{(x-0{,}075)^2}{1{,}5}.
$$
Dla $x\le3/5$ prawa strona jest mniejsza niż $0{,}8\cdot0{,}24$,
a dla $x\le2/3$ jest mniejsza niż $0{,}8\cdot0{,}295$.
Stąd $P(r)>0$.

W przypadku $Q$ dla $x\le1/3$ wystarczy $r\ge t$. Przy $t\le0{,}24$
to już wiemy. Od $t=0{,}24$ mamy
$V(t)\ge1/5+8\cdot0{,}24/5-0{,}24^2-4/15>(2/5)^2\ge t^2$.

Dla $x\ge1/3$ wystarczy $r\ge3t/4$, gdyż $s/(s+x)\le3/4$.
Przy $t\le3/10$ wynika to z $r>0{,}24$.
Na $[3/10,2/5]$ mamy
$$
r^2-(3t/4)^2\ge8t/5-25t^2/16-1/3>0.
$$
Ostatni wielomian jest wklęsły i dodatni na obu końcach.
