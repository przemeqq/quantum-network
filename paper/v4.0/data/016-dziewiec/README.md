# 016 · Ostra poprawka dla nieparzystych długości od 9

Niech $t\ge2$ oraz $n\ge9$ będzie nieparzyste. Ustalamy rozkład grafu
prostego na $t$ rozłącznych krawędziowo cykli długości $n$. Zgodność oznacza
wspólne kolorowanie A, B, S z jedną pozycją S na cykl i naprzemienną
ścieżką A, B po usunięciu S. Przy $x=n-2\ge7$ mamy

$$
\boxed{\displaystyle \max_{\text{rozkłady niezgodne}}\kappa_{\rm P}(G)
=T=t(n-1)+\frac{(t-1)^2}{4(tx+1)}.}
$$

Maksimum pozostaje takie samo dla grafów spójnych. Osiągalność daje
[005, §6](../005-nieparzyste/README.md). W dowodzie górnej granicy
wykorzystamy [oszacowanie obręczy z 014](../014-obrecz/README.md)
i [sprowadzenie do ścieżki z 015](../015-sciezki/README.md).
Gdy ścieżka ma długość 1, rozdzielimy koszt obu końców pomiędzy wszystkie
pozostałe cykle.

## 1. Przygotowanie

Przypuśćmy, że na niezgodnym rozkładzie suma obwodów przekracza $T$.
Stosujemy [014, §1](../014-obrecz/README.md). Przy średnicy $D=d(P,Q)$
piszemy $p_{ij}=d(i,j)/D$, $s=\sqrt{1-D}<1/x$,
$L=(tx+1)/(t-1)\ge7$. Dla obwodu $Y_C$ mamy

$$
M=\frac{(L+1)s^2+1/(4L)}D,\qquad
e_C=Y_C/D-(n-1),\qquad 0<e_C\le M,\qquad
\sum_C(M-e_C)<M. \tag{1}
$$

Barwę wyznacza bliższy koniec średnicy z ustalonym wyborem przy remisie.
Każdy cykl rozkładu ma dokładnie jedną krawędź jednobarwną. Graf złożony
z tych krawędzi jest dwudzielny według [014](../014-obrecz/README.md).
Punkt nazywamy zablokowanym, gdy na pewnym cyklu rozkładu leży poza końcami
jego krawędzi jednobarwnej. Gdyby w każdej składowej wszystkie zablokowane
punkty leżały po jednej stronie, drugiej można by nadać S.

Istnieje zatem prosta ścieżka nieparzystej długości
$f,y_1,\ldots,y_{2k},g$ złożona z krawędzi jednobarwnych, której końce
są zablokowane. Każda krawędź pochodzi z innego cyklu rozkładu. Są to
**cykle ścieżki**. Każdemu z $f,g$ przypisujemy jeden cykl, który go
blokuje. Przy cyklu $C$ zbiór przypisanych mu punktów oznaczamy przez
$F_C\subseteq\{f,g\}$. Może to być cykl ścieżki lub inny cykl.

### Oznaczenia i koszty

Niech $l_i,w_i$ oznaczają mniejszą i większą odległość od $P,Q$ w skali
$p$. Piszemy

$$
h_i=l_i+w_i-1,\qquad t_i=l_i-h_i,\qquad
m_i=l_i-h_i/2,\qquad H=1/6,\qquad u=7/12.
$$

Wówczas $0\le h_i\le\min(l_i,H)$, $m_i\le1/2$, $l_i\le u$.
Dla par tej samej barwy i różnych barw stosujemy odpowiednio

$$
\begin{aligned}
R_{ij}&=l_i+l_j-p_{ij},&
2m_i m_j-h_i h_j/2&\le R_{ij}\le 2\min(l_i,l_j),\\
K_{ij}&=w_i+w_j-1-p_{ij},&
K_{ij}&\le \min(h_i,h_j).
\end{aligned}
$$

Są to koszty par przenosin z bliższych końców średnicy do $i,j$,
zob. [012, §3](../012-krotsze/README.md). W testach mas wolno liczyć
osobno wystąpienia tego samego punktu. Wtedy $R_{ii}=2l_i$.
Dla trzech punktów tej samej barwy $R_{iJ}+R_{jJ}\le2l_J+R_{ij}$.

