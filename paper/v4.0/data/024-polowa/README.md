# 024 · Test połowy dostępnej masy

Ustalmy rozkład grafu prostego na $t\ge12$ rozłącznych krawędziowo
pięciokątów. Jak w [022](../022-przesuniecie/README.md) zakładamy, że
w dopuszczalnej pseudometryce suma obwodów przekracza
$T=4t+(t-1)^2/[4(3t+1)]$. Niech $D=d(P,Q)$ będzie średnicą,
$p=d/D$, $s=\sqrt{1-D}$, $L=3+4/(t-1)$. Przyjmijmy
$$
M=\frac{(L+1)s^2+1/(4L)}{D},\quad
e_C=Y_C/D-4,\qquad \delta=\min_C (M-e_C).
$$
Barwy określa bliższy koniec średnicy z ustaloną regułą dla remisów.
Niech $\ell_i,w_i$ oznaczają mniejszą i większą odległość do $P,Q$
w skali $p$. Piszemy $h_i=\ell_i+w_i-1$, $t_i=1-w_i=\ell_i-h_i$,
$m_i=\ell_i-h_i/2=(1+\ell_i-w_i)/2\in[0,1/2]$.

**Twierdzenie.** Dla dowolnego wierzchołka $x$ zachodzi
$$
\boxed{\displaystyle
h_x\le \frac{1+r}{L}\ell_x+\frac{\delta}{r}
\quad\text{dla każdego }0<r\le\frac{L-2}{2}.} \tag{1}
$$
W szczególności $h_x\le\ell_x/2+2\delta/(L-2)$. W porównaniu
z [022](../022-przesuniecie/README.md), gdzie $t\ge3$ i górna granica
wynosi $(L-2)(1-H)/4$, zakres $r$ rośnie ponad dwukrotnie.
To lemat o wszystkich wierzchołkach. Sam nie rozstrzyga wzoru dla $t=12$.

## 1. Cykl o najmniejszej stracie

Wybieramy $C$ o $M-e_C=\delta$. Według [019](../019-piec/README.md)
każdy pięciokąt ma jedną krawędź jednobarwną. Piszemy
$C=(c,j,y,k,d)$, gdzie $c,y,d$ mają barwę $P$, a $j,k$ barwę $Q$.
W razie potrzeby zamieniamy nazwy stron po ustaleniu barw.
Możemy przyjąć $m_c\ge m_d$. Niech
$$
\begin{gathered}
X=\ell_c,\quad Y=\ell_d,\quad S=X+Y,\quad
V=\ell_j+\ell_k,\quad R=X+Y-p_{cd},\\
z_j=p_{cj}-w_c,\quad z_k=p_{dk}-w_d,\quad
b_i=1-p_{iy}\quad(i=j,k),\\
g=\sum_{v\in C}h_v-e_C
= R+h_y+\sum_{i=j,k}(h_i-z_i+b_i).
\end{gathered} \tag{2}
$$
Zachowujemy znak $z_i$. Z Ptolemeusza, jak w [023, (3)](../023-koszty/README.md),
przy $a(j)=c$, $a(k)=d$ mamy
$$
\begin{split}
R&\ge Yt_c+Xt_d=2m_cm_d-h_ch_d/2,\\
z_i&\le \ell_{a(i)} h_i-(1-2m_{a(i)})t_i,\\
b_i&\ge\max(0,t_i-h_y\ell_i,t_y-h_i\ell_y).
\end{split} \tag{3}
$$
Wszystkie składniki sumy w (2) są nieujemne.

