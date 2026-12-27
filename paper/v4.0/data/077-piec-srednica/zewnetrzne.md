# Nieparzyste ścieżki dowolnej długości od pięciu z blokadami na pozycjach j

Korzystamy z dowodu dla [blokad środkowych](wewnetrzne.md).
Niech $s\le1/7$, $7/2\le L\le5$, $M=M_L$.
Niech $2k+1\ge5$ różnych pięciokątów ma po jednej krawędzi jednobarwnej,
a krawędzie te tworzą prostą ścieżkę o końcach $f,g$.
Każdemu z końców $f,g$ przypisujemy po jednym wystąpieniu na pozycji
$j,y,j'$ pięciokąta $(c,j,y,j',d)$ o jedynej krawędzi
jednobarwnej $cd$. Świadek może należeć do ścieżki lub być dodatkowym
pięciokątem. Oba wystąpienia mogą pochodzić z tego samego
pięciokąta, wtedy leżą na $j,j'$ z racji wspólnej barwy końców.
Przy $b$ różnych cyklach zewnętrznych wśród świadków
dla sumy po wybranych $2k+1+b$ pięciokątach zachodzi
$$
 \boxed{\sum_C e_C\le(2k+b)M.}
$$

## 1. Wielkości do rozliczenia

Przypuśćmy, że granica została przekroczona. Mamy po wszystkich cyklach
$$
 \sum g_C\le LM/(L-2)\le7/18 .
$$
Druga granica wynika z $M\le (L+1+49/(4L))/48$ na końcach
zakresu $L$ przez wypukłość po usunięciu mianowników.

W §§1–3 używamy $H=1/6$, $U=7/12$, $E=4/49$, $L_0=7/2$.
Jak w 017, §2 dla przeciwnych barw, gdy $z=h_i/\ell_i$,
$$
 p_{iJ}-w_i\le\eta(z)\ell_i,\qquad
 \eta(z)=\begin{cases}H&z<17/50,\\ E&z\ge17/50.\end{cases}
$$
Istotnie, przy $\ell_i>1/3$, $z\ge17/50$ i dodatniej poprawce
wystarcza $(9/48-0.02\ell_i)/(2+\ell_i)\le E$.
Przy $\ell_i=0$ przyjmujemy $z=0$.

Dla wystąpienia $i$ na pozycji $j$ lub $j'$ w cyklu oznaczmy
$$
 \ell=\ell_i,\quad X_i=\ell_i+t_i,\quad
 G(z)=(1-U)z+[1-z-\eta(z)]_+,\quad
 D(z)=1-z+z^2/E .
$$
Wkład do $g_C$ to co najmniej $G(z)\ell$ z §1 dowodu dla blokad
środkowych, gdyż $b_i=1-p_{iy}\ge[t_i-\eta(z)\ell]_+$.
Ponadto $\ell D(z)\le1$ z $h_i^2\le E\ell_i w_i$.
Dla $n=2,3$ przyjmijmy
$$
 a_2=5/4,\quad a_3=3/2,\quad o_2=1/20,\quad o_3=21/200,\qquad
 A_n(z)=\min\left(a_n,\frac n2[L_0(z-o_n/2)-1]_+\right).
$$
Potrzebujemy
$$
 2-z\le3G(z),\qquad A_n(z)/a_n-G(z)\le 0.09D(z).             \tag{1}