Po usunięciu krawędzi jednobarwnej $cd$ z cyklu $C$ zostaje naprzemienna
ścieżka. Dla $i=c,d$ niech $J$ będzie sąsiadem $i$ na tej ścieżce.
Z Ptolemeusza, jak w [014, (4)](../014-obrecz/README.md), mamy

$$
\xi_i=[p_{iJ}-w_i]_+\le l_i h_J\le H l_i,\qquad
K_{iJ}=-\xi_i-t_J\quad\text{gdy }\xi_i>0 .
$$

Zatem

$$
e_C\le h_c+h_d-R_{cd}+\xi_c+\xi_d-\mathcal B, \tag{2}
$$

gdzie $\mathcal B$ to suma strat $1-p_{ij}$ na wybranych krawędziach
poza $cd$ i dwiema sąsiednimi. Każdemu punktowi $i\in F_C$ możemy
przydzielić jedną z nich ze stratą co najmniej $t_i-Hl_i$.
Przy wybranym $J\notin F_C$ możemy dodatkowo wykorzystać stratę $b_J$
na kolejnej krawędzi po $iJ$. Wtedy

$$
b_J\ge\max(0,(1-H)t_J-Hh_J),\qquad
b_J-\alpha t_J\ge-\alpha h_J/5\quad(0\le\alpha\le5/6). \tag{3}
$$

Potrzebne krawędzie można zawsze wybrać jako różne. Po odrzuceniu skrajnych
krawędzi zostaje ścieżka na $n-2\ge7$ punktach. Kierujemy ją do punktu
poza $F_C$ i poza wszystkimi wybranymi $J$, a następnie korzystamy z krawędzi
wychodzących. Każdy $J$ jest końcem pozostałej ścieżki, więc otrzymuje
właśnie następną krawędź. Łącznie przydzielamy najwyżej cztery krawędzie.
Jeżeli $J\in F_C$, jego krawędź rozliczamy tylko raz.

### Granica dla dwóch poprawek

Dla $\lambda\ge2/3$ mamy

$$
C_{cd}=[l_c+l_d-\lambda R_{cd}/H]_+\le u. \tag{4}
$$

Istotnie, jak w [014, §6](../014-obrecz/README.md), wystarczy wstawić
górne granice $h_i/2\le\min(m_i,H/2)$ i dolną granicę na $R_{cd}$.
Dla obu zmiennych $m_c,m_d$ bierzemy $0,1/12,1/2$, bo funkcja jest
odcinkami wypukła w każdej zmiennej. Przy $\lambda=2/3$ wartości wynoszą

$$
\begin{pmatrix}
0&1/6&7/12\\
1/6&1/3&17/36\\
7/12&17/36&0
\end{pmatrix}.
$$

Jeśli jest dodatnia poprawka, wybieramy wśród sąsiadów z dodatnią
poprawką punkt $J$ o największym $h_J$. Wtedy

$$
\xi_c+\xi_d-\lambda R_{cd}\le u h_J. \tag{5}
$$

## 2. Ścieżka długości co najmniej 3

Niech $k\ge1$. Powtarzamy [test ścieżki z 015, §3](../015-sciezki/README.md).
Po jednej jednostce masy otrzymują $f,y_1,\ldots,y_{2k},g$.
Na bliższym końcu $P$ dokładamy $kL-k-2$ jednostek, a na $Q$ jeszcze
$kL$. Niech $A$ będzie dopasowaniem $y_1y_2,\ldots,y_{2k-1}y_{2k}$,
a $B$ zbiorem pozostałych krawędzi ścieżki. Przez $R_A,R_B$ oznaczamy
sumy $R_{ij}$ na tych zbiorach. Z (6)–(7) w 015, które wykorzystują
tylko trójkąty i test mas, dostajemy

$$
2\sum_i h_i-R_A-R_B+\frac{2G}{kL}\le
2kM+\gamma(l_f+l_g)-
\left(1-\frac2L\right)R_A-\left(1-\frac4{kL}\right)R_B,
\quad \gamma=\frac{2(k+1)}{kL}\le\frac47 . \tag{6}
$$

$G$ oznacza zmianę energii po dodatkowych przenosinach mas.

### Poprawki przy punktach wewnętrznych