Z [019, §2](../019-piec/README.md) i $3<L\le37/11$ mamy
$s<1/4$ i $s-3s^2>1/[L(L+1)]$. Stąd $s<0.238$. Użyjemy stałych
$$
0\le h_i\le \frac{s}{1-s}<H=0.313,\qquad
\ell_i\le(1+H)/2<U=0.657,\qquad M<0.351 .
$$
Pierwsza granica wynika z testu trzech punktów z 005, (6).
Z [021, (1)–(2)](../021-duze-t/README.md) otrzymujemy
$$
0\le\delta<M/t,\qquad
0\le g\le L\delta/(L-2)<\frac{3t+1}{t(t+3)}M<G=0.073 .
$$
Ułamek maleje dla $t\ge12$. Z (2)–(3) mamy
$g\ge R+(1-H)\ell_y$, a także
$g\ge R+h_y+(1-U)(1-h_y)V\ge R+h_y/2+(1-U)V$,
bo $(1-U)V\le2U(1-U)\le1/2$. W szczególności
$$
\ell_y<0.107,\quad V<0.213,\quad
m_d^2\le (G+H^2/2)/2<1/16,\quad Y<0.407.
$$
Ponadto
$$
h_c+h_d+V
=e_C+g-h_y+t_j+t_k
\le M+g-(1-V)h_y+b_j+b_k
\le M+2g<1/2. \tag{4}
$$
Mamy $S\le1$. W przeciwnym razie $\min(X,Y)>1-U$ i (3)–(4)
dają $R\ge\min(X,Y)(S-h_c-h_d)>(1-U)/2>G$.

## 2. Zmiana wiersza po stronie krawędzi jednobarwnej

Niech $B(v)=\sum_{i\in C}p_{vi}$, a $A$ będzie końcem średnicy
o barwie $x$. Przy $h_x\le(1+r)\ell_x/L$ teza już zachodzi.
Zakładamy nierówność przeciwną i oznaczamy $a=(L-2)/r\ge2$.
Pokażemy
$$
B(x)-B(A)\ge 2h_x-\ell_x-ag . \tag{5}
$$
Dla punktu $i$ o barwie przeciwnej do $x$ kładziemy
$\eta_i=w_i-t_x-p_{xi}$. Jak w [022, §2](../022-przesuniecie/README.md)
z trójkąta i $p_{xi}\ge w_i w_x-\ell_i\ell_x$ mamy
$$
\eta_i\le \min(h_x,h_i,\ell_xh_i+h_xt_i)
\le \ell_x\ell_i. \tag{6}
$$

Niech $A=P$. W punktach $c,d$ razem zmiana wiersza wynosi co najmniej
$-R$, w $y$ co najmniej $\ell_x-2\ell_y$, w $j,k$ dokładnie
$-t_x-\eta_i$ na punkt. Wystarczy zatem
$R+2\ell_y+\eta_j+\eta_k\le2g$.

Przy $j$ mamy z (3), (6) i $(1-h_y)t_j\le b_j+h_y h_j$
$$
\begin{aligned}
2(h_j-z_j+b_j)-\eta_j
&\ge (2-2X-\ell_x)h_j+2b_j-h_xt_j\\
&\ge (2-3U-HG/(1-G))h_j+(2-H/(1-G))b_j\ge0.
\end{aligned}
$$
Przy $k$ zachowujemy składnik z $t_k$ w (3) i używamy
$b_k\ge t_y-h_k\ell_y$. Otrzymujemy
$$
2(h_k-z_k+b_k)-\eta_k-2t_y
\ge(2-2Y-\ell_x-2\ell_y)h_k+(2-4m_d-h_x)t_k\ge0.
$$
Po dodaniu z (2) otrzymujemy żądane oszacowanie.

## 3. Zmiana wiersza po drugiej stronie

Niech $A=Q$, $R_{xi}=\ell_x+\ell_i-p_{xi}$ dla $i=j,k$.
Wtedy $B(x)-B(Q)=2h_x-\ell_x-E$, gdzie
$$
E=R_{xj}+R_{xk}+\eta_c+\eta_d-h_x+\eta_y .
$$
Dla $i=j,k$ trójkąt daje jednocześnie
$$
R_{xi}\le2\ell_i,\qquad
R_{xi}+\eta_{a(i)}\le \ell_i+h_x-z_i.
$$
Druga nierówność to $p_{xi}\ge p_{a(i)i}-p_{a(i)x}$.
Z Ptolemeusza $p_{cd}w_x\le Yp_{cx}+Xp_{dx}$ mamy
$$
Y\eta_c+X\eta_d\le w_xR-Yt_c-Xt_d\le R.
$$