$$
Sprawdzian bada te nierówności kwadratowe na odcinkach afiniczności
$G,A_n$. W szczególności suma $X_j+X_{j'}$ jest najwyżej $7/6$
na każdym cyklu.

## 2. Jeden cykl z blokadą na pozycji j albo j′

Definiujemy
$$
 Z(z)=\max\left(0,\max_{n=2,3}
 \left\{\min(1,z+\eta(z))-2A_n(z)
     \left(z-\frac{1+A_n(z)/n}{L_0}\right)+o_n A_n(z)\right\}\right).
$$
Udowodnimy dla $C=(c,j,y,j',d)$
$$
 M-e_C\ge \sum_{i=j,j'}\ell_i Z(h_i/\ell_i).                \tag{2}
$$
Pozwoli to rozliczyć także obu świadków na jednym cyklu. Przy jednym
pominiemy drugi, nieujemny składnik.

Piszemy $x=\ell_c$, $x'=\ell_d$, $R=R_{cd}$, $h=h_y$.
Dla strony $i=j$ oznaczamy $b_i=1-p_{iy}$, $\xi_i=p_{ci}-w_c$,
a dla $i=j'$ analogicznie z $d$. Wtedy
$$
 e_C=h_c+h_d-R+\sum_{i=j,j'}(\xi_i-b_i).
$$
Na bliższym końcu średnicy dla $c,d$ umieszczamy masę $L+1$,
na dalszym $L$. Przenosimy z pierwszego po jednostce do $c,d$
oraz $q=6/5$ do $y$. Ponadto w pierwszym teście przenosimy z drugiego
końca masę $t$ do $j$, w drugim masę $t'$ do $j'$.
Dla $i=j$ stosujemy $0\le t\le49/24$, dla $i=j'$ tę samą granicę.
Łączymy testy z wagami $p,1-p$.

Wzrost energii po pierwszych dwóch jednostkach to $L(h_c+h_d)-R$.
Z 049, §3 lub z rozwinięcia iloczynów, przeniesienie do $y$
daje poza kosztami z $i$ co najmniej
$q(Lh-(1+q)\ell_y-R)$, bo $R_{cy}+R_{dy}\le2\ell_y+R$.
Przeniesienie do $i=j$ wnosi poza kosztem z $y$ co najmniej
$$
 t(Lh_i+\xi_i-x'\ell_i-t\ell_i),
$$
bo $K_{di}\le x'\ell_i$. Koszt z $y$ to dokładnie
$qt K_{iy}=qt(b_i-t_i-t_y)$ w oznaczeniach z 049.
Dla $j'$ zamieniamy $x,x'$.

Po połączeniu testów udział pierwszej strony w dolnej granicy
$L(M-e_C)$ wynosi zatem co najmniej
$$
 (L-pqt)b_i-(L-pt)\xi_i+pt(Lz-x'-t)\ell_i+pqt(t_i+t_y).
$$
Oba współczynniki w nawiasach przed $b_i,\xi_i$ są nieujemne.
Podstawiamy $b_i\ge t_i-\ell_i h+(1-X_i)t_y$ oraz
$\xi_i\le x z\ell_i$. Po zsumowaniu z drugą stroną i wkładem $y$
współczynnik przy $t_y$ wynosi co najmniej
$L(2-X_j-X_{j'})-q(1+q)>0$, więc pomijamy ten składnik.

Wynika stąd, że $M-e_C$ jest co najmniej
$$
 \frac{L-1-q}{L}(R+qh)+\sum_{i=j,j'}\ell_i
 \left[1-(1+x)z-h+
 \frac{pt}{L}((L+x)z-x'-t+qh)\right],                      \tag{3}
$$
gdzie przy drugim składniku zamieniamy $x,x'$ oraz $p,t$ na
$1-p,t'$ i bierzemy jego własne $z$.

## 3. Sprawdzenie (2)

Zakładamy $x\ge x'$ przez odwrócenie cyklu.
Sprawdzian dzieli zakresy $x\in[a,b]$, $x'\in[c,d]$ na prostokąty.
Z Ptolemeusza $R\ge R_0=a[c-H]_++c[a-H]_+$.
W obu nawiasach w (3) wolno zwiększyć $x,x'$ do $b,d$,
bo $pt\le L$ i $(1-p)t'\le L$.
W pierwszym nawiasie kładziemy
$$
 t=[(L_0+b)z-d]_+/2,
$$
analogicznie w drugim, z zamianą $b,d$. To zapewnia $t,t'\le49/24$.
Po tych zmianach wystarczy w całym wyrażeniu $L=L_0$.
Istotnie, w części z $t$ zachodzi $t(bz-d-t)\le0$.
Dodatni współczynnik przy $qh/L$ z obu nawiasów wynosi w sumie
co najwyżej $(49/24)U\le 1+q$ i znosi go składnik spoza sumy.
Zatem współczynnik przy $1/L$ jest niedodatni.

Pozostała funkcja jest afiniczna w $h$, więc sprawdzamy $h=0,H$.
Dla każdego z tych końców dzielimy
$(L_0-1-q)(R_0+qh)/L_0$ na dwie nieujemne części $D_1,D_2$.
Dla pierwszego nawiasu wystarcza
$$
 1-(1+b)z-h+pt(t+qh)/L_0+D_1 D(z)\ge Z(z).                \tag{4}
$$
Po pomnożeniu przez $\ell_i$ używamy $\ell_i D(z)\le1$.
Drugi nawias sprawdzamy z analogiczną zamianą ról.
Sprawdzian zawiera trzy drzewa dla początkowych kwadratów i prostokąta
wyznaczonych przez $0,H,U$. Znak x lub y dzieli odpowiedni przedział
w połowie, gwiazdka oznacza prostokąt w $x\le x'$ objęty symetrią.
W liściu trzy liczby to $100p$ i dwie wartości $10^6D_1$.
Sprawdzamy (4) osobno dla zera i obu wyrażeń z maksimum $Z$.
Po podziale w progach $\eta$, minimum z 1, $t$ i $A_n$ pozostają
nierówności kwadratowe na przedziałach. Jeśli po podstawieniu
$z=(l+rX)/(1+X)$ i pomnożeniu przez $(1+X)^2$ współczynniki to
$a_0,2a_1,a_2$, sprawdzian wymaga $a_0,a_2\ge0$ oraz
$a_1\ge0$ lub $a_1^2\le a_0a_2$. To dowodzi (2).
Wagi dobrano numerycznie. Sprawdzenie 75 prostokątów wykorzystuje
wyłącznie ułamki.

## 4. Powrót do ścieżki

Stosujemy [dowód dla blokad środkowych](wewnetrzne.md), w tym §6.
Wszystkie stałe z tego dowodu pozostawiamy bez zmian poza wskazanymi
niżej. Dla $k=2$ bierzemy $n=2$, dla $k\ge3$ bierzemy $n=3$,
$K=1/k$, $a=a_n$.
Końcowi $i=f,g$ blokowanemu na pozycji środkowej przydzielamy masę
$a_i=a$ oraz to samo $P_i$ co w §2 tamtego dowodu.
Końcowi blokowanemu w $j$ albo $j'$ przydzielamy
$$
 a_i=A_n(z),\qquad P_i=\ell_i(\min(1,z+\eta(z))-Z(z)),\qquad
 z=h_i/\ell_i .
$$
Świadek tego drugiego rodzaju jest zawsze zewnętrzny. W nierówności
z §2 przed (2) tamtego dowodu zamiast kosztu blokady środkowej
używamy dla tego końca (2) powyżej oraz
$h_i+\xi_i\le\ell_i\min(1,z+\eta(z))$. Jeśli oba końce blokuje ten sam
cykl zewnętrzny, stosujemy do niego (2) raz z obydwoma składnikami.

Wprowadzamy zmienione
$$
 r=K\sum_{i=f,g}(a_i/a)\ell_i,\qquad
 \gamma=\begin{cases}3/50 & k=2,\\63/400 & k\ge3.\end{cases}
$$
Zachodzi
$$
 2a_i\big(h_i-(1+a_iK)\ell_i/L\big)-P_i
 \ge \gamma(a_i/a)\ell_i.
$$
Przy blokadzie środkowej wynika to z poprzedniego dowodu.
W drugim przypadku stosujemy definicję $Z$ z $K\le1/n$,
$L\ge L_0$ i $\gamma\le ao_n$.

W teście z §3 poprzedniego dowodu przenosimy do końców masy
$a_f,a_g$ zamiast $a,a$. We wzorze z 018 koszt przy $B'$ po podzieleniu
przez $k^2$ wynosi najwyżej $(a_f+a_g)KB'\le2aKB'$,
a składnik przy $R_{fg}$ pomijamy dzięki
$a_f+a_g-a_fa_g\ge0$. Zatem stosujemy
$$
 d_0=L(M-v)+B+2aKB'-K\sum_{i=f,g}a_i[Lh_i-(1+a_iK)\ell_i].
$$
Dostajemy (3) z tamtego dowodu dla zmienionych $r,\gamma$.
W §4 wkład końców do dolnej granicy $F$ to nadal co najmniej $-ar$.

Pozostaje dziedzina parametrów. Przy blokadzie środkowej nadal
$\ell_i+t_i\le1/2$, bo rozliczamy ją z $g_C$. Na cyklu ścieżki
używamy jednocześnie $g_C\ge R_{cd}+\ell_y+t_y$ z §1 dowodu
dla blokad środkowych.
Przy blokadzie w $j$ lub $j'$ z (1) mamy
$(a_i/a)\ell_i\le G(z)\ell_i+0.09$. Oba składniki $G(z)\ell_i$
przy jednym świadku są rozłączne w $g_C$.
Wraz z $B$ dostajemy $B+r\le K(7/18+0.18)\le0.57K$.
Dla tego większego trójkąta i zmienionego $\gamma$ sprawdzian
ponawia te same nierówności co w §§4–5 poprzedniego dowodu.
Wszystkie przechodzą, co zamyka dowód.
