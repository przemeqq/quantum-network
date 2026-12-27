# 036 · Wybór zachłanny od dwunastu pięciokątów

**Twierdzenie.** Wśród grafów prostych z niezgodnym rozkładem na $t\ge12$
rozłącznych krawędziowo pięciokątów zachodzi
$$
\max\kappa_{\rm P}=T=4t+\frac{(t-1)^2}{4(3t+1)}.
$$
To samo zachodzi dla grafów spójnych. Osiągalność daje
[005](../005-nieparzyste/pieciokaty.md), a przypadek $t\ge27$
obejmuje [026](../026-lokalizacja/README.md).
Dla $12\le t\le26$ sprawdzamy jednocześnie cykl niepokryty przez wybór
zachłanny i cykle, które uniemożliwiły wybór jego końców.
[Sprawdzian](sprawdz.py) korzysta z [wag](wagi.json.gz) i arytmetyki
wymiernej. Nie wymaga instalacji solvera.

## 1. Cztery przypadki

Przypuśćmy, że dla dopuszczalnej pseudometryki suma obwodów przekracza
$T$. Używamy oznaczeń z [024](../024-polowa/README.md).
Końce średnicy $D>0$ oznaczamy $P,Q$, piszemy $p=d/D$.
Punkt ma barwę bliższego końca, przy remisie zawsze $P$.
Odległości do końców w skali $p$ oznaczamy $\ell_i\le w_i$.
Kładziemy
$$
\begin{gathered}
k=1/D-1,\qquad L=3+4/(t-1),\qquad
M_z=(z+1+1/(4z))k+1/(4z),\qquad M=M_L,\\
h_i=\ell_i+w_i-1,\qquad t_i=\ell_i-h_i,\qquad m_i=\ell_i-h_i/2,\\
e_C=\sum_{ij\in E(C)}p_{ij}-4,\qquad
g_C=\sum_{i\in C}h_i-e_C,\qquad
\delta_z=M_z-\max_C e_C,\qquad\delta=\delta_L .
\end{gathered}
$$
Z [004, (1)](../004-rownosc/README.md) i [024](../024-polowa/README.md)
dla $z>2$ mamy
$$
\begin{gathered}
k<0.061,\quad M<0.351,\quad
\sum_C e_C>(t-1)M,\quad 0\le \delta<M/t,\quad 0<e_C\le M-\delta,\\
0\le(z-2)g_C\le z(M_z-e_C),\qquad
0\le h_i\le\min(\ell_i,M_z,0.313),\quad m_i\le1/2,\\
h_i\le(1+r)\ell_i/z+\delta_z/r\qquad(0<r\le(z-2)/2). \tag{1}
\end{gathered}
$$
Istotnie, $T/D=4t+(t-1)M$, a $h_i\le M_z$ wynika z testu mas
$z,z,1$ na $P,Q,i$. Ostatnia nierówność to 024 z parametrem $z$.
W §1 tamtego dowodu zachowujemy $L$ i cykl o najmniejszej stracie.
W §§2–4 zmieniamy parametr testu na $z$, więc $a=(z-2)/r\ge2$,
$(1+r)/z\ge1/a$, a zapas w §4 wynosi najwyżej $z\delta_z-(z-2)g_C$.
Cykl maksymalizujący $e_C$ jest ten sam dla każdego $z$.

