# 023 · Ostra poprawka od 48 pięciokątów

Niech graf prosty będzie sumą $t$ rozłącznych krawędziowo pięciokątów.
Rozkład jest zgodny, jeśli wspólne kolorowanie A, B, S daje na każdym
cyklu jeden S i naprzemienną ścieżkę A, B po jego usunięciu.

**Twierdzenie.** Dla $t\ge48$ mamy
$$
\boxed{\displaystyle
\max_{\text{rozkłady niezgodne}}\kappa_{\rm P}(G)
=T=4t+\frac{(t-1)^2}{4(3t+1)}.}
$$
To samo zachodzi dla grafów spójnych. Osiągalność daje
[konstrukcja z 005](../005-nieparzyste/pieciokaty.md).
W porównaniu z [021b](../021-duze-t/mniejszy-prog.md) dokładniej
lokalizujemy punkt najlepszego cyklu. Na innych cyklach przenosimy
masy jednocześnie do trzech punktów. [Skrypt](sprawdz.py) sprawdza
stałe i podane niżej kombinacje nierówności na ułamkach.

## 1. Odległości

Załóżmy, że dla pewnej dopuszczalnej pseudometryki suma obwodów przekracza
$T$. Przyjmijmy oznaczenia z [021, §1–2](../021-duze-t/README.md).
Końce średnicy $D>0$ oznaczamy $P,Q$, a $p_{ij}=d(i,j)/D$.
Barwę określa bliższy koniec średnicy, przy remisie zawsze $P$.
Piszemy $\ell_i,w_i$ na mniejszą i większą odległość do $P,Q$
w skali $p$, a także
$$
h_i=\ell_i+w_i-1,\qquad t_i=\ell_i-h_i=1-w_i,\qquad
m_i=\ell_i-h_i/2.
$$
Dla cyklu $C$ o obwodzie $Y_C$ niech
$$
\begin{gathered}
s=\sqrt{1-D},\quad L=3+4/(t-1),\quad M=((L+1)s^2+1/(4L))/D,\\
e_C=Y_C/D-4,\quad d_C=M-e_C,\quad
\delta=\min_C d_C,\quad g_C=\sum_{i\in C}h_i-e_C.
\end{gathered}
$$
Z (1)–(2) w 021 mamy
$$
0\le (L-2)g_C\le Ld_C,\qquad \sum_C d_C<M,\qquad
0\le\delta<M/t. \tag{1}
$$
Dokładniej, w teście z masami jednostkowymi na $C$ i dodatkowymi
$L-2$ na $P,Q$ zapas wynosi najwyżej $Ld_C-(L-2)g_C$.
Jak w 021 ograniczamy energię $\sum_{i<j}b_i b_j p_{ij}$ przez
$(\sum_i b_i)^2/(4D)$ dla mas $b_i\ge0$. Przy zbieżnych wystąpieniach
masy dodajemy.

Z $3<L\le3.086$ i $s-3s^2>1/[L(L+1)]$ z §1 w 021 dostajemy
$$
0.13<s<0.2034,\qquad 0.151<M<H=0.264,\qquad
\delta<0.0055,\qquad
0\le h_i\le\min(\ell_i,M),\qquad \ell_i\le U=0.632.
$$
Ponieważ $s/(1-s)<H$ i $0.18<(1-H)/4$, z
[022, (1)](../022-przesuniecie/README.md) dla $r=0.18$ mamy
$$
h_i\le A\ell_i+B\delta,\qquad A=0.394,\quad B=5.56. \tag{2}
$$

