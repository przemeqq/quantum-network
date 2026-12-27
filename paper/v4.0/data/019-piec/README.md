# 019 · Jedna krawędź jednobarwna w pięciokącie

Niech graf prosty ma ustalony rozkład na $t\ge2$ rozłącznych krawędziowo
cykli $C_5$. Załóżmy, że dla dopuszczalnej pseudometryki suma obwodów wynosi co najmniej

$$
T=4t+\frac{(t-1)^2}{4(3t+1)}.
$$

**Twierdzenie.** Wybierz dowolną parę końców średnicy $P,Q$. Nadaj każdemu
wierzchołkowi barwę bliższego końca, z ustaloną regułą dla remisów.
Każdy cykl rozkładu ma dokładnie jedną krawędź jednobarwną.
To rozszerza pierwszy wniosek z [014](../014-obrecz/README.md) na długość 5.
W [rodzinie z dwoma wspólnymi wierzchołkami](rodzina.md) ustalamy
wartość optymalną dla dowolnego $t\ge3$. [Skrypt](sprawdz.py)
sprawdza stałe z obu tekstów.

## 1. Obwód i suma odchyleń od średnicy

Niech $D=d(P,Q)$, $p_{ij}=d(i,j)/D$, $q=1-D$ oraz $s=\sqrt q$.
Z dodatniej sumy i z testu mas dla dwóch punktów mamy $0<D\le1$.
Dla ustalonego cyklu $C$ o obwodzie $Y_C$ piszemy

$$
e=Y_C/D-4,\qquad
l_i=\min(p_{Pi},p_{Qi}),\qquad w_i=\max(p_{Pi},p_{Qi}),\qquad
h_i=l_i+w_i-1,\qquad J=\sum_{i\in C}h_i.
$$

Z trójkąta mamy $h_i\ge0$. W oznaczeniach
[004, §1](../004-rownosc/README.md) mamy $g=D(J-e)$.
W (1) podstawiamy $z=4$ i korzystamy z $\Phi\ge0$.
Po rozwinięciu otrzymujemy

$$
20D+2eD+2JD\le (9/2)^2,\qquad
JD\le 10q+\tfrac18-eD. \tag{1}
$$

Niech $k=t-1$ oraz $L=(3t+1)/(t-1)=3+4/k\le7$.
Średni obwód wynosi co najmniej $T/t=4+1/[L(L+1)]\ge4+1/56$.
Dla każdego $z\ge2$ nierówność (1) z 004, z $g,\Phi\ge0$, daje

$$
Y_C\le4+\frac1{4z}-(3-z)q.
$$

Dla $z=2$ otrzymujemy $Y_C\le4+1/8-q$ dla każdego cyklu.
Porównanie ze średnim obwodem i użycie $eD=Y_C-4D$ dają

$$
q\le\frac18-\frac1{56}=\frac3{28},\qquad
e\le\frac{1/8+3q}{1-q}\le\frac12. \tag{2}
$$

## 2. Dolna granica na $eD$

W powyższej granicy na obwód wybieramy $z=1/(2s)$ dla $0<s\le1/4$
oraz $z=2$ dla $s\ge1/4$. Przy $s=0$ bierzemy granicę dla
$z\to\infty$. Otrzymujemy $Y_C\le 4+u(q)$ dla każdego cyklu, gdzie

$$
u(q)=
\begin{cases}
s-3q & \text{dla }s\le 1/4,\\
1/8-q & \text{dla }s\ge 1/4.
\end{cases}
$$

Ponieważ suma obwodów wynosi co najmniej $T=4t+k/(4L)$, obwód ustalonego
cyklu wynosi co najmniej $T-k(4+u(q))$. Stąd

$$
eD\ge4q+k\left(\frac1{4L}-u(q)\right).
$$

Dla $s\le1/4$ kładziemy $c=1/12-u(q)=3(s-1/6)^2$. Prawa strona
poprzedniej nierówności wynosi

