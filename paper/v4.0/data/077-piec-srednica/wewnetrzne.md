# Nieparzyste ścieżki z obiema blokadami wewnętrznymi przy s ≤ 1/6

Przyjmijmy oznaczenia z [040](../040-sciezka-wewnetrzna/README.md).
Niech $s\le1/6$, $7/2\le L\le 5$, $M=M_L$.
Nie zakładamy związku $L$ z liczbą pięciokątów.
Niech $m=2k+1\ge 5$ różnych pięciokątów ma po jednej krawędzi jednobarwnej
i niech te krawędzie tworzą prostą ścieżkę $f,y_1,\ldots,y_{2k},g$.
Jeżeli każdy z końców $f,g$ leży na wewnętrznej pozycji któregoś
z tych pięciokątów, zachodzi
$$
\boxed{\sum_C e_C\le 2k M.}
$$

## 1. Geometria

Korzystamy z 040, §§1–3. Obu końcom przypisujemy po jednej blokadzie.
Na ścieżce można blokować jej koniec tylko na pozycji środkowej $y$
pięciokąta $(i,J,y,Z,j)$. Przypisania dotyczą zatem różnych pięciokątów.
Zakładamy $\sum_C e_C>2kM$. W 040 kładziemy $O=0$, $H=1/5$, $U=3/5$.
Poniżej piszemy $K=1/k$, $B=V_A$, $B'=V_{A'}$, $V=B+B'$.
Zachowujemy
$$
u=K\sum_i \ell_i,\quad v=K\sum_i h_i,\quad
r=K(\ell_f+\ell_g),\quad h=K(h_f+h_g),
$$
gdzie $i$ przebiega tylko wierzchołki wewnętrzne ścieżki.
Z [004](../004-rownosc/README.md) mamy
$$
 \sum_C g_C\le LM/(L-2)\le1/2
$$
tak jak dla obręczy. Dla wystąpienia $J$ przy $i$ piszemy
$\xi_i=p_{iJ}-w_i$, $b_J=1-p_{Jy}$.
Z 040, §1 dostajemy $g_C\ge R_{ij}+h_y+
2\min(1,(1-U)/\ell_y)t_y$ z mnożnikiem 1 przy $\ell_y=0$.
Dla $\ell_y\ge2/5$ dwa ostatnie składniki mają sumę co najmniej
$h_y+(4/5)(1-5h_y/2)\ge3/5$, sprzeczność. Zatem
$g_C\ge R_{ij}+\ell_y+t_y$. W szczególności
$$
 V+r\le K/2,\qquad \ell_f+t_f,\ell_g+t_g\le1/2.
$$
Z 040, §2, z testu $z=3$ wyłącznie na punktach wewnętrznych i z (4)
tamże, z zachowaniem tylko kosztu skojarzenia $A$, mamy
$$
 0\le v\le1/5+B/3,\quad
 0\le u\le1/2+v/2+5B/4\le3/5+17B/12.                       \tag{1}
$$

## 2. Przypisania końców

Używamy stałych z tabeli. Dodatkowe symbole przydadzą się w §§3–5.

| $k$ | $a$ | $\mu$ | $\gamma$ | $t_0$ |
|---|---|---|---|---|
| 2 | $5/4$ | $13/20$ | $3/50$ | $5/8$ |
| $\ge3$ | $3/2$ | $17/20$ | $1/5$ | $1/2$ |

Niech $E=1/9$. Dla każdego $i=f,g$ mamy
$\xi_i\le\min(t_i,E\ell_i)$. Istotnie, przy $\ell_i\le1/3$
wystarcza 017, §2. Powyżej $1/3$ mamy
$h_i=2\ell_i-(\ell_i+t_i)\ge\ell_i/2$, więc działa drugi test w 017, §2
jak w dowodzie dla obręczy.

Jeśli $y$ jest przypisanym końcem, piszemy
$z_y=h_y/\ell_y$ (zero przy $\ell_y=0$).
Dla $k\ge3$ kładziemy $\theta_y=0$, a przy $k=2$ bierzemy
$$
 \theta_y=\min(1,[5(z_y-53/100)]_+),\qquad
 H_y=H-(H-E)\theta_y .
$$
Drugi wzór obowiązuje także przy $k\ge3$.
Mamy $\theta_y\ell_y\le 1/2-\ell_y-t_y$.
Dla $\theta_y=0$ wynika to z §1. Gdy $\theta_y>0$, z testu trzech punktów
$h_y^2\le4s^2\ell_y w_y$ dostajemy
$$
 (1/2-\ell_y-t_y)/\ell_y\ge(9z_y^2+z_y-3)/2\ge5(z_y-53/100).