Z [019](../019-piec/README.md) każdy cykl $(c,j,y,j',d)$ ma dokładnie
jedną krawędź jednobarwną $cd$. Zabraniany jest wybór S w punktach
występujących na którymkolwiek cyklu jako $j,y,j'$.
Jak w [026, §5](../026-lokalizacja/README.md) w kolejności nierosnących
$h_i$ wybieramy do S każdy dozwolony punkt bez wcześniej wybranego
sąsiada po krawędzi jednobarwnej. Jeśli każda taka krawędź ma wybrany
koniec, rozkład jest zgodny. Pozostałe punkty zachowują swoje barwy.

Niech więc $C_1$ ma niepokrytą krawędź $12$. Z [031](../031-blokady/README.md)
oba końce nie mogą mieć zakazu. Przyjmijmy, że 1 był dozwolony.
Na cyklu $C_0$ ma więc wcześniej wybranego sąsiada 0 po krawędzi
jednobarwnej. W szczególności $h_0\ge h_1$. Rozważamy cztery przypadki.

| Wariant | Powód niewybrania punktu 2 |
|---|---|
| DD | Wcześniejszy sąsiad 3 na krawędzi jednobarwnej $23$ cyklu $C_2$. Mamy $h_3\ge h_2$. Po zamianie końców 12 i ich świadków możemy przyjąć $h_1\ge h_2$. |
| DJ | Punkt 2 występuje jako $j$ na cyklu $C_2$. Kierunek cyklu wybieramy odpowiednio. |
| DY | Punkt 2 występuje jako $y$ na cyklu $C_2$. |
| DY1 | Punkt 2 występuje jako $y$ na $C_0$. To jedyna możliwa pozycja wewnętrzna na $C_0$ o barwie punktu 1. |

W pierwszych trzech wierszach cykle są różne. Inne zbieżne punkty
traktujemy jako osobne wystąpienia, dodając ich masy przy każdym teście.
W ostatnim wierszu wstawiamy formalnie $e_{C_2}=M-\delta$.
Z (1) w każdym wariancie dostajemy
$$
\mathcal C=e_{C_0}+e_{C_1}+e_{C_2}-2M-(t-3)\delta>0. \tag{2}
$$
Pokażemy sprzeczność. Dla $M\le0.226$ przyjmujemy $H=0.226$,
dla $M\ge0.226$ przyjmujemy $H=0.313$. W obu zakresach
$h_i\le H$ i $\ell_i\le U=(1+H)/2$.

## 2. Najlepszy cykl

Niech $C_*=(a,j,y,j',b)$ maksymalizuje $e_C$, a $A=m_a\ge B=m_b$.
Dla dwóch punktów tej samej barwy oznaczmy $R_{ij}=\ell_i+\ell_j-p_{ij}$.
Piszemy $R_*=R_{ab}$. Z [023, (3), (6)](../023-koszty/README.md)
dostajemy
$$
\begin{gathered}
R_*\ge 2AB-h_a h_b/2
\ge \max\{(2A-H)B,\;2AB-(M+2\delta)^2/8\},\\
g_*\ge R_*+(1-H)\ell_y+(1-U)(h_j+h_{j'}),\\
g_*\ge R_*+(1-U)(\ell_j+\ell_{j'})+h_y/2.
\end{gathered}
$$
Użyliśmy $h_b\le2B$ oraz $\sum_{i\in C_*}h_i=M-\delta+g_*\le M+2\delta$.
W teście z 004 na $C_*$ i z dodatkowymi masami $z-2$ na końcach
średnicy zmieniamy obie masy o przeciwne wartości.
Bierzemy moduł $[1/2-A-B-m_y]_+$ i znak dający nieujemną część liniową.
Jak w [023, §2](../023-koszty/README.md) jej współczynnik ma moduł
$|1-2A-2B-2m_y+2m_j+2m_{j'}|$. Dla $z\ge2.6$ dostajemy
$$
z\delta_z\ge [1/2-A-B-m_y]_+^2+(z-2)(R_*+(1-H)m_y). \tag{3}
$$

Dzielimy zakres $A$ w punktach $0,0.30,0.34,0.50$.
W pierwszych dwóch przedziałach stosujemy (3) z obiema granicami na $R_*$.
Funkcja `width` dzieli przedział co $0.001$.
Dla każdego odcinka $[a_0,a_1]$ piszemy $\beta=(z-2)(1-H)$,
$\alpha=\min(\beta,(z-2)[2a_0-H]_+)$ w pierwszej granicy,
$\alpha=\min(\beta,2(z-2)a_0)$ w drugiej. Ograniczamy od dołu
$$
[1/2-a_1-B-v]_+^2+\alpha B+\beta v
\quad(0\le B\le a_1,\ v\ge0).
$$
Przy ustalonej sumie $B+v$ najpierw zwiększamy tańsze $B$.
Minimum osiągamy dla
$B=\min(a_1,[1/2-a_1-\alpha/2]_+)$ i $v=[1/2-a_1-B-\beta/2]_+$.
Bierzemy najmniejsze z uzyskanych minimów. W drugiej granicy odejmujemy
$(z-2)H_0(M+2\delta)/8$, gdzie $H_0=7H/6$ dla $H=0.226$,
a w przeciwnym razie $H_0=0.410$. Z (1) mamy $M+2\delta\le H_0$.

### Odległości od punktu $a$

Gdy dolny koniec $A_0$ przedziału dla $A$ spełnia $2A_0>H$, bierzemy
$$
r=(z-2)\min(3(2A_0-H)/8,(1-H)/4).
$$
Dla dowolnego punktu $i$ o bliższym końcu $P_i$ mamy
$$
0\le T_i=\ell_i+p_{ai}-p_{aP_i}\le
\overline T_i=(1+r)\ell_i-zh_i+
\left(\frac zr+\frac8{3(z-2)}\right)\delta_z . \tag{4}
$$
Dolna granica to trójkąt. Dla górnej przenosimy $r$ z $P_i$ do $i$
w poprzednim teście na $C_*$ bez przesunięcia końców średnicy.
Jak w [021b, §2](../021-duze-t/mniejszy-prog.md) przyrost jest co najmniej
$r(zh_i+p_{ai}-p_{aP_i}-E)-r^2\ell_i$, gdzie zależnie od strony
$E=2\ell_b+2\ell_y+h_j+h_{j'}$ lub $E=2(\ell_j+\ell_{j'})+h_y+h_b$.
Z (1) przy masie $(z-2)/2$ mamy
$2\ell_b\le 8B/3+8\delta_z/(3(z-2))$.
Obie granice na $g_*$ i $R_*\ge(2A_0-H)B$ dają
$rE\le(z-2)g_*+8r\delta_z/(3(z-2))$. Porównanie z zapasem
$z\delta_z-(z-2)g_*$ kończy dowód (4).

Dla pary $i,d$ tej samej barwy i zakresów
$\ell_i\in[l_i,u_i],\ \ell_d\in[l_d,u_d]$ dostajemy
$$
(1-A_0+H/2)R_{id}\ge l_i(2\ell_d-\overline T_d)-u_d\overline T_i. \tag{5}
$$
Istotnie, $p_{aP_i}\le w_a\le1-A_0+H/2$, zaś Ptolemeusz daje
$p_{aP_i}R_{id}\ge\ell_i(2\ell_d-T_d)-\ell_dT_i$.
Stosujemy $0\le T_d\le2\ell_d$ z trójkąta i (4).

## 3. Pary 01, 12 i w wariancie DD także 23

Dla cyklu $(i,j,y,j',d)$ o jednobarwnej krawędzi $id$ piszemy
$R=R_{id}$, $S=h_i+h_d$, $W=\ell_i+\ell_d$.
Oznaczmy $\xi_j=p_{ij}-w_i$, $b_j=1-p_{jy}$, analogicznie dla $j',d$.
Wtedy
$$
e_C=S-R+\xi_j-b_j+\xi_{j'}-b_{j'}.
$$
Z trójkąta i [024, (3)](../024-polowa/README.md) mamy
$$
\begin{gathered}
\ell_i t_d+\ell_d t_i\le R\le 2\min(\ell_i,\ell_d),\\
\xi_j\le\min(t_i,u_i h_j-[1-2u_i]_+t_j),\\
b_j\ge t_j-\ell_j h_y+(1-2m_j)t_y
\ge t_j-Uh_y,\qquad b_j\ge(1-H)\ell_j-h_j. \tag{6}
\end{gathered}
$$
Granice na $b_j$ stosujemy też po zamianie $j,y$.
Gdy znamy górny koniec $u_j$, stosujemy również
$b_j\ge t_j-u_j h_y+[1-2u_j]_+ t_y$ i analogicznie dla $u_y$.

W dolnej granicy na $R$ zastępujemy każdy iloczyn dowolną z trzech
dolnych granic. Dla $\ell_i t_d$ są to
$$
\begin{aligned}
&l_i t_d+[l_d-H]_+(\ell_i-l_i),\\
&l_i t_d+(l_d/2)(\ell_i-l_i)-(u_i-l_i)2\delta/(L-2),\\
&u_i t_d-u_d(u_i-\ell_i).
\end{aligned}
$$
Wystarczy rozłożyć $\ell_i$ wokół $l_i$ albo $u_i$ i użyć (1),
w tym $t_d\ge\ell_d/2-2\delta/(L-2)$.

**Punkty sąsiednie.** W cyklu $C_0$ wariantu DY1 musimy zachować
punkt $y=2$. Stosujemy pełny wzór na $e_C$ i oba $b$ z (6).
W innych parach do górnej granicy na $e_C$ bierzemy
$x_j=[\xi_j-b_j]_+$ zamiast $\xi_j-b_j$ i analogicznie dla $j'$.
Gdy $x_j>0$, ograniczamy $x_j$ przez każdą granicę na $\xi_j$ z (6).
Od drugiej granicy możemy jeszcze odjąć $(1-H)\ell_j-h_j$.
Gdy $x_j=0$, w obliczeniu przyjmujemy też $h_j=\ell_j=0$.
Wszystkie powyższe nierówności pozostają prawdziwe.
W szczególnym cyklu DY1 piszemy $x_j=\xi_j$ ze znakiem i oddzielnie
odejmujemy $b_j$. Wtedy obliczenie przechowuje nieujemne
$\xi_j+\ell_j$ dzięki trójkątowi.

**Testy mas.** Niech $P$ będzie stroną $i,d$. Umieszczamy po jednej
jednostce na $i,d$ i masy $z-1-w,z+w$ na $P,Q$. Po rozwinięciu zapas
energii w skali $p$ wynosi
$$
G=(z+1/2)^2 k+1/4-zS+R-w(1-2W+S)+w^2\ge0. \tag{7}
$$
Dla $z=L$ przenosimy $r$ z $Q$ na $j$. Jeśli $j$ jest rzeczywistym
punktem, przyrost wynosi
$$
r((L-w)h_j+\xi_j+(2w-r)\ell_j-\eta),\qquad
\eta=w_d+w_j-1-p_{dj}.
$$
Stosujemy $\xi_j\ge x_j$ i jedną z dwóch granic z [024, (6)](../024-polowa/README.md),
$\eta\le h_j$ lub $\eta\le u_d h_j+H t_j$.
Przy wyzerowanym punkcie wynikowa dolna granica na przyrost wynosi
zero, więc wystarcza (7). Obie wersje stosujemy także od strony $d$.

## 4. Trzeci cykl w DJ i DY

Niech $C_2=(c,j,y,j',d)$, gdzie $j=2$ w DJ, a $y=2$ w DY.
Drugą z tych dwóch pozycji oznaczamy numerem 3. Poza nierównościami
dla $b_j,b_{j'}$ i samych punktów korzystamy z (1), podstawiając
do niego każdą z trzech dolnych granic na $g_{C_2}$,
$$
h_y+(1-U)(h_j+h_{j'})+b_j+b_{j'},\qquad
h_y/2+(1-U)(\ell_j+\ell_{j'}),\qquad
(1-H)\ell_y+(1-U)(h_j+h_{j'}).
$$
Pierwsza wynika ze wzoru na $e_{C_2}$ i (6), pozostałe z §2.

Ponadto używamy [023, §4](../023-koszty/README.md).
W teście z §3 przy $z=L,w=0$ przenosimy z $Q$ masy $u,v$ na $j,j'$
oraz z $P$ masę $w$ na $y$. Niech $r_j=u,r_{j'}=v$,
$\rho=R_{jj'}\le2\min(\ell_j,\ell_{j'})$.
W rozwinięciu w 023 możemy od razu pominąć nieujemny składnik
$(L-1-w)R_{cd}$ i użyć $\xi_i\le U h_i$. Dostajemy
$$
\begin{aligned}
M-e_{C_2}\ \ge {}&
\left(w-\frac{w(u+v)}L\right)h_y+
\frac{w(u+v-1-w)}L\ell_y-\frac{uv}L\rho\\
&+\sum_{i=j,j'}\left[
\left(r_i-\frac{r_i(1+w)}L-U(1-r_i/L)\right)h_i
+\frac{r_i(w-r_i)}L\ell_i+(1-r_i w/L)b_i
\right].
\end{aligned}
$$
Wszystkie 14 trójek w skrypcie spełnia $u+v\le2<L$ oraz $w\le1.5<L-1$.

## 5. Kontrola certyfikatów

[Skrypt](sprawdz.py) sprawdza **6731 liści w 360 drzewach**.
Jest 15 wartości $t$, cztery warianty, dwa zakresy $M$ i trzy zakresy $A$.
Testy w (1), (3) i (4) używają parametrów
$z=2.6,2.9,3.2,L,3.6,4,4.5,5,6,7,9$.
W (1) bierzemy $r/(z-2)=1/8,1/4,3/8,1/2$.
W (7) wystarcza pierwszych dziewięć wartości $z$ i
$w=-0.2,-0.1,0,0.1,0.2,0.3,0.4$.
W teście przyrostu z §3 bierzemy $w=0,0.15,0.3$ oraz
$r=0.6,1.1,1.6$ dla pierwszej granicy na $\eta$,
$r=1.35,1.65$ dla drugiej.

Wszystkie formy mają 35 współrzędnych. Indeksy liczymy od zera.

| Indeksy | Zawartość |
|---|---|
| 0–7 | $h_0,\ldots,h_3,\ell_0,\ldots,\ell_3$ |
| 8–14, 15–21, w DD także 22–28 | Kolejno dla każdej pary $R,x_j,x_{j'},\ell_j,h_j,\ell_{j'},h_{j'}$, z opisaną w §3 zmianą dla pierwszej pary DY1 |
| w DJ i DY 22–26 | $h_{j'},\ell_{j'},b_j,b_{j'},\rho/2$ |
| w DY1 22–23 | $b_j,b_{j'}$ pierwszego cyklu |
| 29–31 | $e_{C_2},e_{C_1},e_{C_0}$, w DY1 pierwszy składnik zastąpiony wprost przez $M-\delta$ |
| 32–34 | $\delta,k,1$ |

Nieużywane współrzędne możemy wyzerować. Każda poza ostatnią należy
do $[0,2]$. Zakresy $\ell_0,\ldots,\ell_3$ zaczynają się od $[0,U]$.
Węzeł wewnętrzny podaje numer zakresu dzielonego w połowie i oba poddrzewa.
W liściu wskaźnik $-1$ poprzedza listę par (indeks nierówności, waga).
Skrypt odtwarza wszystkie lewe strony $B_i\le0$, najpierw niezależne
od podziałów, następnie zależne od bieżących zakresów.
Od $10^{11}\mathcal C$ odejmuje $\sum_i w_iB_i$, sprawdzając dodatniość
całkowitych wag $w_i$. Otrzymuje górną granicę na $10^{11}\mathcal C$.

Dla wynikowej formy sumuje stałą i podwojone dodatnie współczynniki
zmiennych. Gdy to nie wystarcza, powtarza rachunek po podstawieniu
$x=M-x'$ dla współrzędnych
$0,3,29,31$ w DD, $0,29,31$ w DJ i DY, $0,31$ w DY1.
Są to wyłącznie wysokości i wartości $e_C$, więc z (1)
$x'\in[0,2]$. Każdy liść daje $\mathcal C\le0$.
Przeczy to (2) i kończy dowód.
