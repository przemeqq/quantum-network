# Test połowy dostępnej masy od pięciu pięciokątów

**Twierdzenie.** Przy założeniach i oznaczeniach
[024](../024-polowa/README.md) wystarczy $t\ge5$. Dla każdego $Z>2$
i każdego punktu $x$ mamy
$$
h_x\le\frac{1+r}{Z}\ell_x+\frac{\delta_Z}r,\qquad
0<r\le\frac{Z-2}{2},\qquad \delta_Z=M_Z-e_C,
$$
gdzie $C$ jest cyklem o największej wartości $e_C$.
To rozszerzenie dotyczy lematu o przeniesieniu masy.
Nie jest potrzebne do [dowodu 036](README.md) dla $t\ge12$.

## 1. Lepsze granice dla cyklu $C$

Zachowujemy oznaczenia z 024, w szczególności $C=(c,j,y,k,d)$,
$m_c\ge m_d$, $X=\ell_c$, $Y=\ell_d$, $S=X+Y$,
$V=\ell_j+\ell_k$, $g=g_C$. Niech $\kappa=1/D-1$, $e=e_C$.
Ponieważ $L\le4$, z [019, §1](../019-piec/README.md)
i porównania ze średnim obwodem mamy
$$
0\le\kappa<3/37,\qquad
e>4\kappa+\frac{1+\kappa}{L(L+1)}
\ge e_0=\frac{1+81\kappa}{20}.
$$
Dla $z>2$ bierzemy test [004, (1)](../004-rownosc/README.md).
Wtedy
$$
g\le\frac{z(M_z-e)}{z-2}\le
G_z=\frac{(z+1/2)^2\kappa+1/4-ze_0}{z-2}.
$$
Stosując kolejno $z=3$ i $z=2.53$, dostajemy
$$
g\le G_3<0.109,\qquad e+2g\le e_0+2G_{2.53}<0.519. \tag{1}
$$
W drugiej granicy współczynnik przy $e$ jest ujemny.
Obie prawe strony są afiniczne w $\kappa$.

W tabeli mamy $h_i\le H$, $\ell_i\le U=(1+H)/2$,
$G_z\le G$ i $HG/(1-G)\le\alpha$. Do pierwszej granicy wystarcza
$h_i\le s/(1-s)$ z 024 oraz $s^2=\kappa/(1+\kappa)$.

| Przedział $\kappa$ | $z$ | $H$ | $G$ | $\alpha$ |
|---|---:|---:|---:|---:|
| $[0,0.075]$ | 3 | 0.360 | 0.109 | 0.045 |
| $[0.075,0.078]$ | 2.4 | 0.368 | 0.081 | 0.033 |
| $[0.078,0.080]$ | 2.25 | 0.375 | 0.068 | 0.028 |
| $[0.080,3/37]$ | 2.15 | 0.378 | 0.054 | 0.022 |

W szczególności $U\le0.689$. Jak w 024 mamy
$g\ge R+(1-H)\ell_y$, $g\ge R+h_y/2+(1-U)V$ oraz
$g\ge h_y$. Stąd $V<0.351$. Dla $B=b_j+b_k$ otrzymujemy
$$
h_c+h_d+V\le e+g-(1-V)h_y+B\le e+2g<0.519. \tag{2}
$$
Zatem $S\le1$. Inaczej $m=\min(X,Y)>1-U$ i
$R\ge m(S-h_c-h_d)>0.311\cdot0.481>g$.

## 2. Punkt $x$ po stronie $P$

Zachowujemy oznaczenia $\eta_i$ z (6) w 024.
Jak w §2 tamtego dowodu wystarczy $R+2\ell_y+\eta_j+\eta_k\le2g$.

Najpierw rozpatrzmy punkt $k$. Mamy
$$
2m_d^2+(1-H)\ell_y\le g+H^2/2<0.181.
$$
Wynika to z $R\ge2m_cm_d-h_ch_d/2$ i $m_c\ge m_d$.
Stąd $m_d<0.301$ oraz przez dopełnienie kwadratu
$$
2m_d+2\ell_y\le0.622/4+0.362/0.622<0.738.
$$
Zatem $2Y+2\ell_y+\ell_x<0.738+0.378+0.689<2$ oraz $4m_d+h_x<2$.
Jak w 024 dostajemy $2(h_k-z_k+b_k)-\eta_k\ge2t_y$.