$$
4q-\frac19-\frac43c+(k+\tfrac43)c+\frac4{27(k+\tfrac43)}
\ge
4q-\frac19-\frac43c+2\sqrt{\frac{4c}{27}}
=\frac83\max(0,s-\tfrac16).
$$

Dla $s\ge1/4$ prawa strona jest liniowa w $q$ z nachyleniem
$4+k\ge5$. W punkcie $q=1/16$ poprzedni rachunek daje co najmniej
$2/9$. Stąd $eD\ge E$, gdzie

$$
E=
\begin{cases}
0 & \text{dla }0\le s\le1/6,\\
\frac83(s-\frac16) & \text{dla }1/6\le s\le1/4,\\
5q-\frac{13}{144} & \text{dla }s\ge1/4.
\end{cases} \tag{3}
$$

## 3. Sprawdzenie granic przedziałów

Z (1) i (3) wynika

$$
JD-\frac89(eD+D/2)
\le \frac{94}{9}q-\frac{23}{72}-\frac{17}{9}E.
$$

Prawa strona jest wypukła w $s$ na każdym z przedziałów $[0,1/6]$
i $[1/6,1/4]$. W punktach $0,1/6,1/4$ wynosi kolejno
$-23/72$, $-19/648$ i $-7/81$. Dla $s\ge1/4$ jest liniowa w $q$
z nachyleniem $1$. Z (2) wynosi wtedy co najwyżej
$-7/81+3/28-1/16=-7/81+5/112<0$.
Po podzieleniu przez $D$ mamy zatem

$$
J<\tfrac89(e+\tfrac12)<1. \tag{4}
$$

## 4. Liczba krawędzi jednobarwnych

Zapiszmy $\delta_i=w_i-l_i\in[0,1]$. Dla każdej krawędzi $ij$
Ptolemeusz daje

$$
p_{ij}\le\frac{(1+h_i)(1+h_j)+\sigma_{ij}\delta_i\delta_j}{2},
$$

gdzie $\sigma_{ij}=1$ dla różnych barw i $\sigma_{ij}=-1$ dla tej samej
barwy. W przypadku remisu $\delta_i=0$, więc wzór działa dla obu wyborów.
Jeśli co najmniej trzy krawędzie są jednobarwne, suma składników
$\sigma_{ij}\delta_i\delta_j$ nie przekracza 2.

Na $C_5$ zachodzi $\sum_{ij\in C} h_i h_j\le J^2/4$. Aby to sprawdzić,
weźmy dwa niesąsiednie wierzchołki o dodatnim $h_i$. Przenieśmy ich
łączną masę do tego, którego sąsiedzi mają większą sumę mas.
Suma iloczynów nie maleje, a liczba wierzchołków o dodatniej masie spada.
Po powtórzeniu kroku dodatnia masa leży na klice o co najwyżej dwóch
wierzchołkach. Dwie masy o sumie $J$ mają iloczyn co najwyżej $J^2/4$.

Sumujemy nierówność Ptolemeusza wzdłuż cyklu i korzystamy z (4).
Otrzymujemy sprzeczność

$$
e\le J-\tfrac12+\tfrac12\sum_{ij\in C}h_i h_j
\le J-\tfrac12+\tfrac18 J^2
\le \tfrac98J-\tfrac12<e.
$$

Liczba krawędzi jednobarwnych na nieparzystym cyklu jest nieparzysta.
Skoro nie może wynosić co najmniej trzy, wynosi dokładnie jeden.

**Wzmocnienie.** Na tej krawędzi $ij$ zachodzi
$$
\delta_i+\delta_j-\delta_i\delta_j\ge\frac{19}{288D}.
$$
Rzeczywiście, w §3 wszystkie górne granice są co najwyżej $-19/648$.
Suma pięciu składników ze znakiem jest najwyżej
$2+\delta_i+\delta_j-\delta_i\delta_j$, bo dwie krawędzie wewnętrzne
mają iloczyny co najwyżej 1. Powtórzenie ostatniego rachunku daje
$e\le9J/8-1/2+(\delta_i+\delta_j-\delta_i\delta_j)/2$. Po podstawieniu
oszacowania z §3 otrzymujemy tezę.