W (6) wszystkie krawędzie wewnętrzne mają przy $R$ współczynnik
co najmniej $5/7$. Dla $B$ krawędzie wewnętrzne występują dopiero
przy $k\ge2$. Na obu krawędziach skrajnych pomijamy nieujemne
współczynniki przy $R$. Poprawki przy $f,g$ rozliczymy osobno.

Do poprawek przy punktach wewnętrznych stosujemy [014, §4–6](../014-obrecz/README.md)
z $\lambda=5/7$ i $\tau=79/50$. Przy krawędzi wewnętrznej $ij$ punkt $i$
otrzymuje współczynnik $p=l_i C_{ij}/(l_i+l_j)$ z (4), a przy skrajnej
punkt wewnętrzny otrzymuje $p=l_i$. Gdy mianownik znika, przyjmujemy zero.
Każdemu wystąpieniu z $\xi_i>0,p>0$ odpowiada przeniesienie masy
$r=\tau p$ z $Q$ do sąsiada $J$. Wystarczy pokryć $\min(\xi_i,p h_J)$
dla każdego wystąpienia, bo pozostałe części pokrywa $\lambda R_{ij}$
według [014, (7)](../014-obrecz/README.md).

Do oszacowania sumy przenosin $a$ można zamknąć listę $y_1,\ldots,y_{2k}$
przez $P$, bo $C_{Pi}=l_i$. W (11) z 014 przy $\lambda=5/7$
mamy $P_*=7/12$ oraz $T_*=26/21$, co wynika z dziewięciu wartości
jak w (4), z $19/42$ zamiast $17/36$. Wtedy

$$
a\le\tau[(2k-2)P_*+T_*]\le kL,\qquad
a_i\le\tau(p+u)\le2,
$$

gdzie $a_i$ jest sumą przenosin przy punkcie $i$.

W rachunku zmiany energii (9) z 014 wprowadzamy jedną modyfikację.
Zamiast $2k+1$ punktów mamy $2k+2$. Masa na $P$ jest mniejsza o 1.
Współczynnik $-k t_J$ w pierwszym rozwinięciu $G$ się nie zmienia, a suma
górnych granic $K_{iJ}\le h_J$ zawiera o jeden składnik więcej. Dlatego
w pierwszym współczynniku w (9) odejmujemy 1. Dostajemy

$$
G\ge\sum_J r\left[
\left(k(L-2)-1-\frac{a+a_i}2\right)h_J+
\left(1+\frac{a-a_i}2\right)\xi_i-
\left(k-1+\frac{a+a_i}2\right)t_J\right].
$$

Każdy $J$ jest po przeciwnej stronie niż $f,g$, więc dostępna jest strata
$b_J$. Z (3) wystarczą warunki (10) z 014 przy $\rho=5/6$, $\theta=1/5$
i z powyższą zmianą. Po podzieleniu przez $k$ i wstawieniu górnych granic
na masy przyjmijmy $z=1/k$,

$$
\begin{aligned}
a'&=\tau[2(1-z)P_*+zT_*],& b'&=\tau z(p+u),\\
d'&=1-z+(a'+b')/2,&
A'&=5-z-(a'+b')/2-d'/5,\qquad B'=z+(a'-b')/2 .
\end{aligned}
$$

Wystarczy $L=7$, bo wzrost $L$ poprawia oszacowania. Jak w 014
sprawdzamy końce przedziałów dla $p,z$. Tabela podaje ścisłe dolne granice.

| $z$ | $p$ | $A'$ | $\tau(A'+p B')-7/2$ | $35/6-2\tau u d'$ |
|---|---|---:|---:|---:|
| 0 | 0 | 3.69 | 2.33 | 2.29 |
| 0 | $u$ | 3.69 | 3.18 | 2.29 |
| 1 | 0 | 2.27 | .09 | 3.18 |
| 1 | $u$ | 1.72 | .19 | 2.33 |

To pokrywa wszystkie poprawki przy punktach wewnętrznych.

### Końce ścieżki

Przez $\xi_i^0$ oznaczmy poprawkę przy końcu $i=f,g$ na jego skrajnym
cyklu. Z (2) oraz (6) pozostaje do opłacenia, poza $2kM$, po jednym
składniku $q_i=\gamma l_i-h_i+\xi_i^0$ dla każdego końca. Na przypisanym
mu cyklu dodatkowa krawędź z §1 daje po odjęciu $q_i$ zapas co najmniej

$$
(1-2H-\gamma)l_i\ge(2/3-4/L)l_i .
$$