$$
Ostatni krok wystarczy sprawdzić w $53/100$ i porównać pochodne.
Ponieważ $h_J-t_J\le 4s\sqrt{\ell_J}-\ell_J\le E$,
z Ptolemeusza dostajemy
$$
 b_J\ge t_y-\ell_y h_J+(1-\ell_y-t_y)t_J
       \ge t_y-H_y\ell_y+t_J/2 .
$$
Poza przypisaniami mamy $b_J\ge[t_J-E\ell_J]_+$, gdy
$\xi_i-b_J>0$, jak w §2 dowodu dla obręczy.

Kładziemy $b(z)=\min(z/2,[z-E]_+)$.
Dla wewnętrznego $i$ i $\ell_J>0$ oznaczamy
$z=t_J/\ell_J$, $C_J=[\xi_i-\ell_J b(z)]_+$.
Przy $\ell_J=0$ lub skrajnym $i$ bierzemy $C_J=0$.
Zebrane oszacowania dają
$$
 K\sum_J C_J>2(M-v)+V-K\sum_{y=f,g}P_y,\qquad
 P_y=h_y+\min(t_y,E\ell_y)-2(t_y-H_y\ell_y).
$$
Dla każdego końca zachodzi
$$
 2a\big(h_y-(1+aK)\ell_y/L\big)-P_y\ge\gamma\ell_y.          \tag{2}
$$
Przy $k\ge3$ wystarcza $8/5-E-9/7\ge1/5$.
Przy $k=2$ dzielimy przez $\ell_y$ dla $\ell_y>0$.
Po wstawieniu $L=7/2$ wystarczy sprawdzić funkcję odcinkami afiniczną
w $z_y$ dla $0,53/100,73/100,8/9,1$.

## 3. Test mas

W teście z 040, §2 przenosimy do każdego końca z $P$ masę $a$
zamiast 1. Wystarcza masy, bo $2a\le k(L-1)$.
Wzór z [018, §2](../018-siedem-dluga/README.md) po podzieleniu
przez $k^2$ daje przyrost co najmniej
$a(Lh-(1+aK)r)-2aKB'$. W rachunku tym pomijamy nieujemny
składnik $(2a-a^2)R_{fg}/k^2$. Nie używamy tablicy wyboru $a$ z 018.
Zatem dla $\sigma_i\ge0$ z 040, §2 zapas po podzieleniu przez $k^2$
jest najwyżej
$$
 d=d_0-\frac K2\sum_i\sigma_i,\quad
 d_0=L(M-v)+B+2aKB'-a(Lh-(1+aK)r).
$$
Z (2) i $4aK\le L$ dostajemy
$$
 \frac K2\sum_J C_J>d_0/L+3B/14+\gamma r/2 .                \tag{3}
$$

## 4. Jedno wystąpienie

Niech $C_J>0$. Piszemy $l=\ell_i$, $w=w_i$,
$\xi_i/\ell_J=l-wz-e$ z $e\ge0$.
Zatem $C_J/\ell_J=l-wz-e-b(z)>0$.
Gdy $z\ge2E$, mamy $z\le Z=l/(w+1/2)\le6/11$.
Stąd $\ell_J\le H/(1-z)\le11/25$, a przy $z\le2E$
mamy $\ell_J\le E/(1-z)^2\le9/49$.
Ponadto $C_J\le l/8$. Wystarczy użyć
$\ell_J\le E/(1-z)^2$ i $w\ge l$. Do $2E$ działa rachunek dla obręczy.
Powyżej $2E$ funkcja $[l(1-z)-z/2]/(1-z)^2$ jest malejąca.

Niech
$$
 T(l)=\frac{L+7/2}{2}-ar+
 \begin{cases}-u+\mu l&k=2,\\-3/5-57B/100&k\ge3.\end{cases}
$$
Będziemy pisać $T=T(l)$. Udowodnimy
$$
 C_J\le 4l d/T^2+\sigma_i/(2L).                            \tag{4}