Z [019](../019-piec/README.md) każdy cykl ma jedną krawędź jednobarwną
$cd$. Zapiszmy cykl w kolejności $c,j,y,k,d,c$ oraz
$$
\begin{gathered}
X=\ell_c,\quad Y=\ell_d,\qquad R=R_{cd}=X+Y-p_{cd},\\
z_j=p_{cj}-w_c,\quad z_k=p_{dk}-w_d,\qquad b_i=1-p_{iy}\quad(i=j,k),\\
Z=z_j+z_k-b_j-b_k,\qquad e_C=h_c+h_d-R+Z .
\end{gathered}
$$
Używamy $z_i$ ze znakiem. Z Ptolemeusza, średnicy i trójkąta mamy
$$
\begin{aligned}
R&\ge Yt_c+Xt_d=2m_cm_d-h_ch_d/2\ge0,\\
z_j&\le\min(t_c,Xh_j-(1-2m_c)t_j)\le Xh_j,\qquad
z_k\le\min(t_d,Yh_k-(1-2m_d)t_k)\le Yh_k,\\
b_i&\ge\max(0,(1-h_y)\ell_i-h_i,(1-h_i)\ell_y-h_y). \tag{3}
\end{aligned}
$$
Te wzory stosujemy też do innych par odpowiednich barw.
Z (2)–(3) wynika dla $i=j,k$
$$
b_i\ge0.868\max(h_i,h_y)-10.39\delta,\qquad
q h_i-b_i\le12q\delta\quad(0\le q\le0.868). \tag{4}
$$
Istotnie, $(1-H)/A-1\ge0.868$ i $(1-H)B/A\le10.39$.
Druga granica wynika z pierwszej i z $b_i\ge0$.
W szczególności $Z\le12(X+Y)\delta$.
Ponadto dla $0\le\alpha\le1$ z $R\ge Y z_j+X z_k$ dostajemy
$$
Z-\alpha R\le12(X+Y-2\alpha XY)\delta.
$$
Sprawdzenie rogów kwadratu $[0,U]^2$ daje
$$
Z-R\le7.6\delta,\qquad Z-\tfrac23R\le8.8\delta. \tag{5}
$$

## 2. Jeden punkt najlepszego cyklu

Na cyklu $(a,j,y,k,b)$ o stracie $\delta$ ustawmy $m_a\ge m_b$.
Piszemy $R_*=R_{ab}$, $g_*=g_C$. Z (3) i wzoru na $e_C$ wynika
$$
\begin{aligned}
g_*&\ge R_*+(1-H)\ell_y+(1-U)(h_j+h_k),\\
g_*&\ge R_*+(1-U)(\ell_j+\ell_k)+h_y/2.
\end{aligned} \tag{6}
$$
Drugą granicę dostajemy jak w [021b, §1](../021-duze-t/mniejszy-prog.md),
bo $(1-U)(\ell_j+\ell_k)\le2U(1-U)<1/2$.

Zmieniamy masy na $P,Q$ o $u,-u$ jak w §3 w 021. Używamy
pełnego ograniczenia zapasu z (1). Zmiana energii to $uF-u^2$,
gdzie $|F|=|1-2m_a-2m_b-2m_y+2m_j+2m_k|$.
Wybór $u$ ze znakiem $F$ i modułem $\sqrt{L\delta-(L-2)g_*}<L-2$
daje $|F|\le2\sqrt{L\delta-(L-2)g_*}$. Przy zerowym zapasie bierzemy
dowolnie małe zmiany obu znaków. W szczególności
$$
m_a+m_b\ge1/2-\sqrt{L\delta-(L-2)g_*}-m_y.
$$
Ponieważ $g_*\ge(1-H)m_y$ i $2\sqrt{L\delta}<0.262$,
różnica $\sqrt{L\delta}-\sqrt{L\delta-(L-2)g_*}$ wynosi co najmniej
$m_y$. Wynika to z pomnożenia przez sumę pierwiastków lub wprost
dla $\delta=0$. Stąd $m_a+m_b>0.369$.

