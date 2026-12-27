# 022 · Wspólny test dla dowolnego wierzchołka

Ustalmy rozkład grafu prostego na $t\ge3$ rozłącznych krawędziowo
pięciokątów i dopuszczalną pseudometrykę $d$ o średnicy $D=d(P,Q)>0$.
Niech $L=3+4/(t-1)$, $p=d/D$,
$s=\sqrt{1-D}$, $H=s/(1-s)$, $u=(1+H)/2$. Dla każdego $i$ piszemy
$l_i,w_i$ na mniejszą i większą odległość do $P,Q$ w skali $p$ oraz
$h_i=l_i+w_i-1$, $t_i=l_i-h_i=1-w_i$. Barwę określamy przez bliższy
koniec średnicy, rozstrzygając remisy w ustalony sposób. Zakładamy
przekroczenie $T$ jak w [019](../019-piec/README.md). Wówczas $0\le H<1$,
$h_i\le H$, $l_i\le u$, a każdy pięciokąt ma jedną krawędź jednobarwną.

Niech
$$
M=\frac{(L+1)s^2+1/(4L)}D,\qquad
e_C=Y_C/D-4,\qquad \delta_C=M-e_C,\qquad
\delta=\min_C\delta_C.
$$

**Lemat.** Dla dowolnego wierzchołka $x$ i dowolnego
$$
0<r\le(L-2)\frac{1-H}{4}
$$
zachodzi
$$
\boxed{\displaystyle h_x\le\frac{1+r}{L}l_x+\frac{\delta}{r}.} \tag{1}
$$
Jeżeli oba końce krawędzi jednobarwnej w cyklu realizującym $\delta$
mają barwę $x$, wystarczy $0<r\le (L-2)(1-H)/2$.

## 1. Rezerwa w pojedynczym cyklu

Wybieramy dowolny cykl $C=(c,J,y,Z,d)$, gdzie $c,d$ mają tę samą barwę.
Po ewentualnej zamianie nazw $P,Q$ mamy $c,d,y$ po stronie $P$,
a $J,Z$ po stronie $Q$. Niech
$$
B(v)=\sum_{i\in C}p_{vi},\qquad
g=B(P)+B(Q)-Y_C/D-1=\sum_{i\in C}h_i-e_C,\qquad
R=l_c+l_d-p_{cd}.
$$
Z trójkąta i definicji średnicy $h_i,t_i,R$ są nieujemne.
Dla $i=J,Z$ piszemy $b_i=1-p_{iy}$. Ptolemeusz daje
$p_{cJ}-w_c\le l_c h_J$, analogicznie dla $d,Z$, oraz
$$
b_i\ge\max(0,t_i-Hl_i,t_y-Hl_y).
$$
Suma po pięciu krawędziach daje
$$
g\ge R+h_y+\sum_{i=J,Z}((1-u)h_i+b_i). \tag{2}
$$
W szczególności $g\ge0$. Przy $b_i\ge[(1-H)l_y-h_y]_+$ mamy
$h_y+b_J+b_Z\ge(1-H)l_y$. Przy $i=J,Z$ zachowajmy
$b_i\ge[(1-h_y)l_i-h_i]_+$ z Ptolemeusza. Wtedy
$(1-u)h_i+b_i\ge (1-u)(1-h_y)l_i$.
Niech $U=l_J+l_Z$. Ponieważ $(1-u)U\le 2u(1-u)\le1/2$, z (2) wynika
$$
g\ge R+(1-u)U+\big(1-(1-u)U\big)h_y\ge R+(1-u)U+h_y/2.
$$

## 2. Zmiana wiersza

Niech $A$ będzie końcem średnicy po stronie $x$. Gdy $Lh_x\le l_x$,
(1) już zachodzi. W pozostałym przypadku wykażemy
$$
B(x)-B(A)\ge 2h_x-l_x-E,\qquad
E\le\frac4{1-H}g. \tag{3}
$$

**Przypadek $A=P$.** Suma zmian w $c,d$ wynosi co najmniej $-R$
z trójkąta $p_{xc}+p_{xd}\ge p_{cd}$. W $y$ zmiana wynosi co najmniej
$l_x-2l_y$. Dla $i=J,Z$ mamy $p_{xi}\ge w_x-l_i$, co daje zmianę
co najmniej $-t_x-h_i$. Możemy więc wziąć
$$
E=R+2l_y+h_J+h_Z\le\frac2{1-H}g
$$
na mocy (2). To daje mocniejszą część lematu.

**Przypadek $A=Q$.** W $J,Z$ zmiany wnoszą co najmniej
$2l_x-2(l_J+l_Z)$. Dla $i=c,d,y$ piszemy $\eta_i=w_i-t_x-p_{xi}$.
Trójkąty przez $P,Q$ i Ptolemeusz $p_{xi}\ge w_i w_x-l_i l_x$ dają
$$
\eta_i\le\min(h_x,h_i,l_xl_i).
$$
Zastosujmy Ptolemeusza do $c,d,P,x$ w postaci
$p_{cd}w_x\le l_c p_{xd}+l_d p_{xc}$. Po podstawieniu dostajemy
$$
l_c\eta_d+l_d\eta_c\le w_x R-l_c t_d-l_d t_c\le R .
$$
Jeśli $\eta_c+\eta_d>h_x$, obie liczby są dodatnie. Wtedy
$$
R\ge\frac{2\eta_c\eta_d}{l_x}
\ge\frac{2h_x}{l_x}(\eta_c+\eta_d-h_x)
\ge\frac2L(\eta_c+\eta_d-h_x).
$$
Druga nierówność wynika z $(h_x-\eta_c)(h_x-\eta_d)\ge0$.
Stąd w każdym przypadku $\eta_c+\eta_d\le h_x+LR/2$. Po zsumowaniu
zmian w pięciu punktach korzystamy z $2l_x-3t_x-h_x=2h_x-l_x$.
Możemy wziąć
$$
E=2(l_J+l_Z)+h_y+LR/2.
$$
Granica w (3) wynika z końcowego oszacowania w §1 i $L\le5$.

## 3. Przeniesienie masy

W [teście z 004, (1)](../004-rownosc/README.md) używamy parametru
$z=L$, masy jednostkowej na cyklu i po $L-2$ na końcach średnicy.
W skali $p$ zapas w teście wynosi
$L\delta_C-(L-2)g-\Phi/D$, gdzie $\Phi\ge0$ pochodzi z tw. 11 Wang i in.
Przenosimy $r\le L-2$ z $A$ na $x$. Wzrost energii jest równy
$$
r\big((L-2)h_x+B(x)-B(A)\big)-r^2l_x
\ge r(Lh_x-(1+r)l_x-E).
$$
Przy podanym warunku na $r$ mamy $rE\le (L-2)g$.
Stąd $L\delta_C\ge r(Lh_x-(1+r)l_x)$. Wybieramy cykl o najmniejszej
stracie. Każdy punkt można testować oddzielnie za pomocą tego samego cyklu.
W przypadku pokrywania się wystąpień masy w jednym punkcie dodajemy.