Pozostaje dowieść $2z_j+\eta_j\le2h_j+2b_j$.
Przy $2X+\ell_x\le2-\alpha$ używamy jak w 024
$$
2z_j+\eta_j\le (2X+\ell_x)h_j+h_xt_j,\qquad
(1-G)t_j\le b_j+G h_j .
$$
Teza wynika z wyboru $\alpha$ oraz $H/(1-G)<2$.

Niech więc $2X+\ell_x>2-\alpha$.
Wtedy $X>(2-\alpha-U)/2>1/2$.
W (7) z [036](README.md) stosujemy $z=3,w=0$ do pary $c,x$.
Ponieważ $h_c+h_x\ge2(X+\ell_x)-2$, otrzymujemy
$$
\begin{aligned}
p_{cx}&\le X+\ell_x-3(h_c+h_x)+0.25+12.25\kappa\\
&\le 5X-3.75+5\alpha+12.25\kappa\le 1.175 X.
\end{aligned}
$$
Ostatni krok w każdym wierszu tabeli wymaga tylko
$3.825U-3.75+5\alpha+12.25\kappa\le0$.
Ptolemeusz na $Q,x,c,j$ daje $w_x p_{cj}\le w_c p_{xj}+\ell_jp_{cx}$,
czyli
$$
w_c\eta_j+w_x z_j\le p_{cx}h_j+(p_{cx}-w_c)t_j .
$$
Ponieważ $w_c\ge X>1/2$, mamy $2-w_x/w_c\ge0$.
Korzystamy z $z_j\le Xh_j$ oraz $p_{cx}\le1.175X\le1.175w_c$.
Dostajemy
$$
\begin{aligned}
2z_j+\eta_j
&\le(2X+1.175-w_x)h_j+0.175t_j\\
&\le\left(4U-2+\alpha+1.175+\frac{0.175G}{1-G}\right)h_j
+\frac{0.175}{1-G}b_j.
\end{aligned}
$$
W drugim wierszu użyliśmy $w_x\ge\ell_x>2-2U-\alpha$.
Oba współczynniki są mniejsze od 2 w każdym wierszu tabeli.

## 3. Punkt $x$ po stronie $Q$

Dowód z 024 do wzoru (8) włącznie przechodzi bez zmian, bo $V<1/2$.
Przy $S\le1/2$ także zakończenie pozostaje bez zmian.
Przy $S>1/2$ wystarczy $R\ge mV$ dla $m=\min(X,Y)$,
chyba że $m\ge2S-1$. W tym ostatnim przypadku oba wyrazy
$F(w)\le w(2S-1-w)/S$ już są niedodatnie.

Jeżeli $h_c+h_d+V\le S$, mamy $R\ge m(S-h_c-h_d)\ge mV$.
W przeciwnym razie z (1) i (2) mamy
$$
S<0.519,\qquad
g-B\le e+2g-(h_c+h_d+V)<0.019 .
$$
Z (2)–(3) w 024 dostajemy $g-B\ge h_y+(1-U)(h_j+h_k)$
i $V\le h_j+h_k+B+h_yV$. Ponieważ $V<1$, wynika stąd
$$
V\le g+\frac U{1-U}(g-B)<0.152 .
$$
W pozostałym przypadku $m<2S-1$. Niech $i$ będzie tym z punktów $c,d$, dla którego
$\ell_i=S-m>1-S>0.481$.
Stosujemy [030](../030-male-t/README.md) przy $Z=3$ i $r=0.4$.
Wobec $3\delta_3\le G_3<0.109$ mamy
$$
t_i\ge\frac8{15}\ell_i-\delta_3/0.4
> \frac8{15}\cdot0.481-0.109/1.2>0.152.
$$
W konsekwencji $R\ge mt_i\ge mV$.

To domyka oszacowanie zmiany wiersza w obu przypadkach.
Test masy i zmianę parametru z §4 w 024 stosujemy już bez zmian.
[Sprawdzian](sprawdz_dziewiec.py) kontroluje wszystkie granice liczbowe
na ułamkach.