Gdyby $m_a\le0.263$, mielibyśmy $m_a\ge0.1845$ i $m_b>0.106$.
Ponieważ $\sum_{i\in C}h_i=M-\delta+g_*\le M+2\delta$, dostalibyśmy
$$
3\delta\ge R_*\ge2m_am_b-(M+2\delta)^2/8>3\delta.
$$
Zatem $R_*\ge(2m_a-H)m_b\ge0.262 m_b$. Wobec (6) powyższa różnica
pierwiastków wynosi co najmniej $m_b+m_y$. Ostatecznie
$$
m_a>0.369,\qquad w_a=1-m_a+h_a/2<0.763,\qquad
R_*\ge0.474m_b\ge0.237\ell_b.
$$

W [021b, §2–3](../021-duze-t/mniejszy-prog.md) możemy teraz użyć
$r=0.118$. Istotnie, $2r\le\min(0.237,1-H,1-U,1/2)$, więc (6)
pokrywa błąd $rE$ w obu przypadkach tamtego dowodu.
Dla dowolnej pary $c,d$ tej samej barwy i bliższego końca $P$
dostajemy, jak przed (13) w 021b,
$$
(p_{aP}+r)R_{cd}\ge(L-r)(Yh_c+Xh_d)-(X+Y)L\delta/r .
$$
Korzystamy z $R_{cd}\ge0$ oraz $L/(r(L-r))\le8.85$. Zatem
$$
R_{cd}\ge K\big[X(h_d-N\delta)+Y(h_c-N\delta)\big],
\qquad K=3.25,\quad N=8.85. \tag{7}
$$

## 3. Późniejszy koniec

Ustawiamy $h_c\ge h_d$. Zaczynamy od mas $L+1,L$ na $P,Q$, gdzie $P$
jest bliższy $c,d$. Przenosimy z $P$ po jednej jednostce do $c,d$.
Przyrost energii wynosi $L(h_c+h_d)-R$, a początkowy zapas to $LM$.
Stąd $h_c+h_d-R/L\le M$. Wykażemy
$$
\begin{aligned}
h_c+2h_d-R&\le M+14\delta,\\
e_C+h_d&\le M+18.5\delta. \tag{8}
\end{aligned}
$$

Oznaczmy przez $J$ odpowiednio $0$ albo $Z$, a przez $p$ odpowiednio
$9$ albo $15$. Dla pierwszej nierówności przy $h_d\le9\delta$
wystarczy test powyżej. Dla drugiej przy $h_d\le9.5\delta$ używamy
tego testu i (5). Przy $9.5\delta<h_d<15\delta$ oraz $h_c<15\delta$
mamy $h_c+2h_d+Z\le(45+24U)\delta\le M+18.5\delta$.
Gdy nadal $9.5\delta<h_d<15\delta$, ale $h_c\ge15\delta$,
z (7) oraz $Z\le12(X+Y)\delta$ wynika
$$
e_C+h_d-M\le h_d+U[12\delta-\tfrac23K(h_d-N\delta)]_+\le18.5\delta.
$$
W ostatniej nierówności wystarczy sprawdzić oba końce przedziału
dla funkcji wypukłej w $h_d$.

Pozostaje $h_c\ge h_d\ge p\delta$. Kładziemy $\theta=0.44$.
Łączymy z wagami $\theta,1-\theta$ definicję wyrażenia po lewej
i oszacowanie z testu mas. Mamy
$$
h_c+2h_d-R+J-M
\le\theta(h_c-M)+(1+\theta)h_d-\frac{2+\theta}{3}R+J.
$$
W pierwszym wierszu (8) bierzemy $q=0$, w drugim $q=12$.
Po wstawieniu (7) oraz $J\le q(X+Y)\delta$ współczynniki przy
$X,Y$ są niedodatnie, bo $(2+\theta)K(p-N)/3\ge q$.
Wstawiamy dolne granice na $X,Y$ z (2).
Po podzieleniu przez $M$ piszemy $x=h_c/M$, $y=h_d/M$, $v=\delta/M$.
Składniki zawierające $M$ jako czynnik mają łącznie znak niedodatni,
więc zastępujemy ten czynnik przez $0.151$. Otrzymujemy górną granicę
$$
\begin{aligned}
f={}&\theta(x-1)+(1+\theta)y
-\alpha\big((x-Bv)(y-Nv)+(y-Bv)(x-Nv)\big)\\
&+\beta v(x+y-2Bv),\\
\alpha={}&0.151(2+\theta)K/(3A),\qquad \beta=0.151 q/A.
\end{aligned}
$$
Sprawdzamy $f\le cv$ dla $c=14$ albo $18.5$, odpowiednio.
Mamy $pv\le y\le x\le1$ oraz $0\le v\le1/48$.
Funkcja jest afiniczna w $x$, więc wystarczą dwa końce.