Gdy punktowi przypisano cykl ścieżki, to wystarcza. Dla każdego
przypisanego cyklu $C$ spoza ścieżki trzeba wykazać
$e_C+\sum_{F_C}q_i\le M$. Na jego krawędzi jednobarwnej $cd$ stosujemy
zwykły test z masami $L+1,L$ na bliższym i dalszym końcu średnicy.
Przenosimy po 1 z bliższego końca do $c,d$. Mamy
$LM\ge L(h_c+h_d)-R_{cd}$. Przy dodatniej poprawce wybierzmy $J$
jak w (5). Po przeniesieniu do $J$ masy $r$ z dalszego końca przybywa
co najmniej $r(L-1-r)h_J-r^2t_J$.

Jeżeli $J\notin F_C$, bierzemy $r=1$ i (3) daje ze stratą $Lb_J$
co najmniej $(L-2-1/5)h_J\ge Lu h_J$. Jeżeli $J\in F_C$, bierzemy
$r=.8$. Zapas $(2L/3-4)l_J$ pokrywa $.64t_J$, a
$.8(L-1.8)\ge Lu$. Teraz (5) z $\lambda=1-1/L$ daje wynik.
Łącznie $2k+1$ cykli ścieżki i $b$ dodatkowych cykli dają co najwyżej
$(2k+b)M$, wbrew (1).

## 3. Ścieżka długości 1

Niech $B$ będzie cyklem z krawędzią jednobarwną $fg$. Obu końcom przypisano
cykle różne od $B$. Z (2)

$$
e_B\le h_f+h_g+\xi_f^0+\xi_g^0-R_{fg}. \tag{7}
$$

Będziemy sumować testy na **wszystkich** $t-1$ pozostałych cyklach.
W każdym z nich przeniesiemy tę samą masę do $f$ i do $g$, nawet gdy
te punkty nie należą do danego cyklu. Ustalamy

$$
r=\frac2{t-1},\qquad 0<r\le2,\qquad
L=x+\frac{x+1}2 r\ge7+4r,\qquad b=1.12 .
$$

### Test dla jednego cyklu

Każdy cykl badamy osobnym wektorem mas w tej samej pseudometryce.
Nazwy $P,Q$ są lokalne. Zamiana nazw nie zmienia wcześniej wybranych
barw, także przy remisach.

Niech $cd$ będzie krawędzią jednobarwną cyklu $C\ne B$. W tym teście
$P$ oznacza bliższy koniec średnicy dla $c,d$, a $Q$ dalszy.
Zaczynamy od mas $L+1,L$ na $P,Q$, więc energia może wzrosnąć najwyżej
o $LM$. Przenosimy po 1 z $P$ do $c,d$, co daje przyrost
$L(h_c+h_d)-R_{cd}$. Następnie do obu punktów $i=f,g$ przenosimy
po $r$ z ich bliższego końca średnicy. Jeśli jest dodatnia poprawka
przy $c,d$, wybieramy $J$ z (5) i przenosimy do niego $b$ z $Q$.
Mas wystarcza, bo $L\ge7+4r$.

Rozwiniemy energię przed uwzględnieniem ostatniej przenosiny.
Koszt wzajemny przenosin do $f,g$ to $r^2R_{fg}$.
Jeżeli oba punkty są po stronie $P$, to wkład każdego z nich poza
tym kosztem wynosi

$$
Lr h_i-r(r-1)l_i-r(R_{ci}+R_{di})
\ge Lr h_i-r(1+r)l_i-rR_{cd}.
$$

Gdy są po stronie $Q$, analogiczny wkład wynosi

$$
Lr h_i-r(1+r)l_i+r h_i-r(K_{ci}+K_{di})
\ge Lr h_i-r(1+r)l_i-r h_i .
$$

Jeżeli wybrany $J$ jest równy $i$, jeden z kosztów $K$ wynosi
$-\xi-t_i$ zamiast górnej granicy $h_i$. Odzyskujemy wtedy co najmniej
$r l_i$. Zachowamy ten zapas tylko gdy $J\in F_C$.
Zatem w obu przypadkach energia wzrosła co najmniej o

$$
L(h_c+h_d)-(1+2r)R_{cd}-r^2R_{fg}
+\sum_{i=f,g}\left[Lr h_i-r(1+r)l_i-r h_i\right]
+\mathbf1_{J\in F_C}\, r l_J . \tag{8}
$$