**Wybór wag.** Niech $b=1/\max(S,1/a)$, $\lambda_i=b\ell_{a(i)}$.
Łączymy obie granice na $R_{xi}$, dając drugiej wagę $\lambda_i$.
Z (6) mamy $\eta_y\le h_y$ oraz
$$
\begin{aligned}
E &\le h_y+\sum_{i=j,k}\big((2-\lambda_i)\ell_i-\lambda_i z_i\big)
+b(Y\eta_c+X\eta_d)+(1-bS)(\eta_c+\eta_d-h_x)\\
&\le h_y+\sum_{i=j,k}\big((2-\lambda_i)\ell_i-\lambda_i z_i\big)+bR .
\end{aligned} \tag{7}
$$
Istotnie, gdy $bS<1$, to $S<1/a$ i
$\eta_c+\eta_d\le S\ell_x\le h_x$, bo
$h_x>(1+r)\ell_x/L$ oraz $(1+r)/L\ge1/a$.
Ostatnia nierówność jest równoważna $2r\le L-2$.

Z (2)–(3) mamy $g\ge R+(1-V)h_y+V-z_j-z_k$.
Po odjęciu $ag$ od (7) człon z $h_y$ jest niedodatni, bo $V<1/2$.
Używamy $z_i\le\ell_{a(i)}\ell_i$ z (3), otrzymując
$$
E-ag\le -(a-b)R+\sum_{i=j,k}F(\ell_{a(i)})\ell_i,
\qquad F(w)=2-a+(a-b)w-bw^2. \tag{8}
$$
Gdy $S\le1/2$, mamy $b\ge2$, więc $F(w)\le(2-a)(1-w)\le0$.
Gdy $S>1/2$, mamy $b=1/S$. Ponieważ $w\le1$,
$F(w)$ maleje z $a$. Dla $w=X$ lub $Y$ mamy zatem
$$
F(w)\le\frac{w(2S-1-w)}S\le \frac{2S-1}{S}\min(X,Y).
$$
Druga nierówność jest oczywista dla mniejszej z $X,Y$. Dla większej
wystarczy przy dodatnim liczniku użyć $w\le2S-1$ oraz
$2S-1-w\le S-w$, bo $S\le1$. Z (4) wynika
$R\ge\min(X,Y)(S-h_c-h_d)\ge\min(X,Y)V$.
Podstawienie do (8) daje $E\le ag$. To dowodzi (5) w obu przypadkach.

## 4. Test masy

Przenosimy $r$ z $A$ na $x$ w teście [022, §3](../022-przesuniecie/README.md).
Z (5) wzrost energii jest co najmniej
$r(Lh_x-(1+r)\ell_x)-(L-2)g$. Zapas wynosi co najwyżej
$L\delta-(L-2)g$. To daje (1), także przy $\delta=0$.
Wszystkie rachunki dopuszczają wielokrotne wystąpienia punktów.
[Skrypt](sprawdz.py) sprawdza na ułamkach stałe i oba zakresy wag.

**Zmiana parametru.** Przy $t\ge12$ wybierzmy dowolne $Z>2$ oraz
$0<r\le(Z-2)/2$. Zachowujemy cykl i wszystkie stałe wyznaczone dla
oryginalnego $L$ w §1. Zamiast $M$ w samym teście masy bierzemy
$M_Z=((Z+1)s^2+1/(4Z))/D$, a zamiast $\delta$ bierzemy
$\delta_Z=\delta+M_Z-M\ge0$. Przy $h_x>(1+r)\ell_x/Z$ dowód (5)
działa z $a=(Z-2)/r\ge2$, gdyż $(1+r)/Z\ge1/a$. Zapas wynosi najwyżej
$Z\delta_Z-(Z-2)g$. Porównanie ze wzrostem energii jak w §4 daje
$h_x\le(1+r)\ell_x/Z+\delta_Z/r$. W pozostałym przypadku wystarcza
nieujemność $\delta_Z$.