* Przy $x=1$ współczynnik $1+\theta-\alpha(2-(B+N)v)+\beta v$
  przy $y$ jest ujemny. Wstawiamy $y=pv$. Wtedy $f$ jest iloczynem
  $v$ i funkcji afinicznej ograniczonej przez $c$ na końcach przedziału.
* Przy $x=y$ maksymalizujemy parabolę w $y-Bv$. Dostajemy
  $$
  f\le(1+2\theta)Bv-\theta+
  \frac{(1+2\theta+2(\alpha(N-B)+\beta)v)^2}{8\alpha}.
  $$
  Po odjęciu $cv$ prawa strona jest wypukła i niedodatnia dla
  $v=0,1/48$.

## 4. Trzy wewnętrzne punkty

Niech $\rho=R_{jk}=\ell_j+\ell_k-p_{jk}$.
Wykażemy następujące trzy nierówności. W ostatniej zakładamy
$\ell_j,\ell_k\le0.32$.
$$
\begin{aligned}
e_C+h_j&\le M+18\delta,\\
e_C+h_y&\le M+18\delta,\\
e_C+h_j+h_k-\rho&\le M+20\delta. \tag{9}
\end{aligned}
$$
Pierwsza obejmuje też $k$ po odwróceniu kierunku cyklu.
W tym punkcie nie wymagamy $h_c\ge h_d$.