$$
Jak w 040, §3 przenosimy z $Q$ masę $k[F]_+/2$ do $J$.
W sumie określającej $F$ oba końce mają współczynnik $a$,
więc $F\le L+2+2aK\le2L$. Ich wkład do dolnej granicy na $F$
jest co najmniej $-ar$. Dla wewnętrznych punktów stosujemy dwie
granice (8) z 040 z faktycznymi $u,v$ i bez składników $X,e_a$
(zachowaliśmy już zadanie końca w (2)). W drugiej granicy zachowujemy
też $B/w=V_A/w$ z wiersza w §2. Z wagami $1-\mu w,\mu w$ otrzymujemy
$$
\begin{gathered}
 F\ge T+c-D_* z-[K+\mu(2-u+v-Kw)]e-\mu\sigma_i,\qquad
 D_*=L-u+1+v,\\
 c=L-u-ar+2lK+\mu[(2-u+v)l-u(1-w)-2wlK+B]-T .
\end{gathered}
$$
W (5) z 040 bierzemy $f_*=4l/T^2$, $\alpha=2tl/T$,
gdzie $t=1$ dla $z\le2E$ oraz $t=t_0$ dla $z\ge2E$.
Sprawdzian potwierdza
$\alpha[K+\mu(2-u+v-Kw)]\le1$ i $2L\alpha\mu\ell_J\le1$
z użyciem $w\ge1/2$, $T\ge T(0)$ i powyższych granic $\ell_J$.
Ponieważ $\alpha^2/f_*=t^2l$, do (4) wystarczy
$$
 2tl(c-D_*z)+T(wz+b(z)-(1-t)^2l)\ge0.                      \tag{5}
$$
Sprawdzamy $0,E,2E$ przy $t=1$ i $2E,Z$ przy $t=t_0$.
To wystarcza z odcinkowej afiniczności w $z$.
Przy $Z$ podstawiamy $b(Z)=Z/2$, także gdy $Z<2E$.
Po podzieleniu przez $2t_0l$ i pomnożeniu przez $w+1/2$ test ma postać
$$
 (c+(1-t_0/2)T)(w+1/2)-D_*l\ge0 .
$$
W tym przypadku wystarczy $w=\max(l,1-l)$, gdyż pochodna
$c+(1-t_0/2)T-D_*l/(w+1/2)$ po $w$ wynosi
$\mu(u-2lK)+D_*l/(w+1/2)^2\ge0$.
W pozostałych przypadkach (5) jest afiniczne w $w$, więc używamy
również $w=\min(1,6/5-l)$.

Każdy z tych testów jest afiniczny w $L,K,B,r,u,v$.
Wystarczą końce $L$, końce zakresów $u,v$ w (1), a potem wierzchołki
$B,r\ge0,\ B+r\le K/2$ dla $K=1/2$ albo $0\le K\le1/3$.
W $l$ zostaje wielomian stopnia co najwyżej trzy.
Sprawdzian bada jego współczynniki po podstawieniu
$l=(a_0+b_0X)/(1+X)$ i pomnożeniu przez $(1+X)^3$
na przedziałach $[a_0,b_0]$ o końcach $0,1/5,7/20,1/2,3/5$.

## 5. Suma

Niech $\overline T=T(u/2)$. Każdy punkt wewnętrzny występuje dwa razy.
Przy $k=2$ funkcja $l/T(l)^2$ jest wklęsła na $[0,3/5]$,
bo $\mu l<2T(0)$. Zatem z (4) wynika
$$
 \frac K2\sum_J C_J\le 4u d/\overline T^2+(d_0-d)/L .
$$
Lewa strona jest też najwyżej $u/8$.
Tak jak w §4 dowodu dla obręczy, po odjęciu $d_0/L$
dostajemy górną granicę
$$
 \frac18[u-\overline T^2/(4L)]_+ .
$$
Wystarczy $L=7/2$, bo $\overline T\le L$ i
$\overline T^2/L$ rośnie z $L$.
Przy $k\ge3$ stosujemy $u\le3/5+17B/12$ oraz
$\overline T^2\ge(29/10)^2-2(29/10)(57B/100+3r/2)$.
Współczynniki przy $B,r$ po podzieleniu przez 8 są najwyżej
$3/14$ i $1/10$, a stała jest ujemna.
Przy $k=2$ stosujemy
$\overline T^2\ge2(14/5)\overline T-(14/5)^2$
i tę samą granicę $u$. Pozostała nierówność jest afiniczna
w $B,r$, wystarczą trzy wierzchołki $B,r\ge0$, $B+r\le1/4$.
W obu przypadkach dostajemy sprzeczność z (3).

## 6. Blokada zewnętrzna w środku pięciokąta