Wzory traktują powtórzenia jako osobne wystąpienia. W szczególności
gdy $i=c$ lub $i=d$, nadal obowiązuje granica z trójkąta dla
$R_{ci}+R_{di}$. Gdy nie wybrano $J$, pomijamy wszystkie wyrazy z $J$.

### Ostatnia przenosina

Jej wkład przed kosztami z $f,g$ wynosi co najmniej
$b(L-1-b)h_J-b^2t_J$. Wynika to ze wzoru
$b(Lh_J-t_J-K_{cJ}-K_{dJ})-b^2l_J$ i dokładnej wartości jednego z $K$.
Gdy $f,g$ są po stronie $P$, koszt z nimi nie przekracza $2rbh_J$.
Gdy są po stronie $Q$, koszt jest równy
$rb(R_{fJ}+R_{gJ})\le rb(2l_J+R_{fg})$.
W obu przypadkach przyrost energii jest co najmniej

$$
b(L-1-2r-b)h_J-b(2r+b)t_J-rbR_{fg}. \tag{9}
$$

Jeżeli $J\notin F_C$, bierzemy w (2) dodatkową stratę $b_J$.
Ponieważ $b(2r+b)\le5L/6$, z (3) do sumy (9) oraz $Lb_J$
można wstawić zamiast dwóch pierwszych składników

$$
b\left[L-1-\frac65(2r+b)\right]h_J\ge Lu h_J. \tag{10}
$$

Wystarczy podstawić $L=7+4r$ i sprawdzić końce $r=0,2$ z liniowości.
Gdy $J\in F_C$, jego krawędź zużyjemy osobno. W tym przypadku zachowujemy
ujemny składnik $-b(2r+b)t_J$, a pierwszy składnik (9)
sam daje co najmniej $Lu h_J$.

Mamy $(L-1-2r)/L\ge2/3$, gdyż $L\ge7+4r$ i $r\le2$.
Wobec (5) składnik $Lu h_J$ wraz z $(L-1-2r)R_{cd}$ pokrywa
$L(\xi_c+\xi_d)$. Tak samo jest, jeśli obie poprawki są zerowe
i pomijamy przeniesienie do $J$.

### Sumowanie

Dla każdego $i\in F_C$ niech $b_i$ oznacza stratę na przydzielonej mu
krawędzi. Wstawiając (2), (8)–(10) do testu mas otrzymujemy

$$
\begin{aligned}
L(M-e_C)\ \ge{}&
\sum_{i=f,g}\big[Lr h_i-r(1+r)l_i-r h_i\big]
-r(r+b)R_{fg}\\
&+ L\sum_{i\in F_C} b_i
+\mathbf1_{J\in F_C}\big[r l_J-b(2r+b)t_J\big].
\end{aligned} \tag{11}
$$

W całej sumie koszt z $R_{fg}$ wynosi $2(r+b)R_{fg}\le LR_{fg}$,
co opłaca (7). Każdy punkt $i=f,g$ ma jeden przydział. Ponieważ
$(t-1)r=2$, po odjęciu $L(h_i+\xi_i^0)$ z (7) pozostaje dla niego
co najmniej

$$
\big[L(1-2H)-2(1+r)\big]l_i-2h_i
+\varepsilon_i\big[r l_i-b(2r+b)t_i\big], \tag{12}
$$

gdzie $\varepsilon_i=1$ wtedy i tylko wtedy, gdy $i$ był wybranym
$J$ w przypisanym mu cyklu. Użyliśmy $b_i\ge t_i-H l_i$ oraz
$\xi_i^0\le H l_i$.

Gdy $\varepsilon_i=0$, współczynnik przy $l_i$ jest co najmniej
$(8+2r)/3>2$. Gdy $\varepsilon_i=1$, wynosi po dodaniu $r$ co najmniej
$(8+5r)/3$. Ten ostatni wyraz jest większy od 2 oraz od $b(2r+b)$
dla $0\le r\le2$, co wystarczy sprawdzić w 0 i 2. Z $l_i=h_i+t_i$
otrzymujemy nieujemność (12) w obu przypadkach.

Tak więc $\sum_{C\ne B}(M-e_C)\ge e_B$. Przeczy to (1)
i kończy dowód.