Po przeniesieniu do $c,d$ z §3 przenosimy z $Q$ masy $u,v$ do $j,k$
i z $P$ masę $w$ do $y$. Użyjemy po kolei
$$
(u,v,w)=(3/4,1/4,3/4),\quad(1/2,1/2,1/2),\quad(3/4,3/4,3/4).
$$
Wszystkie masy pozostają nieujemne. Zapiszmy $r_j=u,r_k=v$.
W przyroście energii współczynnik liniowy przy $u$ to
$Lh_j+z_j-(w_d+w_j-1-p_{dj})\ge(L-1)h_j+z_j$
z trójkąta przez $Q$. Analogicznie dla $v$.
Współczynnik przy $w$ to $Lh_y+\ell_y-R_{cy}-R_{dy}\ge Lh_y-\ell_y-R$
z trójkąta $p_{cy}+p_{dy}\ge p_{cd}$.
Wyrazy mieszane to $-uv\rho$ oraz $r_iw(t_i+t_y-b_i)$ dla $i=j,k$.
Wyrazy kwadratowe to $-u^2\ell_j-v^2\ell_k-w^2\ell_y$.
Zatem
$$
\begin{aligned}
L(M-e_C)\ge{}&(L-1-w)R+wLh_y-w(1+w)\ell_y-uv\rho\\
&+\sum_{i=j,k}\big((L-1)r_i h_i-(L-r_i)z_i+Lb_i-r_i^2\ell_i
+r_iw(t_i+t_y-b_i)\big).
\end{aligned}
$$
Stosujemy $R\ge Yz_j+Xz_k$ i następnie $z_j\le Xh_j$, $z_k\le Yh_k$.
Współczynniki przy $z_i$ są niedodatnie przed drugim krokiem.
Po podzieleniu przez $L$ dostajemy $M-e_C\ge F$ dla
$$
\begin{aligned}
F={}&\left(w-\frac{w(u+v)}L\right)h_y+
\frac{w(u+v-1-w)}L\ell_y-\frac{uv}L\rho\\
&+\sum_{i=j,k}\left[
\left(r_i-\frac{r_i(1+w)}L-
X_i\left(1-\frac{r_i}L-\frac{L-1-w}L X_{i'}\right)\right)h_i
+\frac{r_i(w-r_i)}L\ell_i+
\left(1-\frac{r_iw}L\right)b_i\right],
\end{aligned}
$$
gdzie $X_j=X$, $X_k=Y$, a $i'$ jest drugim indeksem.

### Wagi do sprawdzenia (9)

Funkcja $F$ jest afiniczna w każdej ze zmiennych $X,Y,1/L$ osobno.
Wystarczy sprawdzić $X,Y\in\{0,U\}$ oraz $L=3,3.086$.
Róg $(0,0)$ daje co najmniej tyle co $(0,U)$, a w drugim i trzecim
wierszu (9) możemy zamienić $j,k$.

W poniższej tabeli podajemy mnożniki w setnych. W każdym wierszu
tworzymy sumę następujących wyrażeń z podanymi wagami.

| Kolumna | Wyrażenia w kolejności |
|---|---|
| G | $h_i-A\ell_i$ dla $i=j,k,y$ |
| B | $(1-H)\ell_j-h_j-b_j,\ (1-H)\ell_y-h_y-b_j,\ (1-H)\ell_k-h_k-b_k,\ (1-H)\ell_y-h_y-b_k$ |
| T | $\ell_i-h_i-Uh_y-b_i$ dla $i=j,k$ |
| R | $\rho-2\ell_i$ dla $i=j,k$ |
| S | $h_y-\ell_y$ oraz $\ell_i-h_i+0.36\ell_y-0.68h_y-b_i$ dla $i=j,k$ |

Każde wyrażenie z G jest co najwyżej $B\delta$ na mocy (2).
Pozostałe są niedodatnie. W ostatnich dwóch wyrażeniach S używamy
założenia $\ell_i\le0.32$ w trzecim wierszu (9). Rzeczywiście,
$b_i\ge t_i+(w_i-\ell_i)\ell_y-w_i h_y
\ge t_i+(1-2\ell_i)\ell_y-(1-\ell_i)h_y$ z Ptolemeusza,
a prawa strona maleje w $\ell_i$ przy ustalonym $t_i$ w pierwszym składniku.

| Wiersz (9) | $X,Y$ | G | B | T | R | S |
|---|---|---|---|---|---|---|
| 1 | $0,U$ | 147,104,2 | 76,0,19,27 | 2,37 | 0,7 | 0,0,0 |
| 1 | $U,0$ | 197,8,45 | 9,1,18,49 | 71,0 | 0,7 | 0,0,0 |
| 1 | $U,U$ | 180,62,70 | 4,1,17,62 | 76,14 | 4,3 | 0,0,0 |
| 2 | $0,U$ | 0,59,171 | 25,66,29,37 | 0,2 | 9,0 | 0,0,0 |
| 2 | $U,U$ | 57,29,171 | 47,42,21,61 | 2,0 | 7,2 | 0,0,0 |
| 3 | $0,U$ | 114,194,13 | 0,0,1,0 | 0,0 | 0,0 | 32,45,76 |
| 3 | $U,U$ | 166,166,17 | 2,0,2,0 | 0,0 | 0,0 | 33,64,64 |

Suma ma każdy współczynnik co najmniej taki jak odpowiednio
$h_j-F$, $h_y-F$ albo $h_j+h_k-\rho-F$. Porównujemy współczynniki
przy dziewięciu nieujemnych zmiennych
$\ell_j,h_j,\ell_k,h_k,\ell_y,h_y,b_j,b_k,\rho$.
Suma wag G pomnożona przez $B$ jest co najwyżej $18,18,20$
odpowiednio. To dowodzi (9). [Test](sprawdz.py) wykonuje te porównania
dla wszystkich wierszy i obu wartości $L$.

## 5. Jeden niepokryty cykl

Stosujemy [wybór z 021, §5](../021-duze-t/README.md), porządkując
wierzchołki według nierosnących $h_i$ i rozstrzygając remisy w ustalonej
kolejności. Po zakazaniu S we wszystkich punktach występujących w roli
$j,y,k$ wybieramy kolejno do S każdy dozwolony punkt, którego żaden
sąsiad po krawędzi jednobarwnej nie został wybrany. Przy niezgodności
pewna krawędź $fg$ cyklu $C_0$ nie ma wybranego końca.

Każdy z punktów $f,g$ przypisujemy cyklowi, który go blokuje,
albo przy braku zakazu cyklowi z krawędzią jednobarwną do wcześniej
wybranego sąsiada. Żaden nie zostaje przypisany $C_0$.
Na użytym cyklu $C$ wcześniejszy koniec krawędzi jednobarwnej oznaczamy
przez $c$, więc $h_c\ge h_d$. Zbiór przypisanych punktów zawiera się
w $\{d,y\}$ albo w $\{j,k\}$.

Jeśli przypisano po jednym punkcie do dwóch różnych cykli, to z (8)–(9)
dla każdego przypisanego punktu $i$ mamy $e_C+h_i\le M+18.5\delta$.
Z (5) otrzymujemy $e_{C_0}\le h_f+h_g+7.6\delta$.
Wszystkie inne cykle mają stratę co najmniej $\delta$, więc
$$
\sum_C d_C\ge M+(t-3-37-7.6)\delta\ge M.
$$

Jeśli oba punkty przypisano temu samemu cyklowi $C$, wystarczy
$e_C+e_{C_0}\le M+46\delta$, gdyż $t-2\ge46$.

* Gdy $\ell_f\ge0.32$ lub $\ell_g\ge0.32$, możemy przyjąć
  $\ell_f\ge0.32$. Jeśli $h_f\le N\delta$, używamy granicy
  $e_C+h_g\le M+18.5\delta$. W przeciwnym razie (7) daje
  $h_g-R_{fg}\le N\delta$ dla $h_g\ge N\delta$, bo $0.32K>1$.
  Przy $h_g<N\delta$ wystarcza $R_{fg}\ge0$. Wtedy używamy granicy
  $e_C+h_f\le M+18.5\delta$. Na $C_0$ mamy $Z\le24U\delta$.
  Łączny koszt jest co najwyżej $(18.5+N+24U)\delta$.
* Gdy $\ell_f,\ell_g\le0.32$ i $\{f,g\}=\{j,k\}$, wystarcza ostatni
  wiersz (9) i $Z\le24U\delta$ na $C_0$. Koszt to $(20+24U)\delta$.
* Gdy $\ell_f,\ell_g\le0.32$ i $\{f,g\}=\{d,y\}$, na $C$ mamy
  $z_k\le0.32h_k-0.36t_k\le2.94\delta$. Ostatnia granica wynika
  z (2) i $h_k\le\ell_k$. Maksimum otrzymujemy przy
  $\ell_k=h_k=B\delta/(1-A)$.
  Ponadto $z_j\le U h_j$ i $b_j\ge0.868\max(h_j,h_y)-10.39\delta$.
  Z tej ostatniej nierówności i jej odpowiednika dla $k$ dostajemy
  $$
  U h_j+h_y-b_j-b_k\le12(U+1)\delta.
  $$
  Istotnie, z $b_j$ pokrywamy $Uh_j+(0.868-U)h_y$, a z $b_k$
  pozostałe $(1-0.868+U)h_y$ przez (4).
  Pierwszy wiersz (8) daje więc
  $e_C+h_d+h_y\le M+(14+2.94+12(U+1))\delta$.
  Tym razem nie wykorzystaliśmy $R_{fg}$, zatem na $C_0$ wystarczy (5).
  Do kosztu dodajemy $7.6\delta$.

We wszystkich przypadkach koszt nie przekracza $46\delta$. Stąd
$\sum_C d_C\ge M$, wbrew (1). Sprzeczność obejmuje też $\delta=0$.