Twierdzenie o ścieżkach zachodzi również, gdy jedną lub obie blokady
wybrano na pozycji $y$ zewnętrznego pięciokąta $(i,J,y,Z,j)$.
Jedyną jednobarwną krawędzią tego pięciokąta jest $ij$.
Jeśli do ścieżki dodaliśmy $b$ takich świadków, górna granica sumy
po wszystkich $2k+1+b$ cyklach wynosi $(2k+b)M$.

Istotnie, przy przekroczeniu tej granicy oszacowanie z §1 na sumę
$g_C$ nadal zachodzi po wszystkich tych cyklach, więc
$V+r\le K/2$ i $\ell_y+t_y\le1/2$ także dla końca z blokadą zewnętrzną.
Do §2 wystarczy zatem
$$
 e_C\le M-2(t_y-H_y\ell_y)                                   \tag{6}
$$
na każdym zewnętrznym świadku. Wówczas po odjęciu wielkości
z (6) pozostaje dokładnie ta sama dolna granica na $K\sum_J C_J$
z §2, z sumą wyłącznie po cyklach ścieżki.
W §§3–5 nie zmieniamy niczego.

### Dowód (6)

Niech $x=\ell_i$, $y'=\ell_j$, $S=x+y'$, $R=R_{ij}$.
Piszemy $\epsilon_i=[p_{iJ}-w_i-t_J/2]_+$ i analogicznie
$\epsilon_j$ przy $Z$. Z §2 mamy $b_J\ge t_y-H_y\ell_y+t_J/2$,
analogicznie dla $Z$. Stąd do (6) wystarczy
$$
 h_i+h_j-R+\epsilon_i+\epsilon_j\le M.
$$
Po przeniesieniu po jednostce masy z $P$ do $i,j$ w teście z masami
$L+1,L$ na $P,Q$ zapas energii wynosi
$LD_0$, gdzie $D_0=M-h_i-h_j+R/L\ge0$.

Przy $\epsilon_i>0$ oznaczmy $z=t_J/\ell_J$,
$v=(p_{iJ}-w_i)/\ell_J$. Z Ptolemeusza
$z/2<v\le x-w_i z\le x(1-z)$, więc $z\le6/11$.
Dla $0\le z\le6/11$ zachodzi
$$
 v-z/2\le x(1-11z/6)\le(9/8)x(1-z)^2 .
$$
Druga nierówność wynika z ujemnego wyróżnika różnicy.
Z $\ell_J\le 1/[9(1-z)^2]$ dostajemy $\epsilon_i\le x/8$.

Przenieśmy jeszcze masę $b$ z $Q$ do $J$. Jak w 049, §3,
przyrost jest co najmniej
$$
 \ell_J b(F-b),\qquad F=L(1-z)+v-y'+t_j z .
$$
Użyliśmy $K_{jJ}\le y'\ell_J-t_jt_J$.
Mamy $0<F<2L$, więc z $b=F/2$ dostajemy
$LD_0\ge\ell_J F^2/4$.
Przy ustalonych pozostałych danych iloraz $(v-z/2)/F^2$
rośnie do $v=x(1-z)$, bo
$F-2(v-z/2)\ge(L-x)(1-z)-y'>0$.
Po podstawieniu tej wartości mamy
$$
 F\ge (L+x-y')(1-z)-Hz\ge (L-1/4+x-y')(1-z).
$$
Oznaczając $B_0=L-1/4$, dostajemy zatem
$$
 \epsilon_i\le\frac{9Lx}{2(B_0+x-y')^2}D_0.
$$
Analogicznie dla $j$. Przy $d=x-y'$ mamy
$$
 \frac{x}{(B_0+d)^2}+\frac{y'}{(B_0-d)^2}\le\frac S{B_0^2},
$$
bo po usunięciu mianowników wystarcza $3S\le2B_0$.
Łącząc sumę z granicą $S/8$ jak w §5 dostajemy
$$
 \epsilon_i+\epsilon_j-D_0\le
 \frac18[S-2B_0^2/(9L)]_+
 \le(1-1/L)R.
$$
W ostatnim kroku wystarcza $L=7/2$, bo $B_0^2/L$ rośnie.
Stosujemy $R\ge x[y'-H]_++y'[x-H]_+$ i sprawdzamy
$x,y'\in\{0,1/5,3/5\}$ z odcinkowej afiniczności w każdej zmiennej
przed wzięciem dodatniej części. To kończy dowód (6).
